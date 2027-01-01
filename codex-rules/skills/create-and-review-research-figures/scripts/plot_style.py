"""Optional Matplotlib helpers for print-sized figures. No global style changes."""
from contextlib import contextmanager
from pathlib import Path

import matplotlib as mpl
from matplotlib import pyplot as plt

# Example roles, not a required color scheme. Always accompany hue with a label or shape.
INK = "#192D42"
MUTED = "#50647A"
RULE = "#CBD6DF"
GRID = "#E1E8ED"
TEAL = "#087A74"
OCHRE = "#AB4A31"

# Each palette provides two (line, fill) pairs. Use the darker shades for small marks.
PALETTES = {
    "sky": (("#276EA7", "#8BC2ED"), ("#BD541A", "#F69C57")),
    "mint": (("#575CBC", "#ADB9F4"), ("#00796B", "#67D1B6")),
    "rose": (("#7850AE", "#C3AAE9"), ("#B94462", "#F4909C")),
    "ink": (("#365184", "#B5C8E7"), ("#116A71", "#8BCFCE")),
}


def bar_styles(palette="sky", texture="single"):
    """Use the same patches for bars and legend. Hatching survives grayscale printing."""
    patterns = {"single": ("///", None), "opposed": ("///", "\\\\\\"), "plain": (None, None)}
    return [dict(facecolor=fill, edgecolor="white", linewidth=.35, hatch=hatch)
            for (_, fill), hatch in zip(PALETTES[palette], patterns[texture])]


def line_styles(palette="sky"):
    """Draw lines before markers where curves meet. A small triangle fits inside a ring."""
    (a, _), (b, _) = PALETTES[palette]
    return (dict(color=a, ls=(0, (3, 2)), lw=1.2, marker="o", ms=5.6, mfc="white", mew=.95),
            dict(color=b, ls="-", lw=1.55, marker="^", ms=4.4, mfc=b, mew=.25, mec="white"))


@contextmanager
def paper_style(size=8, family="DejaVu Sans", palette="sky", **overrides):
    """Temporarily set a print style. Pass overrides as **{"axes.linewidth": 0.7}."""
    style = {
        "font.family": family, "font.size": size, "font.weight": "normal",
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.edgecolor": MUTED, "axes.linewidth": .55, "axes.axisbelow": True,
        "axes.labelsize": size, "axes.labelcolor": INK, "axes.labelpad": 3,
        "axes.titlesize": size + .3, "axes.titleweight": "bold", "axes.titlepad": 6,
        "xtick.labelsize": size - .6, "ytick.labelsize": size - .6,
        "xtick.color": MUTED, "ytick.color": MUTED, "text.color": INK,
        "xtick.major.size": 2.5, "ytick.major.size": 2.5,
        "xtick.major.width": .55, "ytick.major.width": .55,
        "grid.color": GRID, "grid.linewidth": .5, "legend.frameon": False,
        "legend.fontsize": size - .3, "legend.handlelength": 1.6,
        "legend.handletextpad": .55, "legend.borderaxespad": 0,
        "lines.linewidth": 1.4, "lines.markersize": 4, "lines.solid_capstyle": "round",
        "pdf.fonttype": 42, "svg.fonttype": "none", "savefig.bbox": None,
        "figure.facecolor": "white", "axes.facecolor": "white",
        "hatch.linewidth": .65,
        "axes.prop_cycle": mpl.cycler(color=[c[0] for c in PALETTES[palette]] + ["#6754A4", "#117C57"]),
    }
    with mpl.rc_context({**style, **overrides}):
        yield


def panels(width_mm, height_mm, **options):
    """Specify the actual printed dimensions and pass subplot options to pyplot."""
    return plt.subplots(figsize=(width_mm / 25.4, height_mm / 25.4), **options)


def shared_legend(fig, ax, y=.99, **options):
    """Show one legend for panels with the same series as ax. Reserve space above."""
    handles, labels = ax.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(.5, y),
               ncol=len(labels), **options)


def export(fig, directory, name, formats=("pdf", "svg", "png"), dpi=300):
    """Preserve the physical page size even if the caller normally crops to content."""
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    for fmt in formats:
        path = folder / f"{name}.{fmt}"
        metadata = {"pdf": {"CreationDate": None}, "svg": {"Date": None}}.get(fmt)
        with mpl.rc_context({"savefig.bbox": None}):
            fig.savefig(path, format=fmt, dpi=dpi, metadata=metadata)
