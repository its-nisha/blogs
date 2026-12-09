"""Regenerate the 1200x630 thumbnails used for the listing page and social-media previews.

Run from the project root:   python scripts/make_thumbnails.py

Design note: the listing page shows each thumbnail in a roughly 4:3 box and crops the
sides, while social networks show the full 1.9:1 image. A single large heading and
diagram are centred inside the middle ~55% of the width.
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
from figstyle import BLUE, ORANGE, GREEN, PURPLE   # noqa: E402

BG = "#F8FAFC"
NAVY = "#1F3A5F"


def arrow(ax, p, d, color, lw=6.5):
    ax.add_patch(FancyArrowPatch(tuple(p), tuple(np.add(p, d)), arrowstyle="-|>",
                                 mutation_scale=40, lw=lw, color=color, shrinkA=0, shrinkB=0))


def card(heading, draw, out):
    fig = plt.figure(figsize=(12, 6.3), dpi=100)
    fig.patch.set_facecolor(BG)
    fig.text(0.5, 0.83, heading, fontsize=40, fontweight="bold", color=NAVY,
             ha="center", va="center")
    ax = fig.add_axes([0.26, 0.08, 0.48, 0.62])     # centred below the heading
    ax.axis("off")
    draw(ax)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=100, facecolor=BG)
    plt.close(fig)
    print("wrote", out)


def part1(ax):
    ax.set_xlim(-1.2, 1.8)
    ax.set_ylim(-0.15, 1.35)
    ax.set_aspect("equal")
    arrow(ax, (0, 0), (1.0, 1.0), BLUE, 8.5)    # query
    arrow(ax, (0, 0), (1.5, 0.6), GREEN, 6.5)   # keys
    arrow(ax, (0, 0), (0.1, 0.6), PURPLE, 6.5)
    arrow(ax, (0, 0), (-1.0, 0.3), ORANGE, 6.5)


def part2(ax):
    ax.set_xlim(-0.1, 5.2)
    ax.set_ylim(-0.2, 2.95)
    ax.set_aspect("equal")
    pos = np.array([0.0, 0.0])                  # a vector nudged by successive updates
    steps = [
        ((1.6, 0.9),  BLUE,   8.5),
        ((1.4, 1.0),  ORANGE, 6.5),
        ((1.2, -0.5), GREEN,  6.5),
        ((0.9, 1.1),  ORANGE, 6.5),
    ]
    for d, c, lw in steps:
        arrow(ax, pos, d, c, lw)
        pos = pos + np.array(d)


if __name__ == "__main__":
    card("Part 1", part1, ROOT / "posts/attention-geometry-1/thumbnail.png")
    card("Part 2", part2, ROOT / "posts/attention-geometry-2/thumbnail.png")