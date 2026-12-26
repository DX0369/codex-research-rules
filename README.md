# Codex 科研规则与技能

一套在实际科研项目中持续迭代的 [AGENTS.md](codex-rules/AGENTS.md) 和 [Codex Skills](codex-rules/skills/)，覆盖文献调研、代码实现、实验运行、论文写作、制图与汇报。

全局规则约定 Codex 如何写代码、组织文件和判断实验结果。技能可以按需使用，例如接着上次的调研补查新论文，或让原会话在远程训练结束后继续验收。

## 有哪些功能

| 场景 | 功能 |
|---|---|
| [科研编程](codex-rules/AGENTS.md) | 减少过度防御、错误兜底和重复验证。正常执行与故障恢复共用核心逻辑。 |
| [项目管理](codex-rules/skills/init-research-project-docs/SKILL.md) | 组织代码、数据、模型和实验产物，维护项目说明与[研究进展](codex-rules/skills/update-research-project-state/SKILL.md)，[清理前核对文件用途](codex-rules/skills/review-cleanup-candidates/SKILL.md)。 |
| [文献调研](codex-rules/skills/review-research-topic/SKILL.md) | 整理论文、参考实现和已有结论，针对尚未解决的问题补查文献，评估[复现可行性](codex-rules/skills/review-reproduction-feasibility/SKILL.md)。 |
| [实验设计与运行](codex-rules/skills/prepare-research-run/SKILL.md) | 明确实验协议、对照条件和验收标准。按整批耗时与资源消耗选择训练、推理和数据生成配置，支持断点恢复。 |
| [多会话协作](codex-rules/skills/coordinate-research-chats/SKILL.md) | 总控协调依赖和共享资源，每项交付由一位负责人推进、排障和首次验收。 |
| [长任务托管](codex-rules/skills/watch-research-run/SKILL.md) | 跟踪 Linux 后台任务和 Slurm 作业。接通通知后，在整批任务可验收或故障需要干预时自动唤醒原会话。 |
| [实验审计](codex-rules/skills/audit-experiment-status/SKILL.md)与[交接](codex-rules/skills/handoff-research-project/SKILL.md) | 核对实际进度、样本覆盖、失败记录和产物有效性，整理接手所需的证据与下一步。 |
| [论文写作](codex-rules/skills/research-writing/SKILL.md) | 从研究问题和实验证据组织论文主线，起草和修订正文、附录及审稿回复。 |
| [科研制图](codex-rules/skills/research-figures/SKILL.md) | 设计和审阅数据图、方法示意图、图文摘要与结果表，在实际刊登尺寸下检查可读性。 |
| [科研汇报](codex-rules/skills/research-presentation/SKILL.md) | 准备论文分享和组会汇报，制作逐页提纲、可编辑 PPTX 和讲稿，也可沿用旧稿局部修改。 |

## 安装与更新

在要使用 Codex 的环境中，把下面整段发给 Coding Agent。

```text
请安装或更新 https://github.com/DX0369/codex-research-rules 中的科研规则和技能。

1. 获取 main 分支的最新版本。如果我指定了标签或提交，使用指定版本。
2. 确认当前环境实际使用的个人 CODEX_HOME，默认是 ~/.codex。修改已有规则或技能前，先将受影响的文件备份到技能目录之外。
3. 将 codex-rules/AGENTS.md 安装为 CODEX_HOME/AGENTS.md。已有规则时保留个人定制，合并相容内容，避免重复追加。
4. 将 codex-rules/skills/ 下的各个技能目录完整安装到 CODEX_HOME/skills/，包括脚本。更新时保留个人修改。仅在我需要本机会话复盘时，额外安装 codex-rules/local-skills/codex-usage-review/。
5. 核对项目目录、实验记录工具、模型和推理等级是否适合当前环境。遇到无法合并的冲突时，保留原文件，完成其余安装并列出待确认项。
6. 回读安装结果，告诉我版本、安装位置、已安装或更新的技能和待调整的配置。如有备份，说明位置和恢复方法。
```

**安装前可按项目调整默认约定。** 仓库使用中文、`UTC+08:00`、`PROJECT.md` 和 `PROJECT_STATE.md`，正式训练默认用 SwanLab。已有项目可沿用自己的目录、文档和记录工具，并同步调整相关规则和技能。子 Agent 的模型与推理等级偏好可按账号支持情况和额度调整或删除。外部服务沿用自己的凭据管理方式，私有配置不要提交到公开仓库。

## 使用示例

**开展实验**

> 帮我制定实验计划，说明要改哪些代码、文件怎么组织、实验怎么跑，以及如何验证最终结果。

**托管远程任务**

> 按已确认的协议、资源和预算启动训练，用 watch-research-run 托管。分片进度只做记录。遇到工程故障，在授权范围内修复并恢复。整批结束后回到这个会话验收和分析结果。

**多会话协作**

> 你作为总控，按现有分工把任务分发给各会话。确认接手后结束本轮，由各负责人跟踪进度并完成首次验收。遇到跨组阻塞或需要统一判断时再通知你。

**论文写作与制图**

> 根据已有实验结果梳理论文主线，说明各项实验分别支持什么结论，规划各节内容和核心图表，明确正文与附录的分工。

远程任务自动唤醒需要接入能访问原会话的 Codex 后台。参见 [Codex App SSH](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host)、[VS Code Remote-SSH 接入](integrations/vscode/README.md) 和 [长任务托管技能](codex-rules/skills/watch-research-run/SKILL.md)。
