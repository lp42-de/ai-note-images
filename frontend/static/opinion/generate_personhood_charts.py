#!/usr/bin/env python3
"""Generate charts for The Personhood Portfolio opinion piece."""

import matplotlib

matplotlib.use("Agg")
import os

import matplotlib.pyplot as plt
from PIL import Image

OUT = os.path.join(os.path.dirname(__file__), "img")
os.makedirs(OUT, exist_ok=True)

BG = "#1a1a2e"
CARD_BG = "#16213e"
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
        "axes.facecolor": CARD_BG,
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


# ── Chart 1: Rights Extension Timeline ──
print("1: Rights extension timeline")
fig, ax = plt.subplots(figsize=(11, 6))
entities = [
    "Corporations",
    "Enslaved\nPersons",
    "Women\n(Suffrage)",
    "Animals",
    "Nature /\nEnvironment",
    "Data\nSubjects",
    "AI / AGI\n(projected)",
]
durations = [286, 93, 128, 193, 36, 48, 20]
colors = [GRAY, GRAY, GRAY, GRAY, GREEN, BLUE, RED]
bars = ax.barh(
    entities,
    durations,
    color=colors,
    height=0.55,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, d in zip(bars, durations, strict=False):
    label = f"{d} yrs" if d != 20 else "~15-25 yrs"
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
ax.set_xlim(0, 340)
ax.set_xlabel("Years from First Advocacy to Legal Recognition")
ax.set_title("How Long Rights Take — Historical Pattern", fontsize=15, fontweight="bold", pad=15)
ax.invert_yaxis()
save(fig, "the-personhood-portfolio-01-title")

# ── Chart 2: Regulatory Speed by Jurisdiction ──
print("2: Regulatory speed")
fig, ax = plt.subplots(figsize=(11, 5.5))
jurisdictions = [
    "China\n(Gen AI rules)",
    "South Korea\n(Framework Act)",
    "EU\n(AI Act)",
    "UK\n(AV Act)",
    "US\n(Federal law)",
]
months = [9, 18, 36, 30, 0]
colors2 = [RED, BLUE, PURPLE, GREEN, GRAY]
bars = ax.barh(
    jurisdictions,
    months,
    color=colors2,
    height=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, m in zip(bars, months, strict=False):
    label = f"{m} months" if m > 0 else "None yet"
    c = TEXT if m > 0 else RED
    x = bar.get_width() + 1 if m > 0 else 1
    ax.text(
        x,
        bar.get_y() + bar.get_height() / 2,
        label,
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=c,
    )
ax.set_xlim(0, 48)
ax.set_xlabel("Months from Trigger Event to Binding Law")
ax.set_title("Speed of AI Regulation by Jurisdiction", fontsize=15, fontweight="bold", pad=15)
ax.invert_yaxis()
save(fig, "the-personhood-portfolio-02-speed")

# ── Chart 3: AI VC Funding by Region ──
print("3: AI VC funding")
fig, ax = plt.subplots(figsize=(10, 5.5))
regions = [
    "United\nStates",
    "China",
    "EU +\nUK",
    "Japan",
    "Singapore\n/ ASEAN",
    "UAE /\nSaudi",
]
funding = [90, 17.5, 13, 5, 3, 4]
colors3 = [BLUE, RED, PURPLE, AMBER, GREEN, CYAN]
bars = ax.bar(
    regions,
    funding,
    color=colors3,
    width=0.6,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
for bar, f in zip(bars, funding, strict=False):
    ax.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 1.5,
        f"${f:.0f}B" if f >= 10 else f"${f:.1f}B",
        ha="center",
        va="bottom",
        fontweight="bold",
        fontsize=12,
        color=TEXT,
    )
ax.set_ylim(0, 110)
ax.set_ylabel("Annual AI VC Funding (USD Billions, est.)")
ax.set_title("AI Venture Capital by Region (2024-2025)", fontsize=15, fontweight="bold", pad=15)
save(fig, "the-personhood-portfolio-03-funding")

# ── Chart 4: Legal System Comparison Radar (as grouped bar) ──
print("4: Legal system comparison")
fig, ax = plt.subplots(figsize=(11, 5.5))
categories = [
    "Framework\nSpeed",
    "Novel Case\nAdaptation",
    "Innovation\nTolerance",
    "Investor\nPredictability",
    "Personhood\nFlexibility",
]
civil = [9, 5, 4, 9, 6]
common = [4, 9, 8, 5, 8]
x = range(len(categories))
w = 0.35
bars1 = ax.bar(
    [i - w / 2 for i in x],
    civil,
    w,
    label="Civil Law (EU, China, Japan)",
    color=PURPLE,
    zorder=3,
)
bars2 = ax.bar(
    [i + w / 2 for i in x],
    common,
    w,
    label="Common Law (US, UK, Singapore)",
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
            va="bottom",
            fontweight="bold",
            fontsize=10,
            color=TEXT,
        )
ax.set_ylim(0, 11)
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.set_ylabel("Score (1-10)")
ax.set_title(
    "Civil Law vs Common Law — AI Governance Capabilities",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
ax.legend(loc="upper right", framealpha=0.3, edgecolor=GRID)
save(fig, "the-personhood-portfolio-04-comparison")

# ── Chart 5: Portfolio Allocation ──
print("5: Portfolio allocation")
fig, ax = plt.subplots(figsize=(10, 6))
sectors = [
    "AI Infrastructure\n(Compute/Chips)",
    "Compliance &\nGovernance",
    "Insurance &\nLiability",
    "Defense /\nSovereign AI",
    "Frontier AI &\nRobotics",
    "Legal Tech",
]
allocations = [25, 20, 15, 15, 15, 10]
colors5 = [BLUE, PURPLE, AMBER, RED, GREEN, CYAN]
wedges, texts, autotexts = ax.pie(
    allocations,
    labels=sectors,
    colors=colors5,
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
    "The Personhood Portfolio — Sector Allocation",
    fontsize=15,
    fontweight="bold",
    pad=15,
)
save(fig, "the-personhood-portfolio-05-allocation")

# ── Chart 6: Liability Cost by Jurisdiction ──
print("6: Liability cost comparison")
fig, ax = plt.subplots(figsize=(10, 5))
juris = [
    "EU\n(Strict Liability)",
    "US\n(Negligence)",
    "UK\n(Hybrid)",
    "Japan\n(Permissive)",
    "China\n(State-directed)",
    "UAE\n(Sandbox)",
]
cost_idx = [9.5, 7, 5, 3, 6, 2]
colors6 = [RED, AMBER, GREEN, BLUE, PURPLE, CYAN]
bars = ax.barh(
    juris,
    cost_idx,
    color=colors6,
    height=0.5,
    edgecolor="white",
    linewidth=0.5,
    zorder=3,
)
ax.set_xlim(0, 12)
ax.set_xlabel("Relative Liability Cost Index (Higher = More Costly)")
ax.set_title("AI/Robotics Liability Cost by Jurisdiction", fontsize=15, fontweight="bold", pad=15)
ax.invert_yaxis()
for bar, c in zip(bars, cost_idx, strict=False):
    ax.text(
        bar.get_width() + 0.3,
        bar.get_y() + bar.get_height() / 2,
        f"{c:.0f}/10",
        ha="left",
        va="center",
        fontweight="bold",
        fontsize=11,
        color=TEXT,
    )
save(fig, "the-personhood-portfolio-06-liability")

print("\nAll charts generated.")
