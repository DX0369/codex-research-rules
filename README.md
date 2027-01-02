# Codex 科研规则与技能

一套在机器学习和大模型研究中持续迭代的 [AGENTS.md](codex-rules/AGENTS.md) 和 [Codex Skills](codex-rules/skills/)。从读论文、选题、查文献、设计对照、写代码和跑实验，到解释结果、写论文与做汇报，都可以按需使用。

你决定研究目标、关键取舍和资源边界。Codex 负责把目标拆成能验收的工作，在授权内优化实现、处理故障和接续实验。规则强调少做重复验证，避免用默认值掩盖缺测，保持代码、数据版本与实验产物清晰可追溯。

## 按研究问题选择入口

| 现在要解决什么 | 可以交给 Codex 的工作 |
|---|---|
| 这篇论文的关键思想是什么 | [精读论文](codex-rules/skills/read-and-explain-papers/SKILL.md)，用实例解释机制和关键证据，判断哪些经验可以迁移。 |
| 别人已经做到了哪里 | 复用已有[调研](codex-rules/skills/review-literature-and-check-novelty/SKILL.md)，按实际做法查找先例，核对[复现条件](codex-rules/skills/review-reproduction-feasibility/SKILL.md)。 |
| 这个问题值得投入吗 | [比较选题与方案](codex-rules/skills/evaluate-research-ideas/SKILL.md)，看最强替代方案还留下什么问题，估计检验关键假设的成本。 |
| 怎样尽快得到可信结果 | 从关键假设倒推[实验计划与运行](codex-rules/skills/plan-and-run-experiments/SKILL.md)，写清对照、代码入口、资源、恢复与验收条件。 |
| 能否根据新结果继续研究 | 明确授权后，由[自主科研迭代](codex-rules/skills/conduct-autonomous-research/SKILL.md)比较下一项假设与实验，按证据和预算接续、转向或收尾。 |
| 实验完成了吗 | [审计运行和产物](codex-rules/skills/audit-experiment-status/SKILL.md)，分别核对作业状态、样本覆盖与结果有效性。 |
| 提升来自哪里，还值得继续吗 | [分析科研结果](codex-rules/skills/analyze-research-results/SKILL.md)，比较收益与退化，判断证据能支持的结论，提出下一步取舍。 |
| 怎样把发现讲清楚 | [起草或重组论文](codex-rules/skills/write-and-review-research-papers/SKILL.md)，按需独立审阅、准备审稿回复和投稿材料。设计[图表](codex-rules/skills/create-and-review-research-figures/SKILL.md)，制作[可编辑的科研汇报](codex-rules/skills/prepare-research-presentations/SKILL.md)。 |

沿用已有项目结构，也可以[初始化项目文档](codex-rules/skills/init-research-project-docs/SKILL.md)、[更新当前进展](codex-rules/skills/update-research-project-state/SKILL.md)、[审查清理与重构需求](codex-rules/skills/review-project-structure-and-cleanup/SKILL.md)或[交接项目](codex-rules/skills/handoff-research-project/SKILL.md)。

长期项目可按成果[协调多个会话](codex-rules/skills/coordinate-research-chats/SKILL.md)。[长任务托管](codex-rules/skills/watch-research-run/SKILL.md)支持 Slurm 和普通 Linux 进程。接通回调并完成交接后，整批可验收或遇到需要干预的阻塞时，原会话可以接着处理。接入见 [Codex App SSH](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host) 和 [VS Code Remote-SSH](integrations/vscode/README.md)。

选题、论文精读、实验设计与写作等环节参考了 [hzwer/WritingAIPaper](https://github.com/hzwer/WritingAIPaper) 的经验。相关方法已融入对应技能，可单独使用。

实验、协作、写作与制图等技能按任务读取 `references/`，外部链接供追溯和延伸阅读。可按需要看[研究决策案例](codex-rules/skills/conduct-autonomous-research/references/research-decisions.md)、[论文组织方法](codex-rules/skills/write-and-review-research-papers/references/paper-structure.md)、[论文实例](codex-rules/skills/write-and-review-research-papers/references/paper-examples.md)和[六种科研图件示例](examples/research-figures/README.md)。安装时保留整个技能目录，旧版升级请核对[技能改名表](#技能改名表)。维护者可用[科研行为案例](tests/research-workflows.md)检查更新是否改变了关键判断。

## 交给 Coding Agent 安装或更新

在使用 Codex 的环境中发送下面这段话。按需把第二行改成“仅安装全局规则”或“仅安装指定技能”，并列出技能名。首次体验只需 `analyze-research-results`。

```text
请安装或更新仓库 https://github.com/DX0369/codex-research-rules 中的科研规则和技能。默认用 main，我指定标签或提交时用指定版本。
安装范围为整套全局规则和通用技能。

1. 确认当前环境、实际 CODEX_HOME 和 Codex 能发现的规则及技能目录。只改所选范围。变更前把受影响的旧文件备份到加载目录之外。
2. 选装全局规则时，把 codex-rules/AGENTS.md 合并到 CODEX_HOME/AGENTS.md，保留个人定制，避免重复追加。若 AGENTS.override.md 优先加载，保留它并说明影响。
3. 升级所选技能时先查仓库 README 中的技能改名表。已有旧名时核实调用方和自定义内容，备份并安装验证新入口后，退役确认属于旧版本的文件。保留未核实的改动并说明冲突，避免同一技能被重复发现。
4. 选装技能时，从 codex-rules/skills/ 完整复制所选目录，包括脚本。更新已有安装时沿用实际加载位置，避免同名重复。新装个人技能优先使用 ~/.agents/skills/，仅限指定项目时使用该项目的 .agents/skills/。保留个人修改。
5. 仅在我需要本机会话复盘时，额外安装 codex-rules/local-skills/codex-usage-review/。不能安全合并的冲突保留原件，继续其余安装。
6. 回读文件，核实实际可发现的入口，说明版本、位置、所选技能、备份和恢复方式，以及尚待确认或需新会话验证的事项。
```

[全局规则](codex-rules/AGENTS.md)末节集中说明本仓库的默认配置。安装前可按团队情况调整中文、`UTC+08:00`、项目文档名与目录、SwanLab、模型与推理等级、下载限制和镜像。保留已有项目约定，换用其他记录工具时一并调整续跑方式。私有凭据留在自己的环境中。参见官方[规则加载顺序](https://learn.chatgpt.com/docs/agent-configuration/agents-md)与[技能目录](https://learn.chatgpt.com/docs/build-skills)。

## 第一次试用

在能看到新技能的会话里发送下面的请求。只用题面数据，无需 GPU、实验服务或远程服务器。

> 请用 $analyze-research-results 分析同一批 100 道题的结果。A 和 B 都对 60 道，只有 A 对 8 道，只有 B 对 12 道，两者都错 20 道。B 新增答对的 12 道中，有 10 道是 A 耗尽了生成预算。B 的收益来自哪里？能否据此说它的推理能力更强？只分析已有结果。

可以检查回答是否同时解释了新增的 12 道、退化的 8 道和净增的 4 道，以及为什么这些数据还不足以把提升归因于推理能力。

准备自己的实验时，也可以直接说“根据已有结果，找出最能改变判断的对照，说明代码怎么改、实验怎么跑、怎样验收。先给计划。”

需要持续研究时，按项目实际情况指定授权。仅守护既定实验时，跑完并验收即可。跨回合自动接续需要先接通上面的长任务回调。

> 在接下来 8 小时内，围绕当前研究目标自主探索。沿用已确认的数据、评价标准和资源预算，允许调整排序方法并运行对应实验。每轮结果出来后分析并选择下一步。目标达成或继续投入价值不足时提前总结。

## 技能改名表

从 `2026-12-31.2` 起使用以下名称。同步修改仍在使用的提示词、路径和调用入口，历史记录保留原名。

| 旧名 | 当前名称 |
|---|---|
| `paper-reading` | [`read-and-explain-papers`](codex-rules/skills/read-and-explain-papers/SKILL.md) |
| `review-research-topic` | [`review-literature-and-check-novelty`](codex-rules/skills/review-literature-and-check-novelty/SKILL.md) |
| `review-research-idea` | [`evaluate-research-ideas`](codex-rules/skills/evaluate-research-ideas/SKILL.md) |
| `prepare-research-run` | [`plan-and-run-experiments`](codex-rules/skills/plan-and-run-experiments/SKILL.md) |
| `review-cleanup-candidates` | [`review-project-structure-and-cleanup`](codex-rules/skills/review-project-structure-and-cleanup/SKILL.md) |
| `research-writing` | [`write-and-review-research-papers`](codex-rules/skills/write-and-review-research-papers/SKILL.md) |
| `research-figures` | [`create-and-review-research-figures`](codex-rules/skills/create-and-review-research-figures/SKILL.md) |
| `research-presentation` | [`prepare-research-presentations`](codex-rules/skills/prepare-research-presentations/SKILL.md) |
