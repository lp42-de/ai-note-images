#!/usr/bin/env python3
"""Generate charts for The Agency Stack opinion piece."""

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


P = "the-agency-stack"

# 1: JST "Rate of Return on Everything" — housing vs equity long horizon
print("1: Housing vs equity long horizon")
fig, ax = plt.subplots(figsize=(11, 5.5))
periods = [
    "1870-1939\nPre-WWII",
    "1950-2015\nPost-WWII",
    "1976-2026\n50-year US",
    "100-year US\n1926-2026",
    "150-year\nJST avg 16 countries",
]
housing = [7.29, 7.44, 5.5, 5.8, 7.05]
equity = [6.68, 8.28, 7.8, 7.0, 6.89]
x = np.arange(len(periods))
w = 0.35
bars1 = ax.bar(x - w / 2, housing, w, label="Housing (total return, real)", color=AMBER, zorder=3)
bars2 = ax.bar(x + w / 2, equity, w, label="Equity (total return, real)", color=BLUE, zorder=3)
for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.12,
            f"{bar.get_height():.1f}%",
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
ax.set_xticks(x)
ax.set_xticklabels(periods)
ax.set_ylim(0, 10)
ax.set_ylabel("Real annualized total return (%)")
ax.set_title(
    "Housing vs Equity — Returns Are Closer Than You Think (Jordà-Schularick-Taylor)",
    fontsize=13,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, f"{P}-01-housing-vs-equity")

# 2: Agency cost ladder
print("2: Agency cost ladder")
fig, ax = plt.subplots(figsize=(11, 6.5))
assets = [
    "Physical gold\n(in safe)",
    "Direct real estate\n(owner-operator)",
    "Gold ETFs\n(IAU, GLDM)",
    "Broad index funds\n(VTI, VOO)",
    "Royalty companies\n(FNV, WPM)",
    "Public REITs\n(internally managed)",
    "Active mutual funds",
    "Non-traded REITs",
    "Private equity\n(2 and 20)",
    "Venture capital",
    "RE syndications\n(promoter-led)",
    "Hedge funds\n(fund of funds)",
]
annual_bps = [0, 20, 25, 5, 50, 100, 90, 300, 500, 550, 650, 700]
colors = [
    GREEN if v < 50 else (AMBER if v < 200 else (PURPLE if v < 400 else RED)) for v in annual_bps
]
bars = ax.barh(
    assets,
    annual_bps,
    color=colors,
    height=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, annual_bps, strict=False):
    label = f"~{v} bps/yr" if v > 0 else "zero"
    ax.text(
        bar.get_width() + 15,
        bar.get_y() + bar.get_height() / 2,
        label,
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=10,
        color=TEXT,
    )
ax.invert_yaxis()
ax.set_xlim(0, 850)
ax.set_xlabel("Estimated annual agency cost (basis points)")
ax.set_title(
    "The Agency Cost Ladder — Where Your Returns Actually Go",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-02-agency-ladder")

# 3: PE PME deterioration by vintage
print("3: PE PME by vintage")
fig, ax = plt.subplots(figsize=(11, 5.5))
vintages = [
    "1990-2000\nGolden era",
    "2001-2005\nPost-dotcom",
    "2006-2015\nPost-GFC",
    "2016-2019\nLate cycle",
    "2020-2022\nZIRP peak",
]
pme_sp500 = [1.22, 1.18, 1.12, 1.04, 0.95]
colors_pme = [GREEN, GREEN, BLUE, AMBER, RED]
bars = ax.bar(
    vintages,
    pme_sp500,
    color=colors_pme,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, pme_sp500, strict=False):
    delta = (v - 1.0) * 100
    sign = "+" if delta > 0 else ""
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 0.02,
        f"{v:.2f}",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() - 0.06,
        f"{sign}{delta:.0f}%",
        ha="center",
        fontweight="bold",
        fontsize=10,
        color="white",
    )
ax.axhline(1.0, color=GRAY, linestyle="--", linewidth=1.5, alpha=0.7, zorder=2)
ax.text(
    0.02,
    1.01,
    "Ties S&P 500 net of fees",
    transform=ax.transAxes,
    fontsize=10,
    color=GRAY,
    style="italic",
)
ax.set_ylim(0.8, 1.4)
ax.set_ylabel("Public Market Equivalent (PME) vs S&P 500")
ax.set_title(
    "PE Outperformance Has Decayed to Zero — Kaplan-Schoar PME by Vintage",
    fontsize=13,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-03-pe-pme")

# 4: VC power law distribution
print("4: VC power law")
fig, ax = plt.subplots(figsize=(10, 5.5))
buckets = ["<1x\n(loss)", "1-3x", "3-5x", "5-10x", "10-50x", "50x+"]
pct_of_deals = [65, 20, 6, 4.5, 4, 0.5]
pct_of_returns = [-10, 15, 10, 15, 35, 35]  # illustrative
x = np.arange(len(buckets))
w = 0.35
bars1 = ax.bar(x - w / 2, pct_of_deals, w, label="% of deals", color=RED, zorder=3)
bars2 = ax.bar(x + w / 2, pct_of_returns, w, label="% of returns", color=GREEN, zorder=3)
for bar in bars1:
    if bar.get_height() >= 2:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 1,
            f"{bar.get_height():.0f}%",
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
for bar in bars2:
    h = bar.get_height()
    if abs(h) >= 2:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + (1 if h > 0 else -3),
            f"{h:.0f}%",
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
ax.axhline(0, color=GRAY, linewidth=1, alpha=0.5)
ax.set_xticks(x)
ax.set_xticklabels(buckets)
ax.set_ylabel("Percent (%)")
ax.set_title(
    "The VC Power Law — 4.5% of Deals Produce 70% of Returns",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
ax.set_ylim(-15, 75)
save(fig, f"{P}-04-power-law")

# 5: Geographic dispersion — SF vs Detroit vs Tokyo
print("5: Geographic dispersion")
fig, ax = plt.subplots(figsize=(11, 5.5))
cities = [
    "San Francisco\n(1980-2026)",
    "Austin\n(2010-2024)",
    "US National\n(1980-2026)",
    "Tokyo\n(1989-2026)",
    "Detroit\n(2000-2020)",
    "China Tier-3\n(2021-2026)",
]
real_pct = [290, 200, 90, -40, -60, -45]
colors5 = [GREEN if v > 100 else (AMBER if v > 0 else RED) for v in real_pct]
bars = ax.bar(
    cities,
    real_pct,
    color=colors5,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, real_pct, strict=False):
    sign = "+" if v > 0 else ""
    offset = 12 if v > 0 else -20
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + offset,
        f"{sign}{v}%",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
ax.axhline(0, color=GRAY, linewidth=1.5, alpha=0.7, zorder=2)
ax.set_ylim(-100, 350)
ax.set_ylabel("Real home price change (%)")
ax.set_title(
    "Geographic Dispersion — Real Estate Is a Bet on One Metro",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-05-geographic")

# 6: Portfolio allocation — broad index as baseline
print("6: Portfolio allocation")
fig, ax = plt.subplots(figsize=(10, 6.5))
sectors = [
    "Broad global\nequity index\n(VT / VTI+VXUS)",
    "Primary residence\n(use, not invest)",
    "Physical gold\n+ royalties",
    "Short-duration\nTreasuries / cash",
    "Defense & energy\n(theme tilts)",
    "Top-quartile\nPE / VC\n(only if accessible)",
    "Direct RE\n(operator edge)",
]
allocs = [55, 15, 10, 8, 7, 3, 2]
colors6 = [BLUE, AMBER, GOLD, GRAY, RED, PURPLE, GREEN]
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
    "The Agency-Aware Portfolio — Broad Index as the Baseline",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-06-allocation")

print("\nDone.")
