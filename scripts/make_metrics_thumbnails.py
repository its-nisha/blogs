"""Create the 1200x630 thumbnails for the 'Evaluating GenAI Detectors and Judges' series.

Run from the project root:   uv run python scripts/make_metrics_thumbnails.py
Text and diagrams are centred and kept inside the middle ~55% of the width, because
the home-page listing crops the sides of thumbnails. Add a function and a card(...) call
below when Part 2 and Part 3 are written.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
from figstyle import BLUE, ORANGE, GREY, RED   # noqa: E402

NAVY = "#1F3A5F"
SERIES = "GENAI DETECTORS AND JUDGES"


def card(part, subtitle, draw, out):
    fig = plt.figure(figsize=(12, 6.3), dpi=100)
    fig.patch.set_facecolor("white")
    fig.text(0.5, 0.90, SERIES, fontsize=16, fontweight="bold", color=BLUE, ha="center", va="center")
    fig.text(0.5, 0.78, part, fontsize=56, fontweight="bold", color=NAVY, ha="center", va="center")
    fig.text(0.5, 0.665, subtitle, fontsize=22, color=GREY, ha="center", va="center")
    ax = fig.add_axes([0.40, 0.05, 0.20, 0.52])      # diagram in the centre
    ax.axis("off")
    draw(ax)
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)
    print("wrote", out)


def part1(ax):                                       # the 2x2 confusion matrix
    ax.set_xlim(-0.6, 1.6); ax.set_ylim(1.6, -0.6); ax.set_aspect("equal")
    for (i, j), (label, colour) in {(0, 0): ("TP", BLUE), (0, 1): ("FN", RED),
                                    (1, 0): ("FP", ORANGE), (1, 1): ("TN", "#7FA7D9")}.items():
        ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fc=colour, ec="white", lw=4))
        ax.text(j, i, label, ha="center", va="center", fontsize=26, fontweight="bold", color="white")


def part2(ax):                                       # a ROC-style curve and its diagonal
    xs = np.linspace(0, 1, 200)
    ax.set_xlim(-0.05, 1.05); ax.set_ylim(-0.05, 1.05); ax.set_aspect("equal")
    ax.plot([0, 1], [0, 1], ls="--", color=GREY, lw=3)
    ax.plot(xs, 1 - (1 - xs) ** 6, color=BLUE, lw=7)
    ax.plot(0.12, 1 - 0.88 ** 6, "o", color=ORANGE, ms=18)


def part3(ax):                                       # dots with uncertainty intervals
    ax.set_xlim(0, 1); ax.set_ylim(-0.6, 3.6)
    for i, (centre, half, colour) in enumerate([(0.62, 0.12, GREY), (0.75, 0.07, BLUE),
                                                (0.40, 0.22, ORANGE)]):
        y = 2.6 - i * 1.3
        ax.plot([centre - half, centre + half], [y, y], color=colour, lw=12,
                solid_capstyle="round", alpha=0.35)
        ax.plot(centre, y, "o", color=colour, ms=20)


if __name__ == "__main__":
    card("Part 1", "Counting Errors with the Confusion Matrix", part1,
         ROOT / "posts/detector-metrics-1/thumbnail.png")
    card("Part 2", "Thresholds, ROC, and Precision-Recall Curves", part2,
         ROOT / "posts/detector-metrics-2/thumbnail.png")
    card("Part 3", "Summaries, Groups, Uncertainty, and Reporting", part3,
         ROOT / "posts/detector-metrics-3/thumbnail.png")
