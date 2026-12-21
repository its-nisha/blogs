"""Create the 1200x630 thumbnail for the mechanistic interpretability overview post.

Run from the project root:   uv run python scripts/make_mechinterp_thumbnail.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
try:
    from figstyle import BLUE, ORANGE, GREEN, GREY   # noqa: E402
except ImportError:                                   # fallback so the script runs standalone
    BLUE, ORANGE, GREEN, GREY = "#2563EB", "#F59E0B", "#10B981", "#6B7280"

NAVY = "#1F3A5F"
# Change the folder name to match your post's folder.
OUT = ROOT / "posts/mech-interp-map/thumbnail.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor="white")
fig.text(0.5, 0.90, "MODEL MECHANICS", fontsize=17, fontweight="bold", color=BLUE, ha="center", va="center")
fig.text(0.5, 0.79, "Mechanistic", fontsize=42, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.67, "Interpretability", fontsize=42, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.555, "Activation space, subspaces and superposition", fontsize=19, color=GREY, ha="center", va="center")

# Diagram: a plane (a subspace), a vector lying in it, and one rising out of it
ax = fig.add_axes([0.30, 0.04, 0.40, 0.42])
ax.set_xlim(-3, 3); ax.set_ylim(-1.0, 3.0); ax.set_aspect("equal"); ax.axis("off")

def arrow(start, end, color, lw=4.5):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=26, lw=lw,
                                 color=color, shrinkA=0, shrinkB=0, zorder=4))

ax.add_patch(Polygon([(-2.6, -0.2), (0.6, -0.9), (2.8, 0.3), (-0.4, 1.0)], closed=True,
                     fc=BLUE, ec=BLUE, alpha=0.14, lw=2, zorder=1))
ax.plot([0, 0], [0.05, 2.6], color=GREEN, lw=4, solid_capstyle="round", zorder=3)
origin = (0.1, 0.05)
arrow(origin, (1.9, 0.35), BLUE)
arrow(origin, (1.9, 2.3), ORANGE)
ax.plot([1.9, 1.9], [0.35, 2.3], color=GREY, ls="--", lw=2, zorder=2)

fig.savefig(OUT, dpi=100, facecolor="white")
print("wrote", OUT)
