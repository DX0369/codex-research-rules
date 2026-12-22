# Codex 科研规则与技能

面向科研开发和远程实验的一套 [AGENTS.md](codex-rules/AGENTS.md) 与 [Codex Skills](codex-rules/skills/)。减少过度防御、错误兜底和重复验证，帮助整理调研、数据版本与实验产物。支持多会话协作，接通通知后，远程任务结束可由原会话继续验收。 科研汇报提供逐页提纲、可编辑 PPTX 和旧稿修订流程。[科研汇报技能](codex-rules/skills/research-presentation/SKILL.md) 科研写作涵盖论文提纲、起草、改稿与审校。[科研写作技能](codex-rules/skills/research-writing/SKILL.md) 科研制图涵盖论文数据图、机制图与图文摘要的制作和审阅。[科研制图技能](codex-rules/skills/research-figures/SKILL.md)

安装前请按自己的项目核对几个默认约定。`PROJECT.md`、`PROJECT_STATE.md`、目录组织、中文和 `UTC+08:00` 是这套配置采用的约定。已有项目优先沿用自己的文档和目录，改动文档名时同步调整相关技能中的引用。正式训练的 SwanLab 规则可换成现有记录工具，续跑记录按实际平台调整。模型与推理等级也可按账号可用选项和额度调整。Plus 额度紧张时，可以降低推理等级、换用合适的模型，或删除 `Astra max` 的固定委托偏好。

## 交给 Coding Agent 安装

在要使用 Codex 的环境中，把下面整段发给 Coding Agent。

```text
请安装 https://github.com/DX0369/codex-research-rules 的科研规则与技能。默认使用 main，我指定 Git 标签时按指定版本安装。

1. 找到当前环境实际使用的个人 CODEX_HOME，默认是 ~/.codex。将 codex-rules/AGENTS.md 安装为全局规则。已有规则时先备份，再合并相容内容。
2. 将 codex-rules/skills/ 下的完整 Skill 目录安装到 CODEX_HOME/skills/，包括其中的脚本。遇到规则或同名 Skill 冲突时，完成其余安装并列出待确认项。
3. 回读目标文件，告诉我使用的版本、安装位置和已安装的 Skill。需要本机会话复盘时，可一并从 codex-rules/local-skills/ 安装 codex-usage-review。
```

需要远程任务回调时，参见 [Codex App SSH](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host) 或 [VS Code Remote-SSH 接入](integrations/vscode/README.md)。
