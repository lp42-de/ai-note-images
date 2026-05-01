#!/usr/bin/env python3
"""Generate charts for The Compounding Machine opinion piece."""

import matplotlib

matplotlib.use("Agg")
import os

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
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


P = "the-compounding-machine"

# ── 1: Healthcare spending explosion ──
print("1: Healthcare spending")
fig, ax = plt.subplots(figsize=(11, 5.5))
years = [2023, 2025, 2028, 2030, 2033]
spending = [4.9, 5.3, 5.9, 6.8, 7.7]
ax.plot(years, spending, color=RED, linewidth=3, marker="o", markersize=10, zorder=3)
ax.fill_between(years, spending, alpha=0.15, color=RED)
for y, s in zip(years, spending, strict=False):
    ax.annotate(
        f"${s}T",
        (y, s),
        textcoords="offset points",
        xytext=(0, 18),
        ha="center",
        fontsize=12,
        fontweight="bold",
        color=RED,
    )
ax.set_xlim(2022, 2034)
ax.set_ylim(4, 8.5)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x:.0f}T"))
ax.set_title(
    "US Healthcare Spending — The $7T Freight Train",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.set_ylabel("National Health Expenditure (Trillions)")
pct = ax.twinx()
pct.plot(
    years,
    [17.6, 18.2, 18.9, 19.4, 20.3],
    color=AMBER,
    linewidth=2,
    linestyle="--",
    marker="s",
    markersize=6,
)
pct.set_ylabel("% of GDP", color=AMBER)
pct.tick_params(axis="y", labelcolor=AMBER)
pct.set_ylim(16, 22)
save(fig, f"{P}-01-healthcare-spending")

# ── 2: Boomer aging timeline ──
print("2: Boomer aging")
fig, ax = plt.subplots(figsize=(11, 5.5))
milestones = [
    "Peak 65\n(11,200/day)",
    "All Boomers\n65+ (2030)",
    "80+ Pop\nDoubles (2045)",
    "Medicare\n$2T (2036)",
]
values = [11200, 73000, 29400, 2000]
colors = [AMBER, RED, PURPLE, BLUE]
bars = ax.bar(milestones, [100, 100, 100, 100], color=colors, width=0.5, alpha=0.8, zorder=3)
for bar, _v, label in zip(
    bars,
    values,
    ["11,200\nper day", "73M\npeople", "29.4M\npeople", "$2.0T\nper year"],
    strict=False,
):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        50,
        label,
        ha="center",
        va="center",
        fontsize=14,
        fontweight="bold",
        color="white",
    )
ax.set_ylim(0, 120)
ax.set_yticks([])
ax.grid(False)
ax.set_title(
    "The Demographic Freight Train — Baby Boomer Milestones",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-02-boomer-milestones")

# ── 3: Gen X retirement gap ──
print("3: Gen X gap")
fig, ax = plt.subplots(figsize=(10, 5.5))
categories = ["Average\n401(k)", "Retirement\nTarget", "Lifetime\nHealthcare", "Gap"]
values = [222, 1460, 173, 1238]
colors = [GREEN, BLUE, RED, RED]
bars = ax.bar(
    categories,
    values,
    color=colors,
    width=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, values, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 30,
        f"${v}K",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
ax.set_ylim(0, 1700)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${int(x)}K"))
ax.set_title("Gen X Retirement — The $1.2M Gap", fontsize=15, fontweight="bold", pad=15)
ax.set_ylabel("USD (Thousands)")
save(fig, f"{P}-03-genx-gap")

# ── 4: AI healthcare market growth ──
print("4: AI healthcare market")
fig, ax = plt.subplots(figsize=(10, 5.5))
years2 = [2024, 2026, 2028, 2030, 2033, 2035]
market = [28, 50, 120, 280, 650, 1200]
ax.plot(years2, market, color=GREEN, linewidth=3, marker="o", markersize=8, zorder=3)
ax.fill_between(years2, market, alpha=0.12, color=GREEN)
for y, m in zip(years2, market, strict=False):
    ax.annotate(
        f"${m}B",
        (y, m),
        textcoords="offset points",
        xytext=(0, 15),
        ha="center",
        fontsize=11,
        fontweight="bold",
        color=GREEN,
    )
ax.set_xlim(2023, 2036)
ax.set_yscale("log")
ax.set_ylim(20, 2000)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${int(x)}B"))
ax.set_title(
    "AI in Healthcare — $28B to $1.2T in a Decade (41.5% CAGR)",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.set_ylabel("Market Size (USD Billions, log scale)")
save(fig, f"{P}-04-ai-healthcare")

# ── 5: Robotics market by sector ──
print("5: Robotics by sector")
fig, ax = plt.subplots(figsize=(11, 5.5))
sectors = [
    "Service\nRobotics",
    "Industrial\nManufacturing",
    "Medical /\nSurgical",
    "Agricultural",
    "Humanoid",
    "Eldercare\nAssistive",
]
size_2025 = [65.6, 24.6, 13.7, 17.7, 2, 3.1]
size_2030 = [168.8, 36.7, 27.1, 56.3, 18, 10]
x = range(len(sectors))
w = 0.35
bars1 = ax.bar([i - w / 2 for i in x], size_2025, w, label="2025", color=BLUE, zorder=3)
bars2 = ax.bar(
    [i + w / 2 for i in x],
    size_2030,
    w,
    label="2030 (projected)",
    color=GREEN,
    zorder=3,
)
for bars in [bars1, bars2]:
    for bar in bars:
        if bar.get_height() >= 5:
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 2,
                f"${bar.get_height():.0f}B",
                ha="center",
                fontsize=9,
                fontweight="bold",
                color=TEXT,
            )
ax.set_xticks(x)
ax.set_xticklabels(sectors)
ax.set_ylabel("Market Size (USD Billions)")
ax.set_title("Robotics Market by Sector — 2025 vs 2030", fontsize=15, fontweight="bold", pad=15)
ax.legend(loc="upper left", framealpha=0.3, edgecolor=GRID)
save(fig, f"{P}-05-robotics-sectors")

# ── 6: Gen X allocation recommendation ──
print("6: Gen X allocation")
fig, ax = plt.subplots(figsize=(10, 6))
sectors2 = [
    "Healthcare &\nBiotech",
    "AI Infrastructure",
    "Dividend &\nIncome",
    "Real Estate\n(REITs)",
    "Bonds &\nTIPS",
    "Cash &\nShort-Term",
]
allocs = [20, 15, 25, 15, 20, 5]
colors6 = [RED, PURPLE, BLUE, CYAN, AMBER, GRAY]
wedges, texts, autotexts = ax.pie(
    allocs,
    labels=sectors2,
    colors=colors6,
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
    "Gen X Retirement Portfolio — AI-Adjusted Allocation",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, f"{P}-06-genx-allocation")

print("\nAll charts generated.")
