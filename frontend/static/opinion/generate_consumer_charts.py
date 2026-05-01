#!/usr/bin/env python3
"""Generate charts for The Consumer Leverage opinion piece."""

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

# ── 1: Consumption as % of GDP ──
print("1: Consumption % GDP")
fig, ax = plt.subplots(figsize=(12, 6))
countries = [
    "United\nStates",
    "United\nKingdom",
    "India",
    "France",
    "Japan",
    "Germany",
    "Australia",
    "South\nKorea",
    "UAE",
    "Saudi\nArabia",
    "China",
]
pcts = [68, 63, 61, 54, 55, 55, 51, 49, 45, 40, 40]
colors = [BLUE, BLUE, GREEN, PURPLE, AMBER, AMBER, CYAN, AMBER, RED, RED, RED]
bars = ax.bar(
    countries,
    pcts,
    color=colors,
    width=0.65,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, p in zip(bars, pcts, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1,
        f"{p}%",
        ha="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.axhline(y=60, color=GREEN, linestyle=":", alpha=0.4, linewidth=1.5)
ax.text(
    0.98,
    0.72,
    "Global avg ~60%",
    transform=ax.transAxes,
    fontsize=10,
    alpha=0.6,
    color=GREEN,
    ha="right",
)
ax.set_ylim(0, 80)
ax.set_ylabel("Household Consumption (% of GDP)")
ax.set_title(
    "Consumer Power by Economy — Who Spends, Who Saves",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{PREFIX}-01-consumption")

# ── 2: Trade Balance ──
print("2: Trade balance")
fig, ax = plt.subplots(figsize=(11, 5.5))
countries2 = [
    "US",
    "UK",
    "India",
    "France",
    "Japan",
    "Germany",
    "S. Korea",
    "China",
    "Saudi",
]
balances = [-918, -25, -78, -50, 180, 210, 52, 800, -20]
colors2 = [RED, RED, RED, RED, GREEN, GREEN, GREEN, GREEN, RED]
bars = ax.barh(
    countries2,
    balances,
    color=colors2,
    height=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
ax.axvline(x=0, color=TEXT, linewidth=1, alpha=0.5)
for bar, b in zip(bars, balances, strict=False):
    label = f"${abs(b)}B" if abs(b) >= 100 else f"${abs(b)}B"
    sign = "+" if b > 0 else "-"
    x = bar.get_width() + 20 if b > 0 else bar.get_width() - 20
    ha = "left" if b > 0 else "right"
    ax.text(
        x,
        bar.get_y() + bar.get_height() / 2,
        f"{sign}{label}",
        ha=ha,
        va="center",
        fontweight="bold",
        fontsize=10,
        color=TEXT,
    )
ax.set_xlabel("Trade Balance (USD Billions, 2024)")
ax.set_title(
    "Consumer Economies Run Deficits — Producer Economies Run Surpluses",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.invert_yaxis()
save(fig, f"{PREFIX}-02-trade")

# ── 3: Consumer Confidence Historical ──
print("3: Consumer confidence")
fig, ax = plt.subplots(figsize=(12, 5.5))
years = [
    2000,
    2001,
    2003,
    2005,
    2007,
    2008,
    2009,
    2010,
    2012,
    2014,
    2016,
    2018,
    2019,
    2020,
    2020.3,
    2021,
    2022,
    2023,
    2024,
    2025,
    2026,
]
cci = [
    145,
    85,
    75,
    105,
    112,
    60,
    25,
    55,
    65,
    90,
    100,
    130,
    132,
    133,
    86,
    127,
    98,
    108,
    113,
    100,
    92,
]
michigan = [
    111,
    82,
    80,
    88,
    90,
    60,
    56,
    68,
    72,
    82,
    87,
    98,
    96,
    101,
    72,
    85,
    50,
    62,
    74,
    60,
    48,
]
ax.plot(
    years,
    cci,
    color=BLUE,
    linewidth=2,
    marker="o",
    markersize=4,
    label="Conference Board CCI",
    zorder=3,
)
ax.plot(
    years,
    michigan,
    color=GREEN,
    linewidth=2,
    marker="s",
    markersize=4,
    label="Michigan Sentiment",
    zorder=3,
)
# Crisis annotations
ax.annotate(
    "9/11",
    xy=(2001, 85),
    xytext=(2001.5, 120),
    arrowprops=dict(arrowstyle="->", color=RED, lw=1),
    fontsize=9,
    color=RED,
)
ax.annotate(
    "GFC\n(CCI: 25)",
    xy=(2009, 25),
    xytext=(2010.5, 30),
    arrowprops=dict(arrowstyle="->", color=RED, lw=1),
    fontsize=9,
    color=RED,
)
ax.annotate(
    "COVID",
    xy=(2020.3, 86),
    xytext=(2019, 110),
    arrowprops=dict(arrowstyle="->", color=RED, lw=1),
    fontsize=9,
    color=RED,
)
ax.annotate(
    "Inflation\n(Mich: 50)",
    xy=(2022, 50),
    xytext=(2023, 40),
    arrowprops=dict(arrowstyle="->", color=RED, lw=1),
    fontsize=9,
    color=RED,
)
ax.annotate(
    "Apr 2026\n(Mich: 48)",
    xy=(2026, 48),
    xytext=(2025, 30),
    arrowprops=dict(arrowstyle="->", color=RED, lw=1.5),
    fontsize=9,
    fontweight="bold",
    color=RED,
)
ax.set_xlim(1999, 2027)
ax.set_ylim(15, 160)
ax.set_title(
    "US Consumer Confidence (2000-2026) — The Signal That Moves GDP",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, f"{PREFIX}-03-confidence")

# ── 4: GDP Growth — Consumer vs Producer Economies ──
print("4: GDP growth comparison")
fig, ax = plt.subplots(figsize=(11, 6))
labels = [
    "US\n(consumer)",
    "India\n(consumer)",
    "UK\n(consumer)",
    "France\n(balanced)",
    "China\n(producer)",
    "S. Korea\n(producer)",
    "Japan\n(producer)",
    "Germany\n(producer)",
]
growth_2024 = [2.8, 6.5, 1.0, 1.2, 5.0, 2.0, 0.1, -0.2]
colors4 = [BLUE, GREEN, BLUE, PURPLE, RED, AMBER, AMBER, RED]
bars = ax.bar(
    labels,
    growth_2024,
    color=colors4,
    width=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, g in zip(bars, growth_2024, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + (0.15 if g >= 0 else -0.3),
        f"{g}%",
        ha="center",
        fontweight="bold",
        fontsize=11,
        color=GREEN if g > 1 else (AMBER if g > 0 else RED),
    )
ax.axhline(y=0, color=TEXT, linewidth=0.5, alpha=0.5)
ax.set_ylabel("GDP Growth Rate (%)")
ax.set_title(
    "2024 GDP Growth — Consumer Economies vs Producer Economies",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
save(fig, f"{PREFIX}-04-gdp")

# ── 5: Strategic Onshore Industries ──
print("5: Strategic industries")
fig, ax = plt.subplots(figsize=(11, 6))
industries = [
    "Semiconductors",
    "Pharma / APIs",
    "Critical Minerals",
    "Defense /\nAerospace",
    "Energy /\nNuclear",
    "Financial\nInfra",
    "Telecom\nInfra",
    "AI / Advanced\nComputing",
]
import_dep = [88, 80, 70, 60, 35, 20, 55, 45]
colors5 = [RED if d >= 60 else AMBER if d >= 40 else GREEN for d in import_dep]
bars = ax.barh(
    industries,
    import_dep,
    color=colors5,
    height=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, d in zip(bars, import_dep, strict=False):
    ax.text(
        bar.get_width() + 1.5,
        bar.get_y() + bar.get_height() / 2,
        f"{d}%",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.set_xlim(0, 100)
ax.set_xlabel("US Import Dependency (%)")
ax.set_title(
    "Strategic Industry Import Dependency — What Must Stay Onshore",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.invert_yaxis()
ax.axvline(x=50, color=RED, linestyle=":", alpha=0.4)
ax.text(52, 7.5, "Critical\nthreshold", fontsize=9, color=RED, alpha=0.6)
save(fig, f"{PREFIX}-05-onshore")

# ── 6: Savings Rate Comparison ──
print("6: Savings rate")
fig, ax = plt.subplots(figsize=(10, 5.5))
countries6 = [
    "China",
    "S. Korea",
    "Germany",
    "Japan",
    "France",
    "Australia",
    "India",
    "UK",
    "US",
]
savings = [43, 35, 28, 25, 18, 22, 20, 8, 5]
colors6 = [RED, RED, AMBER, AMBER, PURPLE, CYAN, GREEN, BLUE, BLUE]
bars = ax.barh(
    countries6,
    savings,
    color=colors6,
    height=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, s in zip(bars, savings, strict=False):
    ax.text(
        bar.get_width() + 1,
        bar.get_y() + bar.get_height() / 2,
        f"{s}%",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.set_xlim(0, 55)
ax.set_xlabel("Household Savings Rate (%)")
ax.set_title(
    "The Savings Trap — High Savings = Suppressed Consumption",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.invert_yaxis()
ax.axvline(x=15, color=GREEN, linestyle=":", alpha=0.3)
ax.text(16, 8, "OECD avg\n~15%", fontsize=9, color=GREEN, alpha=0.6)
save(fig, f"{PREFIX}-06-savings")

print("\nAll charts generated.")
