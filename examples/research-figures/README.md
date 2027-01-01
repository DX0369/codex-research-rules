# 六种科研图件与配套写作示例

这组虚构的检索研究展示了从方法到证据的六种画法。文献、场馆、测量和案例均为合成材料，仅用于练习信息表达。主张、数字与风格可分别修改。

[绘图技能](../../codex-rules/skills/create-and-review-research-figures/SKILL.md) · [写作技能](../../codex-rules/skills/write-and-review-research-papers/SKILL.md) · [示例源码](../../codex-rules/skills/create-and-review-research-figures/scripts/render_examples.py) · [样式函数](../../codex-rules/skills/create-and-review-research-figures/scripts/plot_style.py)

## 同一批候选，顺序怎样改变？

高亮周五通知，保留其他文档作参照。虚线标出前四名的界线，图中节选五篇候选。注意角标、连线端点和最终证据的对应。`mechanism`，174 mm。

![同一文档由第五位移至第一位](previews/mechanism.png)

## 两次回答为什么不同？

假定系统只依据首条结果回答。把问题、来源、原文与回答分别对齐。示例说明可能发生的情况，无法给出普遍发生的频率。`trace`，174 mm。

![普通开放时间与周五特别通知的回答对照](previews/trace.png)

## 固定读四篇，命中率提高多少？

首轮检索用斜纹，重排用实色，柱长从零起算。示例中每个问题有一篇目标文档，完整候选集超过八篇，Recall at 4 为前四篇中包含目标的题目占比。`paired`，82 mm。

<img src="previews/paired.png" alt="三组文档的前四名命中率" width="410">

## 增加检索篇数后，差距怎样变化？

空心圆和三角形分别表示首轮检索与重排。两条线之间的浅色表示差距，右上角数字给出竖虚线处的提升，单位为百分点。三个面板共用坐标范围。`curves`，174 mm。

![三种集合随检索深度增加的命中曲线](previews/curves.png)

**结果段示例**　增加检索篇数后，重排在公告上仍有优势。从前四篇扩展到前八篇，命中率增益从 16 个百分点降至 14 个百分点。手册上的增益在这两个位置都只有 1 个百分点。

正式写作时，若一个段落只讨论检索深度，通常保留曲线就够了。参见[图注与正文分工](../../codex-rules/skills/write-and-review-research-papers/references/revision-and-review.md#让图注和正文分工)。

## 更高的命中率需要多少时间？

每个点对应独立的示例配置。延迟越低、命中率越高越好。菱形标出非支配配置，虚线仅引导阅读。这里演示另一组运行配置，未与前两图逐一配对。`frontier`，82 mm。

<img src="previews/frontier.png" alt="延迟和前四名命中率的非支配点" width="410">

## 哪些差异在平均后消失了？

左侧按集合给出相对首次检索的命中率变化，右侧为三组等权平均，单位均为百分点。横线为五次合成测量的最小值至最大值，圆点为均值。按日期过滤在两组下降、另一组提高。比较时同时看符号和颜色。`effects`，174 mm。

![五种策略分项变化以及平均效果和范围](previews/effects.png)

## 复绘

在已有 Matplotlib 和 NumPy 的 Python 环境中，从仓库根目录运行以下命令。选择自己的输出目录，同名文件会被覆盖。

```bash
python codex-rules/skills/create-and-review-research-figures/scripts/render_examples.py --out tmp/figure-demo
```

用 `--only curves` 指定一种示例，或用 `--formats pdf svg` 选择输出格式。默认生成 PDF、保留可编辑文字的 SVG 和 300 dpi PNG。脚本使用 Matplotlib 自带字体。复用样式时按目标期刊和实际栏宽修改。插入论文前请用自己的数据、来源和图注替换合成材料。

比较风格时将以下参数加到命令中，分别输出到不同目录。

- `--only paired --palette mint --texture opposed` 对比双向斜纹与默认的单侧斜纹。
- `--only curves --no-gap` 查看取消填色后能否读出关键差异。
- `--only frontier --highlight D` 用星形标出讨论点 D，不改变前沿或配置优劣。

更多选色和标记用法见[视觉设计](../../codex-rules/skills/create-and-review-research-figures/references/visual-design.md)。
