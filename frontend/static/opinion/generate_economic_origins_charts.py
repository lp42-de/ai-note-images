#!/usr/bin/env python3
"""Generate second-pass pair-style covers for The Economic Origins of War."""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

OUT = os.path.join(os.path.dirname(__file__), "img")
PREFIX = "economic-origins-of-war"
W, H = 1600, 900

BG = "#0b1020"
PANEL = "#121a2f"
PANEL_2 = "#18223c"
TEXT = "#edf2f7"
MUTED = "#94a3b8"
FAINT = "#5b6b86"
RED = "#ef4444"
AMBER = "#f59e0b"
GREEN = "#22c55e"
BLUE = "#3b82f6"
PURPLE = "#8b5cf6"
CYAN = "#06b6d4"
GOLD = "#fbbf24"


def font(size, bold=False):
    candidates = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
        if bold
        else "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial Bold.ttf" if bold else "/Library/Fonts/Arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


TITLE = font(62, True)
SUB = font(24, False)
H2 = font(34, True)
H3 = font(26, True)
BODY = font(22, False)
NUM = font(68, True)
BADGE = font(22, True)
SMALL = font(18, False)


def new_canvas():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, H), fill=BG)
    for y in range(0, H, 80):
        draw.line((0, y, W, y), fill="#10192d", width=1)
    for x in range(0, W, 80):
        draw.line((x, 0, x, H), fill="#0f182b", width=1)
    return img, draw


def save(img, name):
    path = os.path.join(OUT, f"{name}.webp")
    img.save(path, "WEBP", quality=92)
    print(f"  {path}")


def title(draw, headline, subline):
    draw.text((70, 52), headline, font=TITLE, fill=TEXT)
    draw.text((70, 128), subline, font=SUB, fill=MUTED)


def badge(draw, x, y, text, fill):
    w = max(110, int(draw.textbbox((0, 0), text, font=BADGE)[2] + 34))
    draw.rounded_rectangle((x, y, x + w, y + 42), radius=16, fill=fill)
    draw.text((x + 18, y + 8), text, font=BADGE, fill="white")
    return w


def wrap(draw, box, content, fnt=BODY, fill=MUTED, line_gap=8):
    x, y, w, h = box
    width = max(12, int(w / max(10, fnt.size * 0.53)))
    lines = []
    for piece in content.split("\n"):
        lines.extend(textwrap.wrap(piece, width=width) or [""])
    yy = y
    for line in lines:
        draw.text((x, yy), line, font=fnt, fill=fill)
        yy += fnt.size + line_gap
        if yy > y + h:
            break


def rounded_panel(draw, xy, fill=PANEL, outline="#24304a", radius=28, width=3):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def split_pair(
    draw,
    left_title,
    left_body,
    right_title,
    right_body,
    left_color,
    right_color,
    footer=None,
):
    left = (70, 205, 770, 735)
    right = (830, 205, 1530, 735)
    rounded_panel(draw, left, fill="#111827", outline=left_color)
    rounded_panel(draw, right, fill="#111827", outline=right_color)
    draw.rectangle((770, 265, 830, 675), fill="#0f172a")
    draw.text((800, 445), "VS", font=NUM, fill=TEXT, anchor="mm")
    draw.text((110, 248), left_title, font=H2, fill=left_color)
    draw.text((870, 248), right_title, font=H2, fill=right_color)
    wrap(draw, (110, 310, 620, 320), left_body)
    wrap(draw, (870, 310, 620, 320), right_body)
    if footer:
        rounded_panel(
            draw,
            (260, 760, 1340, 850),
            fill="#0f172a",
            outline="#334155",
            radius=24,
            width=2,
        )
        draw.text((800, 805), footer, font=H3, fill=TEXT, anchor="mm")


def arrow(draw, p1, p2, color=TEXT, width=6):
    draw.line((p1, p2), fill=color, width=width)
    x1, y1 = p1
    x2, y2 = p2
    if abs(x2 - x1) >= abs(y2 - y1):
        if x2 >= x1:
            pts = [(x2, y2), (x2 - 18, y2 - 10), (x2 - 18, y2 + 10)]
        else:
            pts = [(x2, y2), (x2 + 18, y2 - 10), (x2 + 18, y2 + 10)]
    else:
        if y2 >= y1:
            pts = [(x2, y2), (x2 - 10, y2 - 18), (x2 + 10, y2 - 18)]
        else:
            pts = [(x2, y2), (x2 - 10, y2 + 18), (x2 + 10, y2 + 18)]
    draw.polygon(pts, fill=color)


def stat_tile(draw, x, y, w, h, num, label, color):
    rounded_panel(draw, (x, y, x + w, y + h), fill=PANEL_2, outline=color, radius=24)
    draw.text((x + 28, y + 18), num, font=NUM, fill=color)
    wrap(draw, (x + 28, y + 102, w - 56, h - 118), label, fnt=BODY, fill=TEXT)


def axis_card(draw, x, y, w, h, title_text, ticks, tick_colors, subtitle=None):
    rounded_panel(draw, (x, y, x + w, y + h), fill="#101827", outline="#334155", radius=28)
    draw.text((x + 28, y + 18), title_text, font=H2, fill=TEXT)
    if subtitle:
        draw.text((x + 28, y + 56), subtitle, font=SMALL, fill=MUTED)
    line_y = y + h - 70
    draw.line((x + 40, line_y, x + w - 40, line_y), fill=FAINT, width=4)
    n = len(ticks)
    for i, tick in enumerate(ticks):
        px = x + 50 + i * ((w - 100) / max(1, n - 1))
        color = tick_colors[i]
        draw.ellipse((px - 12, line_y - 12, px + 12, line_y + 12), fill=color)
        draw.text((px, line_y - 34), tick, font=BADGE, fill=color, anchor="mm")


def circle_label(draw, cx, cy, r, fill, headline, sub):
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=fill, outline="white", width=3)
    draw.text((cx, cy - 14), headline, font=H3, fill="white", anchor="mm")
    draw.text((cx, cy + 18), sub, font=SMALL, fill="white", anchor="mm")


def soft_glow(img, box, color):
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle(box, radius=34, fill=hex_to_rgba(color, 45))
    overlay = overlay.filter(ImageFilter.GaussianBlur(18))
    img.alpha_composite(overlay)


def hex_to_rgba(color, alpha):
    color = color.lstrip("#")
    return tuple(int(color[i : i + 2], 16) for i in (0, 2, 4)) + (alpha,)


def render():
    os.makedirs(OUT, exist_ok=True)

    img, draw = new_canvas()
    title(
        draw,
        "The Economic Origins of War",
        "Not every war is about economics. Most mass-mobilized wars are impossible without it.",
    )
    w1 = badge(draw, 70, 170, "LAND", GREEN)
    w2 = badge(draw, 70 + w1 + 18, 170, "TRADE", BLUE)
    badge(draw, 70 + w1 + w2 + 36, 170, "FOOD", AMBER)
    split_pair(
        draw,
        "The Story People Hear",
        "faith\nhonor\nrevenge\nnational destiny",
        "The Constraint States Feel",
        "debt\nscarcity\nembargo\nfiscal exhaustion",
        PURPLE,
        RED,
        "War becomes politically possible when material stress finds a moral wrapper.",
    )
    save(img, f"{PREFIX}-01-01-title")

    img, draw = new_canvas()
    title(
        draw,
        "Ideology Is the Wrapper",
        "The public language and the real balance-sheet problem are rarely the same thing.",
    )
    split_pair(
        draw,
        "Visible Layer",
        "religion\nflag\ndynasty\nhumiliation",
        "Load-Bearing Layer",
        "grain price spikes\ntrade route control\nresource insecurity\ntax base collapse",
        PURPLE,
        RED,
        "Ask what concrete resource, revenue stream, or survival bottleneck sits under the slogan.",
    )
    save(img, f"{PREFIX}-02-02-myth")

    img, draw = new_canvas()
    title(
        draw,
        "The French Revolution",
        "The rhetoric was liberty. The ignition source was bread and bankruptcy.",
    )
    stat_tile(
        draw,
        80,
        220,
        420,
        260,
        "1",
        "harvest failure pushes food prices through the ceiling",
        AMBER,
    )
    stat_tile(
        draw,
        590,
        220,
        420,
        260,
        "2",
        "fiscal crisis destroys regime credibility",
        PURPLE,
    )
    stat_tile(draw, 1100, 220, 420, 260, "3", "mass mobilization becomes thinkable", BLUE)
    arrow(draw, (500, 350), (590, 350), AMBER)
    arrow(draw, (1010, 350), (1100, 350), PURPLE)
    rounded_panel(draw, (250, 600, 1350, 820), fill="#111827", outline=RED, radius=26)
    draw.text(
        (800, 654),
        "Hunger moved first. Philosophy organized what hunger had already destabilized.",
        font=H2,
        fill=TEXT,
        anchor="mm",
    )
    save(img, f"{PREFIX}-03-03-french")

    img, draw = new_canvas()
    title(
        draw,
        "Depression to World War",
        "Economic collapse lowered the price of radical promises.",
    )
    split_pair(
        draw,
        "Germany",
        "hyperinflation\nmass unemployment\nmiddle-class ruin\npromise: recovery through seizure",
        "Japan",
        "resource dependence\nembargo exposure\nindustrial expansion\npromise: security through expansion",
        RED,
        AMBER,
        "Different regimes, same mechanism: material desperation made militarized solutions legible.",
    )
    save(img, f"{PREFIX}-04-04-wwii")

    img, draw = new_canvas()
    title(
        draw,
        "Hundred Years’ War",
        "Dynastic theater on top, commercial incentives underneath.",
    )
    circle_label(draw, 360, 420, 125, BLUE, "WOOL", "Flanders")
    circle_label(draw, 800, 420, 125, AMBER, "WINE", "Gascony")
    circle_label(draw, 1240, 420, 125, RED, "CASH", "ransom / plunder")
    arrow(draw, (485, 420), (675, 420), BLUE)
    arrow(draw, (925, 420), (1115, 420), AMBER)
    rounded_panel(draw, (230, 670, 1370, 810), fill="#111827", outline=GOLD, radius=24)
    draw.text(
        (800, 725),
        "The noble story was inheritance. The recurring payoff was trade rent plus loot.",
        font=H2,
        fill=TEXT,
        anchor="mm",
    )
    save(img, f"{PREFIX}-05-05-hundred")

    img, draw = new_canvas()
    title(
        draw,
        "The Crusades",
        "Theology mobilized. Land hunger and merchant upside scaled it.",
    )
    split_pair(
        draw,
        "Moral Claim",
        "holy war\npilgrimage\nsalvation",
        "Economic Coalition",
        "landless younger sons\nmerchant cities seeking route access\npeasant distress seeking exit",
        PURPLE,
        BLUE,
        "Belief mattered. It just did not finance the expedition by itself.",
    )
    save(img, f"{PREFIX}-06-06-crusades")

    img, draw = new_canvas()
    title(
        draw,
        "Viking Expansion",
        "Climate and inheritance transformed raiding from habit into system.",
    )
    axis_card(
        draw,
        90,
        230,
        620,
        500,
        "Pressure Builds",
        ["climate", "land", "heirs"],
        [CYAN, GREEN, PURPLE],
        "scarcity stack",
    )
    axis_card(
        draw,
        890,
        230,
        620,
        500,
        "Release Valve",
        ["silver", "farmland", "tribute"],
        [AMBER, GREEN, RED],
        "external payoff",
    )
    arrow(draw, (710, 480), (890, 480), TEXT, 8)
    draw.text((800, 430), "OUTWARD", font=H2, fill=TEXT, anchor="mm")
    draw.text((800, 520), "OR STARVE", font=H3, fill=RED, anchor="mm")
    save(img, f"{PREFIX}-07-07-viking")

    img, draw = new_canvas()
    title(
        draw,
        "Rome vs. Carthage",
        "A civilizational epic whose balance sheet was maritime control.",
    )
    split_pair(
        draw,
        "Rome Needed",
        "grain security\nstate revenue\nMediterranean access",
        "Carthage Controlled",
        "shipping lanes\ncommercial networks\nSicilian wealth",
        BLUE,
        RED,
        "The center of gravity was not identity. It was who ran the economic engine of the sea.",
    )
    draw.ellipse((690, 360, 910, 580), outline=GOLD, width=6)
    draw.text((800, 470), "SICILY", font=H2, fill=GOLD, anchor="mm")
    save(img, f"{PREFIX}-08-08-rome")

    img, draw = new_canvas()
    title(
        draw,
        "Fall of the Han",
        "Land concentration wrecked the tax base before warlords fought over grain.",
    )
    stat_tile(
        draw,
        110,
        250,
        400,
        230,
        "A",
        "elite estates absorb land and dodge taxes",
        PURPLE,
    )
    stat_tile(draw, 600, 250, 400, 230, "B", "peasants lose subsistence and revolt", RED)
    stat_tile(draw, 1090, 250, 400, 230, "C", "armies compete for taxable farmland", GOLD)
    arrow(draw, (510, 365), (600, 365), PURPLE)
    arrow(draw, (1000, 365), (1090, 365), RED)
    rounded_panel(draw, (200, 590, 1400, 810), fill="#111827", outline=BLUE, radius=26)
    draw.text(
        (800, 646),
        "Whoever controlled the grain basket controlled the empire.",
        font=NUM,
        fill=TEXT,
        anchor="mm",
    )
    save(img, f"{PREFIX}-09-09-han")

    img, draw = new_canvas()
    title(
        draw,
        "Mongol Expansion",
        "Steppe ecology failed first. Empire was the adaptation.",
    )
    split_pair(
        draw,
        "Before Expansion",
        "colder grass cycle\nherd stress\nnomadic economy under strain",
        "After Consolidation",
        "tribute extraction\nroute control\nagricultural surplus seizure",
        CYAN,
        RED,
        "The conquest machine was not random aggression. It was a response to ecological compression.",
    )
    save(img, f"{PREFIX}-10-10-mongol")

    img, draw = new_canvas()
    title(
        draw,
        "Nationalism as Economic Wrapper",
        "Identity flares hardest when distribution battles need a cleaner story.",
    )
    split_pair(
        draw,
        "What People Feel",
        "humiliation\ndisplacement\nstatus loss\nbetrayal",
        "What Often Precedes It",
        "wage compression\ntax extraction\nindustrial decline\nmarket exclusion",
        PURPLE,
        RED,
        "Nationalism often supplies the emotional language for a materially rooted grievance.",
    )
    save(img, f"{PREFIX}-11-11-nationalism")

    img, draw = new_canvas()
    title(
        draw,
        "Existential Threats Are Usually Material",
        "The slogan is survival. The threatened object is usually a system.",
    )
    circle_label(draw, 320, 470, 120, RED, "FUEL", "embargo")
    circle_label(draw, 640, 470, 120, AMBER, "FOOD", "blockade")
    circle_label(draw, 960, 470, 120, PURPLE, "FINANCE", "currency")
    circle_label(draw, 1280, 470, 120, BLUE, "WAR", "break constraint")
    arrow(draw, (440, 470), (520, 470), RED)
    arrow(draw, (760, 470), (840, 470), AMBER)
    arrow(draw, (1080, 470), (1160, 470), PURPLE)
    rounded_panel(draw, (220, 700, 1380, 820), fill="#111827", outline="#334155", radius=24)
    draw.text(
        (800, 752),
        "The right question is not “who feels insulted?” but “what stops working if they do nothing?”",
        font=H3,
        fill=TEXT,
        anchor="mm",
    )
    save(img, f"{PREFIX}-12-12-threats")

    img, draw = new_canvas()
    title(
        draw,
        "Pressure vs. Crisis",
        "Wars can arrive through accumulation or through sudden breakage.",
    )
    split_pair(
        draw,
        "Slow Pressure",
        "population > food\nmarket saturation\nelite extraction\necological drift",
        "Fast Crisis",
        "default\nharvest failure\nembargo\ncurrency collapse",
        BLUE,
        RED,
        "Both routes end at the same place: violence starts to look cheaper than constraint.",
    )
    save(img, f"{PREFIX}-13-13-crisis")

    img, draw = new_canvas()
    title(draw, "The Business of War", "Different centuries, same recurring engine.")
    circle_label(draw, 800, 450, 138, "#0f172a", "WAR", "state violence")
    nodes = [
        (800, 180, RED, "scarcity"),
        (1140, 320, BLUE, "trade"),
        (1140, 590, GREEN, "land"),
        (800, 730, AMBER, "food"),
        (460, 590, PURPLE, "fiscal crisis"),
        (460, 320, CYAN, "elite rents"),
    ]
    for cx, cy, color, label in nodes:
        circle_label(draw, cx, cy, 82, color, label.upper(), "")
        arrow(draw, (cx, cy), (800, 450), color, 5)
    rounded_panel(draw, (260, 780, 1340, 860), fill="#111827", outline=GOLD, radius=24)
    draw.text(
        (800, 820),
        "Ideology explains why people march. Economics explains why states insist.",
        font=H2,
        fill=TEXT,
        anchor="mm",
    )
    save(img, f"{PREFIX}-14-14-summary")

    print("Done.")


if __name__ == "__main__":
    render()
