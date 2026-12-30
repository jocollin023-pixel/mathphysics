"""Figures used in many notebooks."""

import matplotlib.pyplot as plt
import numpy as np

_MARKERS = "osD^vPX*"


def convergence_plot(h, errors, orders=(), xlabel="step size h", ylabel="error",
                     title="Convergence", ax=None):
    """Log-log error curves with dashed reference slopes.

    errors : dict mapping a label to an array of errors, one per h
    orders : slopes p to draw, each anchored to the curve in the same position
    """
    h = np.asarray(h, dtype=float)
    if ax is None:
        _, ax = plt.subplots()
    for marker, (label, err) in zip(_MARKERS, errors.items()):
        ax.loglog(h, err, marker=marker, label=label)
    drawn = []
    for p, err in zip(orders, errors.values()):
        i = np.argmin(h)
        guide = 0.5 * np.asarray(err)[i] * (h / h[i]) ** p
        if any(p == q and 1 / 3 < guide[i] / g < 3 for q, g in drawn):
            continue                                   # would overlap an earlier guide
        drawn.append((p, guide[i]))
        ax.loglog(h, guide, "--", color="#888888", linewidth=1)
        j = np.argmax(h)
        ax.annotate(f"slope {p:g}", (h[j], guide[j]), xytext=(4, 0),
                    textcoords="offset points", fontsize=9, color="#555555",
                    va="center", annotation_clip=False)
    ax.set_xticks(h, [f"{value:.2g}" for value in h])
    ax.xaxis.minorticks_off()
    ax.set(xlabel=xlabel, ylabel=ylabel, title=title)
    ax.legend()
    return ax
