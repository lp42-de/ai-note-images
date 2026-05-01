#!/usr/bin/env python3
"""Generate charts for The Robot Arms Race opinion piece."""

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


P = "the-robot-arms-race"

# 1: Humanoid unit cost comparison
print("1: Unit cost comparison")
fig, ax = plt.subplots(figsize=(11, 5.5))
robots = [
    "Unitree R1\n(China)",
    "Unitree G1\n(China)",
    "UBTECH S1\n(China)",
    "Fourier GR-3\n(China)",
    "Agility Digit\n(US)",
    "Tesla Optimus\n(US, est.)",
    "Figure 02\n(US, est.)",
]
costs = [5.9, 16, 40, 27.5, 250, 25, 150]
colors = [RED, RED, RED, RED, BLUE, BLUE, BLUE]
bars = ax.barh(robots, costs, color=colors, height=0.5, edgecolor="white", linewidth=0.5, zorder=3)
for bar, c in zip(bars, costs, strict=False):
    label = f"${c:.0f}K" if c >= 10 else f"${c:.1f}K"
    ax.text(
        bar.get_width() + 5,
        bar.get_y() + bar.get_height() / 2,
        label,
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
ax.set_xlim(0, 300)
ax.set_xlabel("Unit Cost (USD Thousands)")
ax.set_title("Humanoid Robot Unit Costs — China vs US", fontsize=15, fontweight="bold", pad=15)
ax.invert_yaxis()
ax.text(
    0.75,
    0.92,
    "US",
    transform=ax.transAxes,
    fontsize=12,
    color=BLUE,
    fontweight="bold",
    alpha=0.7,
)
ax.text(
    0.75,
    0.85,
    "China",
    transform=ax.transAxes,
    fontsize=12,
    color=RED,
    fontweight="bold",
    alpha=0.7,
)
save(fig, f"{P}-01-costs")

# 2: Industrial robot installations
print("2: Industrial installations")
fig, ax = plt.subplots(figsize=(10, 5.5))
countries = ["China", "Japan", "US", "South\nKorea", "Germany"]
installs = [295, 43, 40, 32, 27]
colors2 = [RED, AMBER, BLUE, AMBER, AMBER]
bars = ax.bar(
    countries,
    installs,
    color=colors2,
    width=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, installs, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 5,
        f"{v}K",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
ax.set_ylim(0, 350)
ax.set_ylabel("Industrial Robot Installations (Thousands, 2024)")
ax.set_title(
    "China Installs More Robots Than the Rest of the World Combined",
    fontsize=14,
    fontweight="bold",
    pad=15,
)
ax.text(
    0.02,
    0.85,
    "54% of\nglobal total",
    transform=ax.transAxes,
    fontsize=11,
    color=RED,
    fontweight="bold",
    alpha=0.7,
)
save(fig, f"{P}-02-installations")

# 3: Pre-LLM vs Post-LLM capabilities
print("3: Pre vs Post LLM")
fig, ax = plt.subplots(figsize=(11, 6))
caps = [
    "Task\nPlanning",
    "Novel Object\nHandling",
    "Language\nUnderstanding",
    "Cross-Task\nGeneralization",
    "Autonomous\nDecision",
]
pre = [3, 1, 0, 1, 1]
post = [8, 7, 9, 7, 6]
x = range(len(caps))
w = 0.35
bars1 = ax.bar([i - w / 2 for i in x], pre, w, label="Pre-LLM (before 2023)", color=GRAY, zorder=3)
bars2 = ax.bar(
    [i + w / 2 for i in x],
    post,
    w,
    label="Post-LLM / VLA (2024-2026)",
    color=GREEN,
    zorder=3,
)
for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            str(int(bar.get_height())),
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
ax.set_xticks(x)
ax.set_xticklabels(caps)
ax.set_ylim(0, 11)
ax.set_ylabel("Capability Score (1-10)")
ax.set_title(
    "The LLM Inflection — What Changed for Robotics",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper left", framealpha=0.3, edgecolor=GRID)
save(fig, f"{P}-03-llm-shift")

# 4: US vs China scorecard
print("4: US vs China scorecard")
fig, ax = plt.subplots(figsize=(12, 6))
dims = [
    "Hardware\nCost",
    "Production\nScale",
    "AI/Software",
    "Frontier\nModels",
    "Market\nDeployment",
    "Government\nPolicy",
    "Ecosystem\nIntegration",
]
us = [3, 4, 9, 10, 7, 4, 7]
cn = [10, 10, 6, 5, 8, 10, 9]
x = range(len(dims))
w = 0.3
bars1 = ax.bar([i - w / 2 for i in x], us, w, label="United States", color=BLUE, zorder=3)
bars2 = ax.bar([i + w / 2 for i in x], cn, w, label="China", color=RED, zorder=3)
for bars in [bars1, bars2]:
    for bar in bars:
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.2,
            str(int(bar.get_height())),
            ha="center",
            fontsize=10,
            fontweight="bold",
            color=TEXT,
        )
ax.set_xticks(x)
ax.set_xticklabels(dims)
ax.set_ylim(0, 12)
ax.set_ylabel("Score (1-10)")
ax.set_title(
    "US vs China Robotics — The Body and the Brain",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, f"{P}-04-us-china")

# 5: China robotics funding
print("5: China robotics funding")
fig, ax = plt.subplots(figsize=(10, 5.5))
sources = [
    "Robotics\nSubsidies\n(2023-25)",
    "National AI\nInvestment\nFund",
    "NDRC\nGuidance Fund\n(20yr)",
    "Shenzhen\nAI+Robot\nFund",
]
amounts = [20, 8.2, 137, 1.4]
colors5 = [RED, PURPLE, AMBER, CYAN]
bars = ax.bar(
    sources,
    amounts,
    color=colors5,
    width=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, v in zip(bars, amounts, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 3,
        f"${v}B",
        ha="center",
        fontweight="bold",
        fontsize=13,
        color=TEXT,
    )
ax.set_ylim(0, 170)
ax.set_ylabel("USD Billions")
ax.set_title("China Government Robotics & AI Funding", fontsize=15, fontweight="bold", pad=15)
save(fig, f"{P}-05-china-funding")

# 6: Portfolio allocation
print("6: Portfolio allocation")
fig, ax = plt.subplots(figsize=(10, 6))
sectors = [
    "US Picks &\nShovels",
    "KOID ETF\n(Global Humanoid)",
    "China Onshore\n(HK/A-share)",
    "US Surgical\nRobotics",
    "Supply Chain\nPlays",
]
allocs = [30, 20, 25, 15, 10]
colors6 = [BLUE, PURPLE, RED, GREEN, CYAN]
wedges, texts, autotexts = ax.pie(
    allocs,
    labels=sectors,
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
ax.set_title("The Robot Arms Race Portfolio — Allocation", fontsize=15, fontweight="bold", pad=15)
save(fig, f"{P}-06-allocation")

print("\nDone.")
