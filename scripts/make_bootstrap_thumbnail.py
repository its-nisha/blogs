"""Create the 1200x630 thumbnail for the bootstrap / RAG evaluation post.

Run from the project root:   uv run python scripts/make_bootstrap_thumbnail.py
Text and diagram are centred and kept inside the middle ~55% of the width, because
the home-page listing crops the sides of thumbnails.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
try:
    from figstyle import BLUE, ORANGE, GREY   # noqa: E402
except ImportError:                            # fallback so the script runs standalone
    BLUE, ORANGE, GREY = "#2563EB", "#F59E0B", "#6B7280"

NAVY = "#1F3A5F"
OUT = ROOT / "posts/bootstrap-ci-llm-evals/thumbnail.png"

fig = plt.figure(figsize=(12, 6.3), dpi=100)
fig.patch.set_facecolor("white")
fig.text(0.5, 0.91, "LLM EVALUATION", fontsize=16, fontweight="bold", color=BLUE, ha="center", va="center")
fig.text(0.5, 0.79, "Is the New RAG System", fontsize=38, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.67, "Really Better?", fontsize=38, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.545, "Using the bootstrap to measure eval noise", fontsize=18, color=GREY, ha="center", va="center")

# Mini diagram: the two overlapping 95% intervals from the post
ax = fig.add_axes([0.28, 0.07, 0.44, 0.33])
ax.set_xlim(76, 92); ax.set_ylim(0, 1); ax.axis("off")

rows = [  # (label, mean, lo, hi, colour, y)
    ("new", 86, 82.8, 89.0, BLUE, 0.70),
    ("old", 82, 78.6, 85.2, ORANGE, 0.30),
]
ax.axvspan(82.8, 85.2, ymin=0.10, ymax=0.90, color="#E5E7EB", zorder=0)   # where they overlap
ax.text(84, 0.97, "overlap", ha="center", va="center", fontsize=13, color=GREY)

for label, m, lo, hi, c, y in rows:
    ax.plot([lo, hi], [y, y], color=c, lw=6, solid_capstyle="round", zorder=2)
    ax.plot([m], [y], "o", color="white", ms=13, mec=c, mew=3.5, zorder=3)
    ax.text(lo - 1.0, y, label, ha="right", va="center", fontsize=20, fontweight="bold", color=c)

fig.savefig(OUT, dpi=100, facecolor="white")
print("wrote", OUT)
