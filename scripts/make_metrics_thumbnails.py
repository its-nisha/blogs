"""Create the 1200x630 thumbnails for the 'Evaluating GenAI Detectors and Judges' series.

Run from the project root:   uv run python scripts/make_metrics_thumbnails.py
Diagrams are centred and kept inside the middle ~55% of the width, because
the home-page listing crops the sides of thumbnails. Add a function and a card(...) call
below when Part 2 and Part 3 are written.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
from figstyle import BLUE, ORANGE, RED   # noqa: E402

BG = "#F8FAFC"
NAVY = "#1F3A5F"


def card(draw, out):
    fig = plt.figure(figsize=(12, 6.3), dpi=100)
    fig.patch.set_facecolor(BG)
    # Subtle top accent bar matching your navbar/palette
    bar = fig.add_axes([0, 0.96, 1, 0.04])
    bar.set_facecolor(NAVY)
    bar.axis("off")

    ax = fig.add_axes([0.24, 0.10, 0.52, 0.80])
    ax.axis("off")
    draw(ax)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=100, facecolor=BG)
    plt.close(fig)
    print("wrote", out)


def part1(ax):                                       # 2x2 confusion matrix
    ax.set_xlim(-0.55, 1.55)
    ax.set_ylim(1.55, -0.55)
    ax.set_aspect("equal")
    cells = {
        (0, 0): ("TP", BLUE),
        (0, 1): ("FN", RED),
        (1, 0): ("FP", ORANGE),
        (1, 1): ("TN", "#7FA7D9"),
    }
    for (i, j), (label, colour) in cells.items():
        ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, fc=colour, ec="white", lw=5))
        ax.text(j, i, label, ha="center", va="center", fontsize=34,
                fontweight="bold", color="white")


if __name__ == "__main__":
    card(part1, ROOT / "posts/detector-metrics-1/thumbnail.png")