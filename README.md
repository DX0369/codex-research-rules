# Codex 科研规则与技能

面向科研开发和远程实验的一套 [AGENTS.md](codex-rules/AGENTS.md) 与 [Codex Skills](codex-rules/skills/)。减少过度防御、错误兜底和重复验证，帮助整理调研、数据版本与实验产物。支持多会话协作，接通通知后，远程任务结束可由原会话继续验收。

## 交给 Coding Agent 安装

在要使用 Codex 的环境中，把下面整段发给 Coding Agent。

```text
请安装 https://github.com/DX0369/codex-research-rules 的科研规则与技能。默认使用 main，我指定 Git 标签时按指定版本安装。

1. 找到当前环境实际使用的个人 CODEX_HOME，默认是 ~/.codex。将 codex-rules/AGENTS.md 安装为全局规则。已有规则时先备份，再合并相容内容。
2. 将 codex-rules/skills/ 下的完整 Skill 目录安装到 CODEX_HOME/skills/，包括其中的脚本。遇到规则或同名 Skill 冲突时，完成其余安装并列出待确认项。
3. 回读目标文件，告诉我使用的版本、安装位置和已安装的 Skill。需要本机会话复盘时，可一并从 codex-rules/local-skills/ 安装 codex-usage-review。
```

需要远程任务回调时，参见 [Codex App SSH](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host) 或 [VS Code Remote-SSH 接入](integrations/vscode/README.md)。
