"""Regenerate the 1200x630 thumbnails used for the listing page and social-media previews.

Run from the project root:   python scripts/make_thumbnails.py

Design note: the listing page shows each thumbnail in a roughly 4:3 box and crops the
sides, while social networks show the full 1.9:1 image. So everything important is
centred and kept inside the middle ~55% of the width, and there is very little text.
"""
import sys
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
from figstyle import BLUE, ORANGE, GREEN, RED, GREY, PURPLE   # noqa: E402

SERIES = "ATTENTION, GEOMETRICALLY"
NAVY = "#1F3A5F"


def arrow(ax, p, d, color, lw=5):
    ax.add_patch(FancyArrowPatch(tuple(p), tuple(np.add(p, d)), arrowstyle="-|>",
                                 mutation_scale=34, lw=lw, color=color, shrinkA=0, shrinkB=0))


def card(part, subtitle, draw, out):
    fig = plt.figure(figsize=(12, 6.3), dpi=100)
    fig.patch.set_facecolor("white")
    fig.text(0.5, 0.90, SERIES, fontsize=16, fontweight="bold", color=BLUE, ha="center", va="center")
    fig.text(0.5, 0.78, part, fontsize=56, fontweight="bold", color=NAVY, ha="center", va="center")
    fig.text(0.5, 0.665, subtitle, fontsize=24, color=GREY, ha="center", va="center")
    ax = fig.add_axes([0.28, 0.03, 0.44, 0.57])     # diagram sits in the centre
    ax.axis("off")
    draw(ax)
    fig.savefig(out, dpi=100, facecolor="white")
    plt.close(fig)
    print("wrote", out)


def part1(ax):
    ax.set_xlim(-1.2, 1.8); ax.set_ylim(-0.15, 1.35); ax.set_aspect("equal")
    arrow(ax, (0, 0), (1.0, 1.0), BLUE, 7)      # query
    arrow(ax, (0, 0), (1.5, 0.6), GREEN)        # keys
    arrow(ax, (0, 0), (0.1, 0.6), PURPLE)
    arrow(ax, (0, 0), (-1.0, 0.3), RED)


def part2(ax):
    ax.set_xlim(-0.1, 5.2); ax.set_ylim(-0.2, 2.7); ax.set_aspect("equal")
    pos = np.array([0.0, 0.0])                  # a vector nudged by successive updates
    for d, c, lw in [((1.6, 0.9), BLUE, 7), ((1.4, 1.0), ORANGE, 5),
                     ((1.2, -0.5), GREEN, 5), ((0.9, 1.1), ORANGE, 5)]:
        arrow(ax, pos, d, c, lw)
        pos = pos + np.array(d)


if __name__ == "__main__":
    card("Part 1", "Queries, Keys, and Values", part1,
         ROOT / "posts/attention-geometry-1/thumbnail.png")
    card("Part 2", "Heads and the Residual Stream", part2,
         ROOT / "posts/attention-geometry-2/thumbnail.png")
