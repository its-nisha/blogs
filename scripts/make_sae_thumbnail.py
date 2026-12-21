"""Create the 1200x630 thumbnail for the sparse autoencoder post.

Run from the project root:   uv run python scripts/make_sae_thumbnail.py
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
try:
    from figstyle import BLUE, ORANGE, GREY   # noqa: E402
except ImportError:                            # fallback so the script runs standalone
    BLUE, ORANGE, GREY = "#2563EB", "#F59E0B", "#6B7280"

NAVY = "#1F3A5F"
# Change the folder name to match your post's folder.
OUT = ROOT / "posts/sparse-autoencoder/thumbnail.png"
OUT.parent.mkdir(parents=True, exist_ok=True)

fig = plt.figure(figsize=(12, 6.3), dpi=100, facecolor="white")
fig.text(0.5, 0.88, "MECHANISTIC INTERPRETABILITY", fontsize=17, fontweight="bold", color=BLUE, ha="center", va="center")
fig.text(0.5, 0.75, "Sparse Autoencoders", fontsize=42, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.625, "Pulling superposed features apart", fontsize=21, color=GREY, ha="center", va="center")

# Diagram: 2 numbers in, a wider layer with one unit active, 2 numbers out
ax = fig.add_axes([0.25, 0.08, 0.50, 0.45])
ax.set_xlim(-5, 5); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off")
ends = [(-3.5, y) for y in (0.55, -0.55)]
outs = [(3.5, y) for y in (0.55, -0.55)]
code = [(0, y) for y in (1.4, 0.7, 0.0, -0.7, -1.4)]
active = 1

for side in (ends, outs):
    for p in side:
        for i, q in enumerate(code):
            ax.plot([p[0], q[0]], [p[1], q[1]], color=ORANGE if i == active else "#E5E7EB",
                    lw=3 if i == active else 1.5, zorder=2 if i == active else 1)
for p in ends + outs:
    ax.add_patch(Circle(p, 0.32, color=BLUE, zorder=3))
for i, q in enumerate(code):
    ax.add_patch(Circle(q, 0.27, fc=ORANGE if i == active else "white",
                        ec=ORANGE if i == active else "#9CA3AF", lw=2.5, zorder=3))

fig.savefig(OUT, dpi=100, facecolor="white")
print("wrote", OUT)
