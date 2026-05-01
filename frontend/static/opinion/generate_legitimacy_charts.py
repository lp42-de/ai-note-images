#!/usr/bin/env python3
"""Generate charts for The Legitimacy Premium opinion piece."""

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


P = "the-legitimacy-premium"

# 1: Gold across legitimacy crises — multi-era returns
print("1: Gold across crises")
fig, ax = plt.subplots(figsize=(11, 5.5))
crises = [
    "1971-1980\nNixon Shock\n+ Watergate\n+ Stagflation",
    "2008-2011\nGFC + Euro\nCrisis + S&P\nUS Downgrade",
    "2020-2026\nCOVID + Ukraine\n+ Reserve\nWeaponization",
]
gold_returns = [2329, 165, 200]  # %
labels = ["$35 → $850", "$700 → $1,900", "$1,050 → $3,150"]
colors = [GOLD, AMBER, RED]
bars = ax.bar(
    crises,
    gold_returns,
    color=colors,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v, label in zip(bars, gold_returns, labels, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 50,
        f"+{v}%",
        ha="center",
        fontweight="bold",
        fontsize=14,
        color=TEXT,
    )
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() / 2,
        label,
        ha="center",
        va="center",
        fontweight="bold",
        fontsize=11,
        color="white",
    )
ax.set_ylim(0, 2700)
ax.set_ylabel("Gold price appreciation (%)")
ax.set_title(
    "Gold Across Legitimacy Crises — The 2,000-Year Hedge",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-01-gold-crises")

# 2: Currency debasement — modern cases, log scale
print("2: Currency debasement")
fig, ax = plt.subplots(figsize=(11, 5.5))
currencies = [
    "Argentine\nPeso\n(2017→26)",
    "Turkish\nLira\n(2017→26)",
    "Russian\nRuble\n(2022→26)",
    "Venezuelan\nBolivar\n(2013→24)",
    "Weimar\nMark\n(1921→23)",
    "Roman\nDenarius\n(early 3rd c.)",
]
losses = [98, 90, 30, 99.999, 99.9999, 95]
colors = [RED, AMBER, AMBER, RED, PURPLE, GRAY]
bars = ax.bar(
    currencies,
    losses,
    color=colors,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, losses, strict=False):
    label = f"{v:.0f}%" if v < 99.9 else f"~{v}%"
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        label,
        ha="center",
        fontweight="bold",
        fontsize=12,
        color=TEXT,
    )
ax.set_ylim(0, 115)
ax.set_ylabel("Cumulative depreciation vs hard money (%)")
ax.set_title(
    "Debasement — The Universal Symptom of Legitimacy Crisis",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-02-debasement")

# 3: Bond spread blowouts during legitimacy crises
print("3: Spread blowouts")
fig, ax = plt.subplots(figsize=(11, 5.5))
events = [
    "Russia\nGKO\n(Aug 1998)",
    "Argentina\nDefault\n(Dec 2001)",
    "Greek\nReferendum\n(Jul 2015)",
    "UK Truss\nMini-Budget\n(Sep 2022)",
    "Italy BTP\n(2011 EU\ncrisis)",
    "France OAT\n(Apr 2026)",
]
spread_widening = [18000, 7000, 1900, 140, 575, 100]  # bps move
colors3 = [RED, RED, AMBER, BLUE, AMBER, BLUE]
bars = ax.bar(
    events,
    spread_widening,
    color=colors3,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, spread_widening, strict=False):
    label = f"{v:,} bps" if v >= 1000 else f"{v} bps"
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() * 1.15,
        label,
        ha="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.set_yscale("log")
ax.set_ylim(50, 50000)
ax.set_ylabel("Yield spread widening (basis points, log scale)")
ax.set_title(
    "Sovereign Spreads — Bond Markets Price Legitimacy First",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-03-spreads")

# 4: 2026 legitimacy scorecard — major economies
print("4: 2026 scorecard")
fig, ax = plt.subplots(figsize=(11, 6))
countries = [
    "Russia",
    "China",
    "Iran",
    "Turkey",
    "France",
    "UK",
    "USA",
    "Japan",
    "Germany",
    "India",
    "Italy",
    "Singapore",
    "Switzerland",
]
# Lower = more legitimacy stress (1=collapsed, 10=rock-solid)
scores = [2, 4, 2, 3, 4, 5, 5, 5, 5, 6, 7, 9, 10]


def color_for(s):
    if s <= 3:
        return RED
    if s <= 5:
        return AMBER
    if s <= 7:
        return BLUE
    return GREEN


colors4 = [color_for(s) for s in scores]
bars = ax.barh(
    countries,
    scores,
    color=colors4,
    height=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, s in zip(bars, scores, strict=False):
    ax.text(
        bar.get_width() + 0.15,
        bar.get_y() + bar.get_height() / 2,
        f"{s}/10",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.invert_yaxis()
ax.set_xlim(0, 11.5)
ax.set_xlabel("Regime legitimacy score (10 = rock solid, 1 = collapsed)")
ax.set_title(
    "The 2026 Legitimacy Map — 7 of the Top 10 Economies Are Wobbling",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.text(
    0.97,
    0.10,
    "STRESSED",
    transform=ax.transAxes,
    fontsize=11,
    color=RED,
    fontweight="bold",
    alpha=0.7,
    ha="right",
)
ax.text(
    0.97,
    0.04,
    "STABLE",
    transform=ax.transAxes,
    fontsize=11,
    color=GREEN,
    fontweight="bold",
    alpha=0.7,
    ha="right",
)
save(fig, f"{P}-04-scorecard")

# 5: Defense spending surge — the rally-round-the-flag tell
print("5: Defense spending")
fig, ax = plt.subplots(figsize=(11, 5.5))
years = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
us = [778, 800, 800, 877, 916, 895, 1010]
china = [252, 270, 290, 296, 314, 330, 350]  # PPP-adjusted estimates
russia = [62, 66, 86, 109, 146, 160, 175]
europe = [281, 300, 345, 400, 457, 510, 580]  # Ex-US NATO Europe
ax.plot(
    years,
    us,
    color=BLUE,
    linewidth=3,
    marker="o",
    markersize=8,
    label="United States",
    zorder=3,
)
ax.plot(
    years,
    china,
    color=RED,
    linewidth=3,
    marker="s",
    markersize=8,
    label="China (PPP est.)",
    zorder=3,
)
ax.plot(
    years,
    europe,
    color=GREEN,
    linewidth=3,
    marker="^",
    markersize=8,
    label="Europe (ex-US NATO)",
    zorder=3,
)
ax.plot(
    years,
    russia,
    color=AMBER,
    linewidth=3,
    marker="D",
    markersize=8,
    label="Russia",
    zorder=3,
)
ax.set_xlim(2019.5, 2026.5)
ax.set_ylabel("Annual defense spending (USD Billions)")
ax.set_title(
    "Defense Spending — The Surge Always Precedes the Crisis",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper left", framealpha=0.3, edgecolor=GRID)
ax.annotate(
    "US first $1T budget\n(2026 request)",
    xy=(2026, 1010),
    xytext=(2024.2, 950),
    fontsize=10,
    color=BLUE,
    fontweight="bold",
    arrowprops=dict(arrowstyle="->", color=BLUE, alpha=0.6),
)
save(fig, f"{P}-05-defense")

# 6: The Legitimacy Premium portfolio allocation
print("6: Portfolio allocation")
fig, ax = plt.subplots(figsize=(10, 6.5))
sectors = [
    "Defensive\nSectors\n(staples, healthcare,\ntobacco)",
    "Energy &\nResources",
    "Diversified\nJurisdictions\n(SG, CH, NO, AU)",
    "Precious\nMetals\n(gold, silver, royalties)",
    "Defense &\nSecurity",
    "Short-Duration\nTreasuries",
    "Crypto\n(BTC + ETH)",
    "Real Assets\n(infra, farmland,\ntimber)",
]
allocs = [20, 15, 15, 15, 10, 10, 8, 7]
colors6 = [BLUE, AMBER, GREEN, GOLD, RED, GRAY, PURPLE, CYAN]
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
    "The Legitimacy Premium Portfolio — Target Allocation",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-06-allocation")

print("\nDone.")
