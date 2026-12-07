"""Shared colours and matplotlib defaults for the figures in both posts."""
import matplotlib.pyplot as plt

BLUE, ORANGE, GREEN = "#2F6EBA", "#D9822B", "#3A9B6F"
RED, GREY, PURPLE = "#C0392B", "#6B7280", "#7B5EA7"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "figure.facecolor": "white",
    "savefig.facecolor": "white",
    "axes.facecolor": "white",
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def hide_frame(ax):
    """Remove ticks and spines: used for the schematic diagrams."""
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
