"""Exercise the Linux recorder and simulate queue delivery without a live account."""

import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import MagicMock, Mock, patch
import uuid


if not sys.platform.startswith("linux"):
    raise unittest.SkipTest("watch.py uses Linux process and file locks")

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "codex-rules/skills/watch-research-run/scripts/watch.py"
spec = importlib.util.spec_from_file_location("research_watch", SCRIPT)
watch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(watch)

PREFIX = ("Error: failed to queue session message: thread/queue/add failed: "
          "queued submission operation failed: queue storage failed: thread-store "
          "internal error: queue storage failed: error returned from database: ")
FULL = PREFIX + "(code: 13) database or disk is full (code -32603)"
BUSY = PREFIX + "(code: 5) database is locked (code -32603)"


def response(error="", code=1, output=""):
    return subprocess.CompletedProcess(["queue"], code, output, error)


class WatchTests(unittest.TestCase):
    def setUp(self):
        tmp = ROOT / "tmp"
        tmp.mkdir(exist_ok=True)
        area = tempfile.TemporaryDirectory(dir=tmp)
        self.addCleanup(area.cleanup)
        self.folder = Path(area.name)
        self.plan = self.folder / "PLAN.md"
        self.plan.write_text("Offline test", encoding="utf-8")
        self.thread = str(uuid.uuid4())
        self.task = {"defer_notify": True, "thread": self.thread,
                     "route": {"thread": self.thread, "socket": "unused", "codex": "unused"}}
        self.event = watch.make_event({"outcome": "process_succeeded", "returncode": 0})
        self.ok = response(code=0, output="Queued message test-id for thread " + self.thread + ".")
        self.env = {"PATH": os.defpath, "HOME": area.name, "CODEX_HOME": str(self.folder / "home"),
                    "CODEX_THREAD_ID": self.thread, "TMPDIR": area.name}

    def cli(self, name, mode, *args, expected=0):
        command = [sys.executable, "-B", str(SCRIPT), mode, "--state-dir", str(self.folder / name)]
        result = subprocess.run([*command, *args], text=True, capture_output=True,
                                env=self.env, cwd=self.folder, timeout=15)
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(result.stdout)

    def test_exit_codes_and_fixed_batch(self):
        common = ["--record-only", "--plan", str(self.plan), "--thread", self.thread]
        for code in (0, 7):
            result = self.cli(str(code), "run", *common, "--", sys.executable, "-c",
                              f"raise SystemExit({code})", expected=code)
            self.assertEqual(result["delivery"], "recorded")
            event = watch.read_json(self.folder / str(code) / "event.json")
            self.assertEqual(event["returncode"], code)
        self.cli("group", "batch", *common, "--member", str(self.folder / "0"),
                 "--member", str(self.folder / "7"), expected=1)
        self.assertEqual(watch.read_json(self.folder / "group/event.json")["batch_state"], "failed")

    def test_dynamic_check(self):
        for status, expected in (("ready", "ready"), ("blocked", "blocked"), ("invalid", "unknown")):
            with self.subTest(status=status):
                check = [sys.executable, "-c", f"print({status!r})"]
                self.assertEqual(watch.batch_check(check, timeout=5)["batch_state"], expected)

    def test_handoff_and_duplicate_ack(self):
        f = self.folder
        watch.save_json(f / "watch.json", self.task)
        with patch.object(watch, "AppServer", side_effect=AssertionError("unexpected queue access")):
            self.assertEqual(watch.delivery(f, self.task, self.event, 0), "awaiting_handoff")
            self.assertEqual(watch.delivery(f, {"route": None}, self.event, 0), "recorded")
            with watch.locked(f, "watch.lock"):
                self.assertEqual(self.cli(".", "handoff")["delivery"], "enabled")
            with watch.locked(f, "delivery.lock"), self.assertRaises(watch.WatchInUse):
                watch.delivery(f, self.task, self.event, 0)
            watch.save_json(f / "event.json", self.event)
            self.assertEqual(self.cli(".", "handoff")["delivery"], "terminal_recorded")
            ack = ("ack", "--event", self.event["event_id"])
            self.assertTrue(self.cli(".", *ack)["first_ack"])
            receipt = (f / "received.json").read_bytes()
            self.assertFalse(self.cli(".", *ack)["first_ack"])
            self.assertEqual((f / "received.json").read_bytes(), receipt)
            self.assertEqual(watch.delivery(f, self.task, self.event, 0), "acknowledged")

    def test_only_explicit_rejections_allow_retry(self):
        self.assertEqual(watch.rejected_write(response("WARNING: startup\n" + FULL + "\n")), FULL)
        self.assertEqual(watch.rejected_write(response(BUSY)), BUSY)
        for item in (response("database or disk is full"), response("warning: " + FULL),
                     response(FULL + "\nunknown error"), response(FULL, 0),
                     response(FULL, 1, "Queued message test-id"),
                     response(FULL.replace("queue/add", "queue/list")),
                     response(FULL.replace("13", "14")), response(FULL, -9)):
            self.assertIsNone(watch.rejected_write(item))

    def deliver(self, responses, *, statuses=None, matches=None, seconds=100, ack=False, prior=None,
                recheck=False):
        f = self.folder
        watch.save_json(f / "handoff.json", {"verified_start": True})
        if prior:
            watch.save_json(f / "delivery.json", {"state": prior})
        if recheck:
            self.task.update(recheck=True, poll_seconds=1)
            self.event.update(batch_state="blocked", outcome="failed_or_stopped")
            watch.save_json(f / "event.json", self.event)
        server = MagicMock()
        server.__enter__.return_value = server
        server.thread_status.side_effect = statuses or ["idle"] * 8
        server.queued_event_ids.return_value = matches or []
        clock = Mock(wraps=time)
        self.elapsed = 0
        clock.monotonic.side_effect = lambda: self.elapsed

        def wait(delay):
            self.elapsed += delay
            self.assertLessEqual(self.elapsed, seconds)
            if ack:
                watch.save_json(f / "received.json", {"thread": self.thread,
                                                      "event_id": self.event["event_id"]})

        clock.sleep.side_effect = wait
        checks = [{"batch_state": "blocked"}, {"batch_state": "waiting"}]
        with patch.object(watch, "AppServer", return_value=server), patch.object(watch, "time", clock), \
                patch.object(watch.subprocess, "run", side_effect=responses) as send, \
                patch.object(watch, "batch_check", side_effect=checks):
            state = watch.delivery(f, self.task, self.event, seconds, check=["check"] if recheck else None)
        self.assertEqual(send.call_count, len(responses))
        if len(responses) > 1:
            self.assertEqual(send.call_args_list[0], send.call_args_list[-1])
        return state

    def test_busy_then_recover(self):
        state = self.deliver([response(BUSY), self.ok], statuses=["idle", "active", "idle"])
        self.assertEqual(state, "queued")

    def test_full_then_replay_pending(self):
        self.assertEqual(self.deliver([response(FULL)] * 2, seconds=18), "pending")
        self.assertEqual(self.elapsed, 18)
        saved = watch.read_json(self.folder / "delivery.json")
        self.assertEqual((saved["state"], saved["detail"]), ("pending", FULL))
        self.assertEqual(self.deliver([self.ok]), "queued")

    def test_receipt_during_backoff(self):
        self.assertEqual(self.deliver([response(FULL)], ack=True), "acknowledged")

    def test_resolved_blocker_resumes_waiting(self):
        self.assertEqual(self.deliver([response(FULL)], recheck=True), "revised")
        self.assertFalse((self.folder / "event.json").exists())
        history = self.folder / "rechecks" / (self.event["event_id"] + ".json")
        self.assertEqual(watch.read_json(history)["next_state"], "waiting")
        with patch.object(watch, "batch_check", return_value={"batch_state": "ready",
                                                              "outcome": "process_succeeded"}), \
                patch.object(watch, "dispatch", return_value="queued") as dispatch:
            self.assertEqual(watch.rechecked_batch(self.folder, self.task, ["check"], 0), ("queued", 0))
        new = dispatch.call_args[0][2]
        self.assertEqual(new["batch_state"], "ready")
        self.assertNotEqual(new["event_id"], self.event["event_id"])

    def test_lost_reply_is_not_retried(self):
        timeout = subprocess.TimeoutExpired(["queue"], 30)
        self.assertEqual(self.deliver([response(FULL), timeout]), "uncertain")
        self.assertEqual(self.deliver([]), "uncertain")
        self.assertEqual(self.deliver([], matches=["saved"]), "queued")

    def test_interrupted_send_is_not_retried(self):
        self.assertEqual(self.deliver([], prior="sending"), "uncertain")

    def test_partial_error_is_not_retried(self):
        self.assertEqual(self.deliver([response("No space left on device")]), "uncertain")


if __name__ == "__main__":
    unittest.main()
