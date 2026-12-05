#!/usr/bin/env python3
"""Draw the news-image-20261205 front page with Pillow (stdlib + PIL only).

One 1024x1024 newspaper front page summing up Saturday 5 December 2026:
a big dated masthead, a lead Bitcoin panel, and four smaller panels
(Bolton, Beirut, Gaza, chess) plus a footer ticker. Every story happened,
or was first reported, on 5 December 2026 in some time zone; see SOURCES.md.
Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
Run:  python3 tools/draw_frontpage.py   (writes entry.png next to main.ts)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 232)
CARD = (255, 253, 246)
INK = (22, 21, 19)
RED = (164, 31, 31)
BLUE = (29, 78, 137)
GOLD = (201, 147, 39)
GOLD_DARK = (150, 105, 20)
GREY = (90, 86, 78)
LIGHT_GREY = (210, 205, 190)
TEAL = (31, 110, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left"):
    """Draw lines of text; returns y just below the last line."""
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            w = draw.textlength(line, font=fnt)
            draw.text((x - w / 2, y), line, font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def panel(draw, x, y, w, h, accent=RED):
    """A card with a thick accent top bar and a thin ink border."""
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 8], fill=accent)


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=font(SANS_B, 17), fill=color)


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer double border -------------------------------------------------
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ------------------------------------------------------------
d.text((W / 2, 34), "T H E   W O R L D   I N   O N E   D A Y",
       font=font(SANS_B, 24), fill=GREY, anchor="mt")
rule(d, 60, 72, W - 60, INK, 2)
d.text((W / 2, 88), "SATURDAY, 5 DECEMBER 2026",
       font=font(SERIF_B, 46), fill=INK, anchor="mt")
d.text((W / 2, 148), "The day's biggest stories, from every corner of the globe",
       font=font(SERIF, 22), fill=GREY, anchor="mt")
rule(d, 60, 182, W - 60, INK, 3)
rule(d, 60, 187, W - 60, INK, 1)

# ---- lead story: BITCOIN ---------------------------------------------------
LX, LY, LW, LH = 36, 200, 952, 232
panel(d, LX, LY, LW, LH, RED)

# art: gold coin + plunging red chart, left side
AX, AY, AW = LX + 16, LY + 24, 300
d.rectangle([AX, AY, AX + AW, LY + LH - 16], fill=(243, 236, 214), outline=LIGHT_GREY, width=1)
# faint grid
for gy in range(AY + 24, LY + LH - 16, 36):
    d.line([(AX + 10, gy), (AX + AW - 10, gy)], fill=(226, 219, 198), width=1)
# falling chart line with arrowhead
pts = [(AX + 18, AY + 28), (AX + 78, AY + 52), (AX + 128, AY + 44),
       (AX + 178, AY + 96), (AX + 228, AY + 128), (AX + 278, AY + 168)]
d.line(pts, fill=RED, width=6, joint="curve")
d.polygon([(AX + 278, AY + 168), (AX + 258, AY + 158), (AX + 266, AY + 178)], fill=RED)
for (px, py) in pts[1:-1]:
    d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
# gold coin overlapping the chart's low end
cx, cy, cr = AX + 62, AY + 128, 52
d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=GOLD, outline=GOLD_DARK, width=4)
d.ellipse([cx - cr + 10, cy - cr + 10, cx + cr - 10, cy + cr - 10], outline=GOLD_DARK, width=2)
d.text((cx, cy), "B", font=font(SANS_B, 62), fill=(90, 60, 5), anchor="mm")
d.line([(cx - 12, cy - 44), (cx - 12, cy + 44)], fill=(90, 60, 5), width=5)
d.line([(cx + 12, cy - 44), (cx + 12, cy + 44)], fill=(90, 60, 5), width=5)

# text: right side
TX = LX + 348
kicker(d, TX, LY + 22, "MARKETS  •  LEAD STORY")
y = text_block(d, TX, LY + 48, ["BITCOIN FALLS BELOW", "$50,000"],
               font(SERIF_B, 40), leading=46)
subs = ["First time since August 2024.",
        "Down more than 60% from its $126,000 peak.",
        "Fears that AI could crack crypto's code drive the sell-off."]
text_block(d, TX, y + 8, subs, font(SANS, 20), fill=(52, 48, 42), leading=26)

# ---- small panels ---------------------------------------------------------
def small_panel(x, y, w, h, accent, kick, headline, subs, draw_art):
    panel(d, x, y, w, h, accent)
    ax, ay, aw = x + 14, y + 22, 148
    draw_art(ax, ay, aw, h - 36)
    tx = x + 178
    kicker(d, tx, y + 20, kick, color=accent)
    lines = wrap(d, headline, font(SERIF_B, 29), w - 196)
    yy = text_block(d, tx, y + 46, lines, font(SERIF_B, 29), leading=34)
    text_block(d, tx, yy + 6, subs, font(SANS, 18), fill=(52, 48, 42), leading=23)


def art_court(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(226, 233, 242), outline=LIGHT_GREY, width=1)
    # courthouse: pediment, columns, base
    d.polygon([(ax + 14, ay + 34), (ax + aw - 14, ay + 34), (ax + aw / 2, ay + 12)], fill=BLUE)
    d.rectangle([ax + 14, ay + 34, ax + aw - 14, ay + 42], fill=BLUE)
    for i in range(3):
        cx = ax + 30 + i * 44
        d.rectangle([cx - 8, ay + 46, cx + 8, ay + ah - 34], fill=(255, 255, 255), outline=BLUE, width=2)
    d.rectangle([ax + 14, ay + ah - 34, ax + aw - 14, ay + ah - 26], fill=BLUE)
    d.rectangle([ax + 8, ay + ah - 24, ax + aw - 8, ay + ah - 14], fill=INK)
    # gavel
    d.line([(ax + 96, ay + ah - 58), (ax + 128, ay + ah - 30)], fill=(90, 60, 5), width=7)
    d.rectangle([ax + 108, ay + ah - 66, ax + 138, ay + ah - 50], fill=(90, 60, 5))


def art_blast(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(250, 232, 204), outline=LIGHT_GREY, width=1)
    # street + buildings
    d.rectangle([ax + 10, ay + ah - 46, ax + 54, ay + ah - 10], fill=(120, 116, 108))
    d.rectangle([ax + 96, ay + ah - 58, ax + aw - 10, ay + ah - 10], fill=(96, 92, 84))
    d.rectangle([ax, ay + ah - 10, ax + aw, ay + ah], fill=(70, 66, 60))
    starburst(d, ax + aw / 2, ay + 62, 52, 26, 9, (232, 150, 40))
    starburst(d, ax + aw / 2, ay + 62, 30, 15, 9, (164, 31, 31))
    d.ellipse([ax + aw / 2 - 10, ay + 52, ax + aw / 2 + 10, ay + 72], fill=(255, 240, 180))
    # smoke puffs
    for (sx, sy, sr) in [(ax + 26, ay + 30, 12), (ax + 118, ay + 26, 14), (ax + 96, ay + 96, 10)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 146, 138))


def art_tent(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(214, 230, 236), outline=LIGHT_GREY, width=1)
    # rain
    for i in range(9):
        rx = ax + 12 + i * 15
        d.line([(rx, ay + 10), (rx - 8, ay + 46)], fill=BLUE, width=3)
    # tent
    d.polygon([(ax + 16, ay + ah - 34), (ax + aw / 2, ay + 52), (ax + aw - 16, ay + ah - 34)],
              fill=(240, 238, 228), outline=INK, width=2)
    d.polygon([(ax + aw / 2 - 16, ay + ah - 34), (ax + aw / 2, ay + 52), (ax + aw / 2 + 16, ay + ah - 34)],
              fill=(200, 196, 182), outline=INK, width=2)
    d.line([(ax + aw / 2, ay + 52), (ax + aw / 2, ay + ah - 34)], fill=INK, width=2)
    # flood water
    d.rectangle([ax, ay + ah - 34, ax + aw, ay + ah], fill=(70, 130, 160))
    d.line([(ax + 10, ay + ah - 20), (ax + 60, ay + ah - 20)], fill=(255, 255, 255), width=2)
    d.line([(ax + 84, ay + ah - 12), (ax + 134, ay + ah - 12)], fill=(255, 255, 255), width=2)


def art_chess(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(238, 232, 216), outline=LIGHT_GREY, width=1)
    s = 34
    ox, oy = ax + 6, ay + 14
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else (255, 253, 246)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=fill)
    # white king on a light square, black pawn on a dark square
    kx, ky = ox + 1 * s + s / 2, oy + 1 * s + s / 2
    d.ellipse([kx - 13, ky - 13, kx + 13, ky + 13], fill=(255, 253, 246), outline=INK, width=2)
    d.text((kx, ky - 1), "K", font=font(SERIF_B, 18), fill=INK, anchor="mm")
    px, py = ox + 2 * s + s / 2, oy + 2 * s + s / 2
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=INK, outline=INK, width=2)
    d.text((px, py - 1), "p", font=font(SERIF_B, 18), fill=(255, 253, 246), anchor="mm")
    d.text((ax + aw / 2, ay + ah - 16), "1/2 - 1/2", font=font(SANS_B, 18), fill=GREY, anchor="mb")


PW, PH = 468, 240
PY1, PY2 = 448, 704
small_panel(36, PY1, PW, PH, BLUE, "UNITED STATES", "BOLTON JAILED FOR 6 MONTHS",
            ["Ex-Trump adviser sentenced for",
             "mishandling classified notes.",
             "$2.25m fine; reports to prison",
             "by 8 February."],
            art_court)
small_panel(520, PY1, PW, PH, RED, "LEBANON", "3 SOLDIERS WOUNDED IN BEIRUT",
            ["Army patrol hit by a grenade near",
             "the airport road amid Hezbollah",
             "protests. A \u201cFriday of Rage\u201d called."],
            art_blast)
small_panel(36, PY2, PW, PH, TEAL, "GAZA", "WINTER RAINS FLOOD GAZA CAMPS",
            ["20,000 tents swamped, a child",
             "drowned, 5,000 families hit as",
             "the storm batters the Strip."],
            art_tent)
small_panel(520, PY2, PW, PH, INK, "SPORT  •  CHESS", "GUKESH DRAWS GAME 9",
            ["World Chess Championship:",
             "a 41-move draw with Sindarov,",
             "who still leads by two points."],
            art_chess)

# ---- footer ticker ---------------------------------------------------------
FY = 960
d.rectangle([36, FY, 988, FY + 44], fill=RED)
d.text((512, FY + 22), "ALSO TODAY:  UN seeks $2.8bn to fight famine in the Horn of Africa",
       font=font(SANS_B, 20), fill=(255, 253, 246), anchor="mm")

img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")
