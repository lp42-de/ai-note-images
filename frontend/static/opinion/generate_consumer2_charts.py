#!/usr/bin/env python3
"""Generate charts for Consumer Leverage Part 2 — AI & Asset Allocation."""

import matplotlib

matplotlib.use("Agg")
import os

import matplotlib.pyplot as plt
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "img")
BG = "#1a1a2e"
CARD = "#16213e"
TEXT = "#e0e0e0"
GRID = "#2a2a4a"
GREEN = "#22c55e"
BLUE = "#3b82f6"
RED = "#ef4444"
PURPLE = "#8b5cf6"
AMBER = "#f59e0b"
GRAY = "#9ca3af"
CYAN = "#06b6d4"
PINK = "#ec4899"
plt.rcParams.update(
    {
        "figure.facecolor": BG,
        "axes.facecolor": CARD,
        "axes.edgecolor": GRID,
        "axes.labelcolor": TEXT,
        "text.color": TEXT,
        "xtick.color": TEXT,
        "ytick.color": TEXT,
        "grid.color": GRID,
        "grid.alpha": 0.4,
        "font.size": 11,
        "font.family": "sans-serif",
        "axes.grid": True,
        "grid.linestyle": "--",
    }
)


def save(fig, name):
    p = os.path.join(OUT, f"{name}.png")
    w = os.path.join(OUT, f"{name}.webp")
    fig.savefig(p, dpi=150, bbox_inches="tight", pad_inches=0.3)
    plt.close(fig)
    Image.open(p).convert("RGB").save(w, "WEBP", quality=88)
    os.remove(p)
    print(f"  {w}")


PREFIX = "the-consumer-leverage"

# ── 7: AI Private Investment Gap ──
print("7: AI investment gap")
fig, ax = plt.subplots(figsize=(10, 5.5))
countries = ["United\nStates", "China", "UK", "Japan", "Germany", "EU\n(total)"]
invest = [109, 18, 5, 2, 0.4, 3]
colors = [BLUE, RED, GREEN, AMBER, AMBER, PURPLE]
bars = ax.bar(
    countries,
    invest,
    color=colors,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, invest, strict=False):
    label = f"${v:.0f}B" if v >= 1 else f"${v * 1000:.0f}M"
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 2,
        label,
        ha="center",
        fontweight="bold",
        fontsize=12,
        color=TEXT,
    )
ax.set_ylim(0, 130)
ax.set_ylabel("Private AI Investment (USD Billions, 2024)")
ax.set_title(
    "The AI Investment Chasm — US Dominance Is Structural",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{PREFIX}-07-ai-invest")

# ── 8: E-Commerce Market Size Comparison ──
print("8: E-commerce comparison")
fig, ax = plt.subplots(figsize=(10, 5))
countries2 = ["United States", "Japan", "Germany"]
ecom = [1190, 259, 107]
colors2 = [BLUE, AMBER, AMBER]
bars = ax.barh(
    countries2,
    ecom,
    color=colors2,
    height=0.45,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, ecom, strict=False):
    ax.text(
        bar.get_width() + 20,
        bar.get_y() + bar.get_height() / 2,
        f"${v:,}B",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
ax.set_xlim(0, 1400)
ax.set_xlabel("E-Commerce Revenue (USD Billions, 2024)")
ax.set_title(
    "E-Commerce Market — The Platform Gap That Never Closed",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.invert_yaxis()
save(fig, f"{PREFIX}-08-ecommerce")

# ── 9: The Dot-Com → AI Pattern ──
print("9: Pattern repeating")
fig, ax = plt.subplots(figsize=(12, 6))
phases = [
    "Early\nSignal",
    "Domestic\nSuccess",
    "Platform\nMiss",
    "Regulatory\nDamage",
    "Industrial\nPivot",
    "Dependency\nOutcome",
]
x = range(len(phases))
dotcom = [8, 7, 2, 2, 6, 2]
ai_era = [7, 6, 1, 1, 5, 1]
w = 0.3
bars1 = ax.bar(
    [i - w / 2 for i in x],
    dotcom,
    w,
    label="Dot-Com Era (DE/JP)",
    color=AMBER,
    zorder=3,
)
bars2 = ax.bar([i + w / 2 for i in x], ai_era, w, label="AI Era (DE/JP)", color=RED, zorder=3)
for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.15,
            str(int(bar.get_height())),
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
ax.set_xticks(x)
ax.set_xticklabels(phases)
ax.set_ylim(0, 10)
ax.set_ylabel("Score (1-10, 10=strongest)")
ax.set_title(
    "Germany & Japan: The Pattern Is Repeating — Dot-Com vs AI",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, f"{PREFIX}-09-pattern")

# ── 10: Long-Term Equity Returns Consumer vs Producer ──
print("10: Equity returns")
fig, ax = plt.subplots(figsize=(11, 5.5))
indices = [
    "S&P 500\n(US)",
    "SENSEX\n(India)",
    "FTSE 100\n(UK)",
    "DAX\n(Germany)",
    "KOSPI\n(S. Korea)",
    "Nikkei\n(Japan)",
]
returns_20yr = [
    580,
    920,
    120,
    310,
    180,
    290,
]  # approximate total return % over 20 years
colors10 = [BLUE, GREEN, BLUE, AMBER, AMBER, RED]
bars = ax.bar(
    indices,
    returns_20yr,
    color=colors10,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, r in zip(bars, returns_20yr, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 15,
        f"+{r}%",
        ha="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.set_ylabel("Total Return (%, ~20 Years)")
ax.set_title(
    "Long-Term Equity Returns — Consumer Economies Win",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
# Label consumer vs producer
ax.text(
    0.15,
    0.92,
    "Consumer",
    transform=ax.transAxes,
    fontsize=11,
    color=BLUE,
    fontweight="bold",
    alpha=0.7,
)
ax.text(
    0.65,
    0.92,
    "Producer",
    transform=ax.transAxes,
    fontsize=11,
    color=AMBER,
    fontweight="bold",
    alpha=0.7,
)
save(fig, f"{PREFIX}-10-returns")

# ── 11: Regime Allocation Pie ──
print("11: Regime allocation")
fig, ax = plt.subplots(figsize=(10, 6))
sectors = [
    "US Consumer\nPlatforms",
    "India Consumer\nGrowth",
    "AI Infrastructure\n(Global)",
    "Strategic\nReshoring",
    "Producer Economy\nHedge",
    "Bonds &\nCash",
]
allocs = [30, 15, 20, 15, 10, 10]
colors11 = [BLUE, GREEN, PURPLE, CYAN, AMBER, GRAY]
wedges, texts, autotexts = ax.pie(
    allocs,
    labels=sectors,
    colors=colors11,
    autopct="%1.0f%%",
    startangle=90,
    pctdistance=0.75,
    wedgeprops=dict(width=0.5, edgecolor=BG, linewidth=2),
)
for t in texts:
    t.set_fontsize(10)
    t.set_color(TEXT)
for t in autotexts:
    t.set_fontsize(11)
    t.set_fontweight("bold")
    t.set_color(TEXT)
ax.set_title(
    "The Consumer Regime Portfolio — Asset Allocation",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{PREFIX}-11-allocation")

print("\nAll charts generated.")
