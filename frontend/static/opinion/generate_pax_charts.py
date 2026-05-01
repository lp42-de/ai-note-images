#!/usr/bin/env python3
"""Generate charts for The Pax Americana Dividend opinion piece."""

import matplotlib

matplotlib.use("Agg")
import os

import matplotlib.pyplot as plt
import numpy as np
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
GOLD = "#fbbf24"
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


P = "the-pax-americana-dividend"

# 1: Working hours ranking
print("1: Working hours")
fig, ax = plt.subplots(figsize=(11, 7))
countries = [
    "Germany",
    "Denmark",
    "Netherlands",
    "Norway",
    "Sweden",
    "France",
    "Switzerland",
    "UK",
    "Japan",
    "Italy",
    "Spain",
    "Canada",
    "Australia",
    "US",
    "S. Korea",
    "Singapore",
    "Mexico",
    "China (est.)",
]
hours = [
    1341,
    1372,
    1420,
    1427,
    1437,
    1500,
    1495,
    1532,
    1607,
    1669,
    1644,
    1685,
    1707,
    1788,
    1872,
    1830,
    2226,
    2215,
]


def color_h(h):
    if h < 1500:
        return GREEN
    if h < 1700:
        return BLUE
    if h < 1900:
        return AMBER
    return RED


colors = [color_h(h) for h in hours]
bars = ax.barh(
    countries,
    hours,
    color=colors,
    height=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, h in zip(bars, hours, strict=False):
    ax.text(
        bar.get_width() + 10,
        bar.get_y() + bar.get_height() / 2,
        f"{h:,}",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=10,
        color=TEXT,
    )
ax.invert_yaxis()
ax.set_xlim(1200, 2400)
ax.set_xlabel("Annual working hours per worker")
ax.set_title(
    "Annual Working Hours — The US Works 11 Extra Weeks vs Germany",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.axvline(1788, color=RED, linestyle="--", alpha=0.5, linewidth=1.5)
ax.text(1792, 0.3, "US", fontsize=10, color=RED, fontweight="bold")
save(fig, f"{P}-01-hours")

# 2: Healthcare spending vs life expectancy
print("2: Healthcare vs life expectancy")
fig, ax = plt.subplots(figsize=(11, 6))
# (spending per capita USD, life expectancy)
data = {
    "US": (14500, 77.5, RED),
    "Germany": (7400, 81.7, BLUE),
    "France": (6600, 82.8, BLUE),
    "UK": (5600, 81.2, BLUE),
    "Japan": (5100, 84.6, GREEN),
    "Australia": (5900, 83.5, GREEN),
    "Canada": (6200, 82.1, BLUE),
    "S. Korea": (3900, 83.7, GREEN),
    "Italy": (4500, 83.4, BLUE),
    "Spain": (4200, 83.5, BLUE),
    "Singapore": (4500, 83.9, GREEN),
    "Switzerland": (8000, 84.0, GREEN),
    "Sweden": (6300, 83.2, BLUE),
    "Norway": (7200, 83.3, BLUE),
    "China": (900, 78.6, AMBER),
}
for name, (spend, life, color) in data.items():
    ax.scatter(spend, life, color=color, s=120, zorder=3, edgecolors="white", linewidth=0.8)
    offset = (10, 5) if name != "US" else (10, -12)
    if name in ("Spain", "Italy"):
        offset = (-40, -12)
    if name == "Singapore":
        offset = (10, -10)
    if name == "S. Korea":
        offset = (-50, 8)
    ax.annotate(
        name,
        (spend, life),
        textcoords="offset points",
        xytext=offset,
        fontsize=9,
        fontweight="bold",
        color=color,
    )
ax.set_xlabel("Healthcare spending per capita (USD)")
ax.set_ylabel("Life expectancy at birth (years)")
ax.set_title(
    "The US Healthcare Paradox — Most Expensive, Worst Outcomes Among Peers",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.set_xlim(0, 16000)
ax.set_ylim(76, 86)
# Add annotation for China above US
ax.annotate(
    "China now outlives\nthe US at 1/16th the cost",
    xy=(900, 78.6),
    xytext=(3000, 78.0),
    fontsize=10,
    color=AMBER,
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=AMBER, alpha=0.7),
)
save(fig, f"{P}-02-healthcare")

# 3: Quality of life / happiness
print("3: Quality of life")
fig, ax = plt.subplots(figsize=(11, 6))
countries3 = [
    "Finland",
    "Denmark",
    "Iceland",
    "Switzerland",
    "Netherlands",
    "Norway",
    "Sweden",
    "Australia",
    "Germany",
    "Canada",
    "UK",
    "France",
    "Japan",
    "US",
    "S. Korea",
    "China",
]
scores = [
    7.8,
    7.6,
    7.5,
    7.5,
    7.4,
    7.3,
    7.3,
    7.1,
    7.0,
    6.9,
    6.7,
    6.6,
    6.1,
    6.3,
    5.9,
    5.8,
]
ranks = list(range(1, len(countries3) + 1))


# Color: green for top, blue for mid, amber for lower, red for US
def color_q(c, s):
    if c == "US":
        return RED
    if s >= 7.2:
        return GREEN
    if s >= 6.5:
        return BLUE
    return AMBER


colors3 = [color_q(c, s) for c, s in zip(countries3, scores, strict=False)]
bars = ax.barh(
    countries3,
    scores,
    color=colors3,
    height=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, s in zip(bars, scores, strict=False):
    ax.text(
        bar.get_width() + 0.05,
        bar.get_y() + bar.get_height() / 2,
        f"{s:.1f}",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=10,
        color=TEXT,
    )
ax.invert_yaxis()
ax.set_xlim(5, 8.5)
ax.set_xlabel("World Happiness Report score")
ax.set_title(
    "Happiness Rankings — Every Non-Hegemon Beats the Hegemon",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-03-happiness")

# 4: Defense spending — hegemony tax
print("4: Hegemony tax")
fig, ax = plt.subplots(figsize=(11, 5.5))
cats = [
    "United\nStates",
    "China\n(official)",
    "EU\n(combined)",
    "Japan",
    "S. Korea",
    "Australia",
]
spend = [1010, 254, 350, 75, 48, 35]
pct_gdp = [3.5, 1.5, 1.9, 2.0, 2.8, 2.1]
colors4 = [RED, AMBER, BLUE, BLUE, BLUE, BLUE]
bars = ax.bar(cats, spend, color=colors4, width=0.55, edgecolor="white", linewidth=0.5, zorder=3)
for bar, v, pct in zip(bars, spend, pct_gdp, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 15,
        f"${v}B",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() / 2,
        f"{pct}% GDP",
        ha="center",
        fontweight="bold",
        fontsize=11,
        color="white",
    )
ax.set_ylim(0, 1150)
ax.set_ylabel("Annual defense spending (USD Billions, 2026)")
ax.set_title(
    "The Hegemony Tax — US Spends More Than the Next 10 Combined",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
# Draw the "2% GDP" line for US
ax.axhline(580, color=GREEN, linestyle="--", linewidth=1.5, alpha=0.6)
ax.text(
    5.5,
    590,
    "2% GDP = $580B\n(NATO standard)",
    fontsize=10,
    color=GREEN,
    fontweight="bold",
    ha="right",
)
ax.annotate(
    "",
    xy=(0, 580),
    xytext=(0, 1010),
    arrowprops=dict(arrowstyle="<->", color=GOLD, linewidth=2),
)
ax.text(0.6, 795, "$430B\npeace\ndividend", fontsize=11, color=GOLD, fontweight="bold")
save(fig, f"{P}-04-hegemony-tax")

# 5: US chokepoints scorecard
print("5: Chokepoints")
fig, ax = plt.subplots(figsize=(11, 5.5))
chokepoints = [
    "Semiconductor\ndesign + EDA",
    "AI / frontier\nmodels",
    "Energy\nindependence",
    "Financial\nsystem (SWIFT)",
    "Space +\nsatellites",
    "Nuclear\ndeterrent",
    "Geographic\nbuffer (oceans)",
    "Intelligence\n(Five Eyes)",
]
us_control = [10, 9, 10, 9, 9, 10, 10, 10]  # 1-10
china_challenge = [4, 6, 2, 3, 5, 6, 2, 3]  # 1-10
x = np.arange(len(chokepoints))
w = 0.35
bars1 = ax.bar(x - w / 2, us_control, w, label="US control level", color=BLUE, zorder=3)
bars2 = ax.bar(x + w / 2, china_challenge, w, label="China challenge level", color=RED, zorder=3)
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
ax.set_xticklabels(chokepoints, fontsize=9)
ax.set_ylim(0, 12)
ax.set_ylabel("Score (1-10)")
ax.set_title(
    "The Chokepoints That Survive Transition — US Retains Strategic Veto",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, f"{P}-05-chokepoints")

# 6: Peace dividend portfolio
print("6: Portfolio")
fig, ax = plt.subplots(figsize=(10, 6.5))
sectors = [
    "US domestic\n(healthcare, infra,\nconsumer)",
    "Broad global\nindex",
    "Chokepoint\nstocks\n(chips, AI, energy)",
    "EU quality-of-life\nplays",
    "Gold + real\nassets",
    "Short-duration\nTreasuries",
]
allocs = [25, 30, 20, 10, 10, 5]
colors6 = [BLUE, CYAN, PURPLE, GREEN, GOLD, GRAY]
wedges, texts, autotexts = ax.pie(
    allocs,
    labels=sectors,
    colors=colors6,
    autopct="%1.0f%%",
    startangle=90,
    pctdistance=0.78,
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
    "The Peace Dividend Portfolio — Positioning for Domestic Pivot",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-06-allocation")

print("\nDone.")
