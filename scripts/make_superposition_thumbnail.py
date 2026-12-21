"""Create the 1200x630 thumbnail for the polysemanticity / superposition post.

Run from the project root:   uv run python scripts/make_superposition_thumbnail.py
Text and diagram are centred and kept inside the middle ~55% of the width, because
the home-page listing crops the sides of thumbnails.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
try:
    from figstyle import BLUE, ORANGE, GREEN, GREY   # noqa: E402
except ImportError:                                   # fallback so the script runs standalone
    BLUE, ORANGE, GREEN, GREY = "#2563EB", "#F59E0B", "#10B981", "#6B7280"

NAVY = "#1F3A5F"
# Change the folder name to match your post's folder.
OUT = ROOT / "posts/polysemantic-neurons-superposition/thumbnail.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

fig = plt.figure(figsize=(12, 6.3), dpi=100)
fig.patch.set_facecolor("white")
fig.text(0.5, 0.91, "MECHANISTIC INTERPRETABILITY", fontsize=16, fontweight="bold", color=BLUE, ha="center", va="center")
fig.text(0.5, 0.80, "Why Does One Neuron", fontsize=34, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.695, "Respond to So Many Things?", fontsize=34, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.585, "Polysemanticity and superposition", fontsize=18, color=GREY, ha="center", va="center")

# Mini diagram: the three rotated feature directions from the post
ax = fig.add_axes([0.30, 0.03, 0.40, 0.50])
ax.set_xlim(-2.8, 2.8); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal"); ax.axis("off")
ax.plot([-1.2, 1.2], [0, 0], color="#D1D5DB", lw=1.5, zorder=0)
ax.plot([0, 0], [-1.2, 1.2], color="#D1D5DB", lw=1.5, zorder=0)
ax.text(1.3, 0, "neuron 1", ha="left", va="center", fontsize=12, color=GREY)
ax.text(0, 1.22, "neuron 2", ha="center", va="center", fontsize=12, color=GREY)

for label, deg, c, (x, y), ha in [
    ("formal tone", 45, BLUE, (0.82, 0.80), "left"),
    ("code", 165, ORANGE, (-1.08, 0.27), "right"),
    ("finance", 285, GREEN, (0.40, -1.05), "left"),
]:
    t = np.deg2rad(deg)
    ax.add_patch(FancyArrowPatch((0, 0), (np.cos(t), np.sin(t)), arrowstyle="-|>",
                                 mutation_scale=22, lw=5, color=c, shrinkA=0, shrinkB=0))
    ax.text(x, y, label, ha=ha, va="center", fontsize=17, fontweight="bold", color=c)

fig.savefig(OUT, dpi=100, facecolor="white")
print("wrote", OUT)
