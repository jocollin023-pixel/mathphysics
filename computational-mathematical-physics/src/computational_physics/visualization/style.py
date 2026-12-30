"""Matplotlib defaults for the course."""

import matplotlib as mpl

# Colour-vision-safe when used in this order. Curves should also differ in line
# style, marker or direct label, so that colour is never the only cue.
COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600",
          "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
SEQUENTIAL = "viridis"   # magnitudes
DIVERGING = "RdBu_r"     # signed quantities; centre the limits on zero


def set_course_style():
    """Apply the course style to all subsequent figures."""
    mpl.rcParams.update({
        "figure.figsize": (7.5, 4.2),
        "figure.dpi": 100,
        "figure.constrained_layout.use": True,
        "axes.prop_cycle": mpl.cycler(color=COLORS),
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#888888",
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.titlesize": 12,
        "axes.labelsize": 11,
        "grid.color": "#e3e3e3",
        "grid.linewidth": 0.7,
        "lines.linewidth": 2,
        "legend.frameon": False,
        "legend.fontsize": 9.5,
    })
