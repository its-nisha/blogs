"""Create the 1200x630 thumbnail for the Cohen's kappa post.

Run from the project root:   uv run python scripts/make_kappa_thumbnail.py
Text and diagram are centred and kept inside the middle ~55% of the width, because
the home-page listing crops the sides of thumbnails.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "shared"))
from figstyle import BLUE, ORANGE, GREY   # noqa: E402

NAVY = "#1F3A5F"
OUT = ROOT / "posts/cohens-kappa-llm-judge/thumbnail.png"

fig = plt.figure(figsize=(12, 6.3), dpi=100)
fig.patch.set_facecolor("white")
fig.text(0.5, 0.90, "LLM EVALUATION", fontsize=16, fontweight="bold", color=BLUE, ha="center", va="center")
fig.text(0.5, 0.775, "Cohen's Kappa", fontsize=50, fontweight="bold", color=NAVY, ha="center", va="center")
# fig.text(0.5, 0.655, "from Scratch", fontsize=50, fontweight="bold", color=NAVY, ha="center", va="center")
fig.text(0.5, 0.52, "Does your LLM judge agree with humans?", fontsize=19, color=GREY, ha="center", va="center")

ax = fig.add_axes([0.28, 0.12, 0.44, 0.28])       # a mini version of the "kappa as a fraction" bar
ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
p_e, p_o = 0.614, 0.800
ax.add_patch(Rectangle((0, 0.3), p_e, 0.4, fc="#D1D5DB", ec="white", lw=3))
ax.add_patch(Rectangle((p_e, 0.3), p_o - p_e, 0.4, fc=BLUE, ec="white", lw=3))
ax.add_patch(Rectangle((p_o, 0.3), 1 - p_o, 0.4, fc="white", ec=GREY, lw=2, ls="--"))
ax.text(p_e / 2, 0.5, "chance", ha="center", va="center", fontsize=14, color="#374151")
ax.text((p_e + p_o) / 2, 0.5, "kappa", ha="center", va="center", fontsize=12, color="white", fontweight="bold")
fig.savefig(OUT, dpi=100, facecolor="white")
print("wrote", OUT)
