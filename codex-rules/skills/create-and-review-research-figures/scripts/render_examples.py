"""Six synthetic paper illustrations. No project files, network or model access.

Run with --out <new-directory>. Optionally select a single example with --only.
All values, names and document excerpts below are invented for layout practice.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.patches import Circle, Polygon, Rectangle, FancyArrowPatch
from matplotlib.lines import Line2D
from matplotlib.offsetbox import AnnotationBbox, HPacker, TextArea
import numpy as np

from plot_style import (GRID, INK, MUTED, OCHRE, PALETTES, RULE, TEAL,
                        bar_styles, export, line_styles, panels, paper_style, shared_legend)


# Percent of questions with supporting evidence among the first k documents.
# Row = collection, column = rank budget. The bars and curves share the same source.
SETS = ("Catalogs", "Manuals", "Notices")
BASE = np.array([[24, 41, 53, 61, 66, 69, 71, 72],
                 [39, 54, 64, 71, 75, 78, 80, 81],
                 [18, 32, 42, 49, 54, 57, 59, 61]])
RERANK = np.array([[37, 56, 67, 74, 78, 80, 81, 82],
                   [43, 57, 66, 72, 76, 79, 80, 82],
                   [30, 48, 59, 65, 69, 72, 74, 75]])


def paired(palette="sky", texture="single"):
    """Compare absolute levels at a fixed rank budget. Keep a real zero."""
    fig, ax = panels(82, 59)
    fig.subplots_adjust(left=.183, bottom=.228, right=.964, top=.793)
    x = np.arange(len(SETS))
    for style, offset, y, name in zip(bar_styles(palette, texture), (-.177, .177),
                                      (BASE[:, 3], RERANK[:, 3]), ("First pass", "Re-ranked")):
        bars = ax.bar(x + offset, y, .33, label=name, **style)
        ax.bar_label(bars, padding=2.3, color=INK, fontsize=8)
    ax.set(ylim=(0, 100), yticks=[0, 25, 50, 75, 100], ylabel="Recall at 4 (%)")
    ax.set_xticks(x, SETS)
    ax.tick_params(axis="x", length=0, pad=8, colors=INK)
    ax.grid(axis="y")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    shared_legend(fig, ax, y=.978, columnspacing=1.4)
    return fig


def curves(palette="sky", gap=True):
    """Show when gains occur. No interpolation beyond straight line segments."""
    fig, axes = panels(174, 60, ncols=3, sharex=True, sharey=True)
    fig.subplots_adjust(left=.087, bottom=.225, right=.985, top=.744, wspace=.185)
    k = np.arange(1, 9)
    for i, ax in enumerate(axes):
        ax.set_title(f"({chr(97 + i)})  {SETS[i]}", loc="left", pad=7)
        delta = RERANK[i, 3] - BASE[i, 3]
        ax.set_title(f"{delta:+d} pp", loc="right", color=PALETTES[palette][1][0],
                     fontsize=8.4, pad=7)
        ax.set(xlim=(.74, 8.26), ylim=(10, 90), xticks=[1, 2, 4, 6, 8],
               yticks=[20, 40, 60, 80])
        ax.grid(axis="y")
        if gap:
            # The space between the observed curves is not a statistical interval.
            ax.fill_between(k, BASE[i], RERANK[i], color=PALETTES[palette][1][1],
                            alpha=.20, lw=0, zorder=0)
        guide = ax.axvline(4, lw=.75, color=MUTED, zorder=1, ls=(0, (2, 2)),
                           label="Gap at k = 4 (pp)")
        for y, style in zip((BASE[i], RERANK[i]), line_styles(palette)):
            ax.plot(k, y, **{key: style[key] for key in ("color", "lw", "ls")})
            # Keep both symbols visible at the shared value in Manuals, k = 7.
            ax.scatter(k, y, marker=style["marker"], s=style["ms"]**2,
                       facecolor=style["mfc"], edgecolor=style.get("mec", style["color"]),
                       linewidth=style["mew"], zorder=3)
    axes[0].set_ylabel("Recall (%)")
    fig.text(.535, .033, "Documents retrieved, k", ha="center", va="bottom")
    handles = [Line2D([], [], label=name, **style) for name, style in
               zip(("First pass", "Re-ranked"), line_styles(palette))]
    fig.legend(handles=[*handles, guide], loc="upper center",
               bbox_to_anchor=(.53, .996), ncol=3, columnspacing=1.8, handlelength=2.5)
    return fig


STRATEGIES = ["Re-rank", "Expand query", "Filter by date", "Match aliases", "Combine all"]
CHANGES = np.array([RERANK[:, 3] - BASE[:, 3], [6, -4, 8], [-5, -7, 9],
                    [11, 3, -2], [15, -1, 18]])


def effects():
    """Pair equal-weight means with the collection values that generated them."""
    names, changes = STRATEGIES, CHANGES
    # Synthetic min/max across five illustrative runs; not a confidence interval.
    means = changes.mean(axis=1)
    offsets = np.array([[-2, 1, 0, -1, 2], [-5, 2, 0, -1, 4], [-3, 1, -1, 0, 3],
                        [-2, -1, 0, 1, 2], [-4, 2, -1, 0, 3]])
    runs = means[:, None] + offsets
    fig, (mat, dots) = panels(174, 69, ncols=2, gridspec_kw={"width_ratios": [1, 1.34]})
    fig.subplots_adjust(left=.191, bottom=.16, right=.90, top=.70, wspace=.23)
    mat.set_title("(a)  By collection", loc="left", pad=25)
    dots.set_title("(b)  Mean and range over five runs", loc="left", pad=25)
    # Symmetric, zero-centred scale. Cell labels preserve the sign in grayscale.
    cmap = colors.LinearSegmentedColormap.from_list("delta", ["#E87455", "#FFFCF8", "#36B8AF"])
    mat.imshow(changes, aspect="auto", cmap=cmap, vmin=-18, vmax=18, interpolation="none")
    mat.set_xticks(range(3), SETS)
    mat.xaxis.tick_top()
    mat.set_yticks(range(len(names)), names)
    mat.tick_params(length=0, colors=INK, pad=5)
    for spine in mat.spines.values():
        spine.set_visible(False)
    for x in [.5, 1.5]:
        mat.axvline(x, color="white", lw=2)
    for j, row in enumerate(changes):
        mat.axhline(j + .5, color="white", lw=2)
        for i, v in enumerate(row):
            mat.text(i, j, f"{v:+d}".replace("-", "−"), ha="center", va="center")
    dots.set(ylim=mat.get_ylim(), yticks=[], xlim=(-6.5, 16.2), xticks=[-5, 0, 5, 10, 15])
    dots.spines["left"].set_visible(False)
    dots.axvline(0, lw=.8, color=MUTED, linestyle=(0, (3, 2)))
    dots.grid(axis="x")
    highlight = names.index("Filter by date")
    dots.axhspan(highlight-.46, highlight+.46, color="#FCF1E9", lw=0, zorder=0)
    mat.get_yticklabels()[highlight].set_weight("bold")
    for j, (avg, samples) in enumerate(zip(means, runs)):
        hue = TEAL if avg > 0 else OCHRE if avg < 0 else MUTED
        dots.plot([samples.min(), samples.max()], [j, j], color=hue, lw=1.15,
                  marker="|", ms=5, mew=1)
        dots.plot(avg, j, marker="o", ms=6.4, mfc=hue, mec="white", mew=.8)
        dots.text(1.13, j, f"{avg:+.1f}".replace("-", "−"), va="center", ha="right",
                  transform=dots.get_yaxis_transform(), color=hue, fontsize=7.8)
    dots.xaxis.tick_top()
    dots.tick_params(axis="x", pad=5, length=0)
    dots.spines["bottom"].set_visible(False)
    dots.text(1.13, 1.052, "Mean", transform=dots.transAxes, ha="right", va="bottom",
              color=INK, fontsize=7.4)
    dots.set_xlabel("Change in recall at 4 (pp)", labelpad=7)
    mat.set_xlabel("Change in recall at 4 (pp)", labelpad=7)
    return fig


def frontier(highlight=None):
    """Connect only observed nondominated operating points, sorted by latency."""
    configs = [(14, 49, "A"), (26, 62, "B"), (43, 70, "C"),
               (65, 74, "D"), (91, 75, "E"), (24, 45, ""), (36, 55, ""),
               (48, 52, ""), (54, 65, ""), (73, 57, ""), (80, 70, ""),
               (91, 63, ""), (63, 60, ""), (84, 48, "")]
    fig, ax = panels(82, 59)
    fig.subplots_adjust(left=.183, bottom=.228, right=.964, top=.793)
    best = -np.inf
    keep = []
    for x, y, label in sorted(configs, key=lambda c: (c[0], -c[1])):
        if y > best:
            keep.append((x, y))
            best = y
            ax.annotate(label, (x, y), (0, 6), textcoords="offset points",
                        color=TEAL, ha="center", size=7.5, weight="bold")
        else:
            ax.plot(x, y, "o", mfc="#E4DDF7", mec="#7866A7", ms=4.6, mew=.75)
    ax.plot(*zip(*keep), "D", color=TEAL, ms=6, mec="white", mew=.7,
            linestyle=(0, (3, 2)), lw=1.25)
    # The final pair illustrates marginal cost, without assuming a budget.
    dx, dy = np.subtract(keep[-1], keep[-2])
    ax.text(10, 81, "D to E", color=INK, weight="bold", va="top", fontsize=7.3)
    ax.text(10, 76.5, f"{dx:+d} ms, {dy:+d} pp", color=MUTED, va="top", fontsize=7.3)
    if highlight:
        x, y = next((x, y) for x, y, key in configs if key == highlight)
        ax.plot(x, y, "*", ms=10, mfc="#F6B33F", mec=INK, mew=.55, zorder=5)
    ax.set(xlim=(6, 100), ylim=(40, 83), xticks=range(20, 101, 20), yticks=[40, 50, 60, 70, 80],
           xlabel="Latency per query (ms)", ylabel="Recall at 4 (%)")
    ax.grid(axis="y")
    handles = [Line2D([], [], color=TEAL, marker="D", ms=4, lw=0, label="Pareto frontier"),
               Line2D([], [], color="#7866A7", marker="o", ms=4, mfc="#E4DDF7", lw=0, label="Dominated")]
    if highlight:
        handles.append(Line2D([], [], marker="*", ms=8, mfc="#F6B33F", mec=INK, mew=.55,
                              lw=0, label="Focus"))
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(.52, .978),
               ncol=len(handles), columnspacing=1.1, handlelength=1)
    return fig

# Diagram and trace coordinates use physical points, with y increasing downwards.
def canvas(height):
    width = 174 / 25.4 * 72
    fig, ax = panels(174, height * 25.4 / 72)
    ax.set_position([0, 0, 1, 1])
    ax.set(xlim=(0, width), ylim=(height, 0))
    ax.set_axis_off()
    return fig, ax


def label(ax, x, y, text, color=INK, size=8, bold=False, align="left", **kw):
    return ax.text(x, y, text, color=color, fontsize=size,
                   weight="bold" if bold else "normal", va="center", ha=align, **kw)


def line(ax, x1, y1, x2, y2, color=RULE, width=.65, **kw):
    ax.plot([x1, x2], [y1, y2], color=color, lw=width, **kw)


def museum(ax, x, y):
    """Front elevation drawn from geometric primitives."""
    def box(dx, dy, w, h, fill):
        ax.add_patch(Rectangle((x+dx, y+dy), w, h, ec=INK, fc=fill, lw=.85))
    ax.add_patch(Circle((x+53, y+4), 11, fc="#FFD699", ec="none", zorder=0))
    box(6, 15, 48, 26, "#DBEEF9")
    box(25, 27, 10, 14, "#497BA2")
    box(29.7, 27, .6, 14, "white")
    for dx in (10, 22, 34, 46):
        box(dx, 16, 4, 25, "white")
        box(dx-1, 16, 6, 3, "#DCE3F4")
    box(2, 12, 56, 4, "#80B9E2")
    box(4, 41, 52, 3, "#C3D2EC")
    box(0, 44, 60, 3, "#80B9E2")
    ax.add_patch(Polygon([(x, y+12), (x+30, y-2), (x+60, y+12)],
                         ec=INK, fc="#B4DDF1", lw=1))
    ax.add_patch(Circle((x+30, y+6), 2.4, fc="#FEC385", ec=INK, lw=.75))


def mechanism(palette="sky"):
    """Use one query to show an observed rank change rather than an opaque box."""
    fig, ax = canvas(184)
    (first, _), (second, tint) = PALETTES[palette]
    label(ax, 5, 11, "(a)  Question", bold=True, size=8.6)
    label(ax, 130, 11, "(b)  Candidate ranking", bold=True, size=8.6)
    label(ax, 378, 11, "(c)  Evidence", bold=True, size=8.6)
    line(ax, 5, 23, 487, 23)
    museum(ax, 22, 49)
    for i, s in enumerate(["When does the", "East Gallery close", "on Friday?"]):
        label(ax, 54, 114+i*12, s, second if i==2 else INK, 8, i==2, "center")
    for x in (108, 350):
        ax.add_patch(FancyArrowPatch((x, 93), (x+16, 93), arrowstyle="-|>",
                                     mutation_scale=9, lw=1, color=MUTED))
    label(ax, 133, 38, "First pass", first, 8, True)
    label(ax, 285, 38, "Re-ranked", second, 8, True)
    titles = ["Hours", "Tickets", "Map", "Access", "Fri. note"]
    new = [4, 0, 1, 2, 3]
    line(ax, 129, 126, 344, 126, MUTED, .7, ls=(0, (3, 2)))
    for d in range(5):
        y1, y2 = 56+d*20, 56+new.index(d)*20
        hue = second if d==4 else MUTED
        for x, y, rank in ((134, y1, d+1), (283, y2, new.index(d)+1)):
            if d==4:
                ax.add_patch(Rectangle((x-4, y-8), 63, 16, fc=tint, alpha=.20, ec="none"))
            label(ax, x, y, str(rank), color=hue, size=7.5)
            label(ax, x+13, y, titles[d], color=hue, size=7.8, bold=d==4)
        if d==4:
            line(ax, 197, y1, 274, y2, "white", 4)
        line(ax, 197, y1, 274, y2, second if d==4 else "#AAB9CA", 1.9 if d==4 else .8)
        ax.scatter([197, 274], [y1, y2], s=18 if d==4 else 11, c=hue,
                   zorder=4, linewidths=0)
    label(ax, 235, 164, "Dashed line marks the top-4 cutoff", MUTED, 7.5, align="center")
    ax.add_patch(Polygon([(378,46), (471,46), (485,60), (485,139), (378,139)],
                         fc=tint, alpha=.15, ec="none"))
    ax.add_patch(Polygon([(471,46), (471,60), (485,60)], fc=tint, ec="none"))
    line(ax, 378, 46, 378, 139, second, 1.6)
    label(ax, 388, 60, "Friday notice", second, 8.4, True)
    label(ax, 388, 81, "The East Gallery")
    label(ax, 388, 94, "stays open until")
    label(ax, 388, 117, "20:00", second, 14, True)
    ax.add_patch(Circle((465,116), 10, ec=second, fc="white", lw=.9))
    line(ax, 465, 116, 465, 108.5, second, 1.1)
    line(ax, 465, 116, 460, 119, second, 1.4)
    label(ax, 430, 164, "Top result", MUTED, 7.5, align="center")
    return fig


def trace(palette="sky"):
    """Two answers to the same fictional query, aligned by reasoning stage."""
    fig, ax = canvas(159)
    label(ax, 6, 12, "When does the East Gallery close on Friday?", size=10.3,
          family="DejaVu Serif", bold=True)
    line(ax, 6, 26, 487, 26, INK, .8)
    x0, x1 = 94, 292
    (first, sky), (second, warm) = PALETTES[palette]
    label(ax, x0, 39, "First pass", first, 8.5, True)
    label(ax, x1, 39, "Re-ranked", second, 8.5, True)
    line(ax, 6, 51, 487, 51)
    for y, name in [(64, "Source"), (88, "Passage"), (134, "Answer")]:
        label(ax, 6, y, name, MUTED, 7.6)
    for x, head, cue, row1, row2, answer, mark, hue, fill in [
        (x0, "General hours", "Usually,", " the East Gallery", "closes at 17:00.",
         "17:00", "Misses exception", first, sky),
        (x1, "Friday notice", "On Fridays,", " the East Gallery", "stays open until 20:00.",
         "20:00", "Matches notice", second, warm)
    ]:
        label(ax, x, 64, head, size=8.2, bold=True)
        fragments = [TextArea(s, textprops=dict(family="DejaVu Serif", size=8.5,
                     color=c, weight=w)) for s, c, w in [(cue, hue, "bold"), (row1, INK, "normal")]]
        ax.add_artist(AnnotationBbox(HPacker(children=fragments, align="baseline", pad=0, sep=0),
                                    (x, 88), box_alignment=(0, .5), frameon=False))
        label(ax, x, 102, row2, size=8.5, family="DejaVu Serif")
        ax.add_patch(Rectangle((x-2, 125), 40, 18, fc=fill, alpha=.22, ec="none"))
        label(ax, x+18, 134, answer, hue, 9, True, "center", family="DejaVu Sans Mono")
        label(ax, x+49, 134, mark, hue, 8)
    line(ax, 6, 117, 487, 117, GRID)
    line(ax, 6, 153, 487, 153, INK, .8)
    return fig


EXAMPLES = {"paired": paired, "curves": curves, "effects": effects,
            "frontier": frontier, "mechanism": mechanism, "trace": trace}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Output directory for synthetic examples")
    parser.add_argument("--only", choices=EXAMPLES, help="Render only this layout")
    parser.add_argument("--formats", nargs="+", choices=["png", "pdf", "svg"], default=["png", "pdf", "svg"])
    parser.add_argument("--palette", choices=PALETTES, default="sky", help="Method colors")
    parser.add_argument("--texture", choices=("single", "opposed", "plain"), default="single")
    parser.add_argument("--no-gap", action="store_true", help="Omit the fill between lines")
    parser.add_argument("--highlight", choices=list("ABCDE"), help="Mark one frontier point for discussion")
    args = parser.parse_args()
    options = {"paired": dict(palette=args.palette, texture=args.texture),
               "curves": dict(palette=args.palette, gap=not args.no_gap),
               "frontier": dict(highlight=args.highlight),
               "trace": dict(palette=args.palette), "mechanism": dict(palette=args.palette)}
    with paper_style(palette=args.palette):
        for name, draw in EXAMPLES.items():
            if args.only and name != args.only:
                continue
            fig = draw(**options.get(name, {}))
            export(fig, args.out, name, args.formats)
            plt.close(fig)
            print(name, " ".join(args.formats))
