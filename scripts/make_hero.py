"""Generate assets/hero.png (README banner). Illustrative trace, no measured values.

Run from the repository root:  python3 scripts/make_hero.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)
BLUE, ORANGE = "#257de0", "#f47230"
INK, MUTED = "#191919", "#666666"
plt.rcParams["font.family"] = "DejaVu Sans"

fig, ax = plt.subplots(figsize=(13.2, 5.6), dpi=160)
ax.set_xlim(0, 13.2)
ax.set_ylim(0, 5.6)
ax.axis("off")

ax.text(0.2, 5.2, "Schema-Action-Querying", fontsize=26, fontweight="bold", color=INK, va="center")
ax.text(0.2, 4.65, "Ask questions about CSV / Excel files in plain English. "
        "A 3B model plans the query, pandas executes it.", fontsize=13, color=MUTED, va="center")

# query chip
ax.add_patch(FancyBboxPatch((0.2, 3.5), 12.8, 0.7, boxstyle="round,pad=0,rounding_size=0.12",
                            facecolor="#f4f4f4", edgecolor="#dddddd", linewidth=1.2))
ax.text(0.45, 3.85, 'Question:  "How many customers are homeowners?"', fontsize=13, color=INK, va="center",
        family="DejaVu Sans Mono")

stages = [
    ("1  Select table", "3B model", "customers.csv", BLUE),
    ("2  Classify task", "rule + 3B model", "COUNT", BLUE),
    ("3  Column + value", "3B model + code", "HomeOwner = 'Y'", BLUE),
    ("4  Execute", "pandas (no LLM)", "count matching rows", ORANGE),
    ("5  Phrase answer", "3B model", "one-sentence reply", BLUE),
]
W, STEP = 2.35, 2.6
for i, (title, who, out, col) in enumerate(stages):
    x = 0.2 + i * STEP
    ax.add_patch(FancyBboxPatch((x, 0.6), W, 2.5, boxstyle="round,pad=0,rounding_size=0.12",
                                facecolor="white", edgecolor=col, linewidth=2.4, zorder=2))
    ax.text(x + 0.18, 2.7, title, fontsize=11.5, fontweight="bold", color=INK, va="center", zorder=3)
    ax.text(x + 0.18, 2.25, who, fontsize=9.5, color=MUTED, va="center", zorder=3)
    ax.plot([x + 0.18, x + W - 0.18], [1.95, 1.95], color="#e6e6e6", lw=1.2, zorder=3)
    ax.text(x + W / 2, 1.2, out, fontsize=10.5, color=INK, va="center", ha="center",
            family="DejaVu Sans Mono", zorder=3, wrap=True)
    if i:
        ax.add_patch(FancyArrowPatch((x - STEP + W + 0.03, 1.85), (x - 0.03, 1.85), arrowstyle="-|>",
                                     mutation_scale=14, color=MUTED, linewidth=1.4, zorder=1))

ax.text(0.2, 0.2, "Illustrative trace on the Adventure Works sample data. "
        "Blue = small language model call, orange = deterministic code.", fontsize=9.5, color=MUTED, va="center")
fig.savefig(OUT / "hero.png", facecolor="white", bbox_inches="tight", pad_inches=0.2)
print("ok")
