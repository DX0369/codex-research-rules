# Codex 科研规则与技能

一套在机器学习和大模型研究中持续迭代的 [AGENTS.md](codex-rules/AGENTS.md) 和 [Codex Skills](codex-rules/skills/)。从读论文、选题、查文献、设计对照、写代码和跑实验，到解释结果、写论文与做汇报，都可以按需使用。

你决定研究目标、关键取舍和资源边界。Codex 负责把目标拆成能验收的工作，在授权内优化实现、处理故障和接续实验。规则强调少做重复验证，避免用默认值掩盖缺测，保持代码、数据版本与实验产物清晰可追溯。

## 按研究问题选择入口

| 现在要解决什么 | 可以交给 Codex 的工作 |
|---|---|
| 这篇论文的关键思想是什么 | [精读论文](codex-rules/skills/paper-reading/SKILL.md)，用实例解释机制和关键证据，判断哪些经验可以迁移。 |
| 别人已经做到了哪里 | 复用已有[调研](codex-rules/skills/review-research-topic/SKILL.md)，按实际做法查找先例，核对[复现条件](codex-rules/skills/review-reproduction-feasibility/SKILL.md)。 |
| 这个问题值得投入吗 | [比较选题与方案](codex-rules/skills/review-research-idea/SKILL.md)，看最强替代方案还留下什么问题，估计检验关键假设的成本。 |
| 怎样尽快得到可信结果 | 从关键假设倒推[实验计划与运行](codex-rules/skills/prepare-research-run/SKILL.md)，写清对照、代码入口、资源、恢复与验收条件。 |
| 实验完成了吗 | [审计运行和产物](codex-rules/skills/audit-experiment-status/SKILL.md)，分别核对作业状态、样本覆盖与结果有效性。 |
| 提升来自哪里，还值得继续吗 | [分析科研结果](codex-rules/skills/analyze-research-results/SKILL.md)，比较收益与退化，判断证据能支持的结论，提出下一步取舍。 |
| 怎样把发现讲清楚 | [起草或重组论文](codex-rules/skills/research-writing/SKILL.md)，按需独立审阅、准备审稿回复和投稿材料。设计[图表](codex-rules/skills/research-figures/SKILL.md)，制作[可编辑的科研汇报](codex-rules/skills/research-presentation/SKILL.md)。 |

沿用已有项目结构，也可以[初始化项目文档](codex-rules/skills/init-research-project-docs/SKILL.md)、[更新当前进展](codex-rules/skills/update-research-project-state/SKILL.md)、[审查清理与重构需求](codex-rules/skills/review-cleanup-candidates/SKILL.md)或[交接项目](codex-rules/skills/handoff-research-project/SKILL.md)。

长期项目可按成果[协调多个会话](codex-rules/skills/coordinate-research-chats/SKILL.md)。[长任务托管](codex-rules/skills/watch-research-run/SKILL.md)支持 Slurm 和普通 Linux 进程。接通回调并完成交接后，整批可验收或遇到需要干预的阻塞时，原会话可以接着处理。接入见 [Codex App SSH](https://learn.chatgpt.com/docs/remote-connections#connect-to-an-ssh-host) 和 [VS Code Remote-SSH](integrations/vscode/README.md)。

选题、论文精读、实验设计与写作等环节参考了 [hzwer/WritingAIPaper](https://github.com/hzwer/WritingAIPaper) 的经验。相关方法已融入对应技能，可单独使用。

## 交给 Coding Agent 安装或更新

在使用 Codex 的环境中发送下面这段话。按需把第二行改成“仅安装全局规则”或“仅安装指定技能”，并列出技能名。首次体验只需 `analyze-research-results`。

```text
请安装或更新仓库 https://github.com/DX0369/codex-research-rules 中的科研规则和技能。默认用 main，我指定标签或提交时用指定版本。
安装范围为整套全局规则和通用技能。

1. 确认当前环境、实际 CODEX_HOME 和 Codex 能发现的规则及技能目录。只改所选范围。变更前把受影响的旧文件备份到加载目录之外。
2. 选装全局规则时，把 codex-rules/AGENTS.md 合并到 CODEX_HOME/AGENTS.md，保留个人定制，避免重复追加。若 AGENTS.override.md 优先加载，保留它并说明影响。
3. 选装技能时，从 codex-rules/skills/ 完整复制所选目录，包括脚本。更新已有安装时沿用实际加载位置，避免同名重复。新装个人技能优先使用 ~/.agents/skills/，仅限指定项目时使用该项目的 .agents/skills/。保留个人修改。
4. 仅在我需要本机会话复盘时，额外安装 codex-rules/local-skills/codex-usage-review/。不能安全合并的冲突保留原件，继续其余安装。
5. 回读文件，核实实际可发现的入口，说明版本、位置、所选技能、备份和恢复方式，以及尚待确认或需新会话验证的事项。
```

[全局规则](codex-rules/AGENTS.md)末节集中说明本仓库的默认配置。安装前可按团队情况调整中文、`UTC+08:00`、项目文档名与目录、SwanLab、模型与推理等级、下载限制和镜像。保留已有项目约定，换用其他记录工具时一并调整续跑方式。私有凭据留在自己的环境中。参见官方[规则加载顺序](https://learn.chatgpt.com/docs/agent-configuration/agents-md)与[技能目录](https://learn.chatgpt.com/docs/build-skills)。

## 第一次试用

在能看到新技能的会话里发送下面的请求。只用题面数据，无需 GPU、实验服务或远程服务器。

> 请用 $analyze-research-results 分析同一批 100 道题的结果。A 和 B 都对 60 道，只有 A 对 8 道，只有 B 对 12 道，两者都错 20 道。B 新增答对的 12 道中，有 10 道是 A 耗尽了生成预算。B 的收益来自哪里？能否据此说它的推理能力更强？只分析已有结果。

可以检查回答是否同时解释了新增的 12 道、退化的 8 道和净增的 4 道，以及为什么这些数据还不足以把提升归因于推理能力。

准备自己的实验时，也可以直接说“根据已有结果，找出最能改变判断的对照，说明代码怎么改、实验怎么跑、怎样验收。先给计划。”
