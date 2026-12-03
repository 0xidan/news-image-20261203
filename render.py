#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024 PNG).

All stories were reported on Thursday 3 December 2026 and verified in-session
against wire-service reporting (Reuters, AP, BBC, Al Jazeera). The picture is
drawn procedurally with PIL; every text block is measured before it is placed,
so nothing overflows its card, and every run writes byte-identical output.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 32, 46)
NAVY = (16, 34, 54)
RED = (179, 35, 42)
GOLD = (198, 148, 49)
CARD = (255, 253, 248)
RULE = (120, 110, 92)
SUB = (52, 60, 70)
CREAM = (245, 240, 228)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 36
CW = W - 2 * M


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(x, y, text, fnt, fill, max_w, leading):
    for line in wrap(text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def card(x, y, w, kicker, headline, sub, hsize, ssize, hlead, slead):
    """Draw one story card; returns its bottom y."""
    hw = w - 34
    h_lines = wrap(headline, F(SANS_B, hsize), hw)
    s_lines = wrap(sub, F(SANS, ssize), hw)
    h = 34 + len(h_lines) * hlead + 5 + len(s_lines) * slead + 10
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    d.rectangle([x, y, x + 6, y + h], fill=RED)
    d.text((x + 18, y + 10), kicker, font=F(SANS_B, 15), fill=RED)
    yy = y + 34
    for line in h_lines:
        d.text((x + 18, yy), line, font=F(SANS_B, hsize), fill=INK)
        yy += hlead
    yy += 5
    for line in s_lines:
        d.text((x + 18, yy), line, font=F(SANS, ssize), fill=SUB)
        yy += slead
    return y + h


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 138], fill=NAVY)
d.text((M, 14), "THE WORLD IN ONE DAY", font=F(SERIF_B, 46), fill=CREAM)
d.text((M, 72), "THURSDAY 3 DECEMBER 2026", font=F(SANS_B, 25), fill=GOLD)
tag = "One picture of the day's world news — every story dated 3 December 2026"
d.text((M, 106), tag, font=F(SANS, 17), fill=(214, 208, 192))
d.rectangle([0, 138, W, 144], fill=RED)

# -------------------------------------------------------------------- lead
y = card(
    M, 158, CW,
    "LEAD STORY  ·  EUROPE — WAR IN UKRAINE",
    "Russian strikes kill 25 across Ukraine; German embassy hit in Kyiv",
    "Overnight missile and drone attacks killed at least 25 people. A Kyiv "
    "shopping-centre strike killed four and damaged Germany's embassy — Berlin "
    "summoned Russia's ambassador; a Kharkiv bus-station strike killed six. "
    "(Reuters / AP / BBC)",
    hsize=31, ssize=20, hlead=38, slead=27,
)

# --------------------------------------------------------------- grid rows
col_w = (CW - 16) // 2


def grid_row(y, left, right):
    bottoms = [
        card(M, y, col_w, *left, hsize=25, ssize=17, hlead=31, slead=23),
        card(M + col_w + 16, y, col_w, *right, hsize=25, ssize=17, hlead=31, slead=23),
    ]
    return max(bottoms)


y = grid_row(
    y + 14,
    (
        "MIDDLE EAST — STRAIT OF HORMUZ",
        "Tanker hits mine in Hormuz, catches fire",
        "Iran's Revolutionary Guard said the tanker struck a mine while leaving "
        "the strait by an unauthorised route, and caught fire. (Reuters)",
    ),
    (
        "SOUTH ASIA — NEPAL FLOODS",
        "Nepal declares 4,000 missing dead",
        "People missing since August's floods were confirmed dead; the toll rose "
        "to 5,366 — among the year's deadliest climate disasters. (AP)",
    ),
)

y = grid_row(
    y + 14,
    (
        "UNITED STATES — TECH & CHIPS",
        "Nvidia chief grilled by Senate over China",
        "CEO Jensen Huang testified in public before the Senate Banking "
        "Committee as lawmakers pressed him on AI chips reaching China. (Reuters)",
    ),
    (
        "MIDDLE EAST — SAUDI ARABIA",
        "Missile debris hits Riyadh tower, 4 hurt",
        "Debris from an intercepted Houthi missile struck an office tower in "
        "the Saudi capital Riyadh, injuring four people. (Al Jazeera)",
    ),
)

# ------------------------------------------------------------------ briefs
by = y + 12
d.text((M, by), "IN BRIEF — ALSO ON THURSDAY 3 DECEMBER 2026", font=F(SANS_B, 19), fill=NAVY)
d.line([M, by + 29, W - M, by + 29], fill=RULE, width=2)
briefs = [
    "Zelensky proposes a four-party peace summit with the US, Europe and Russia.",
    "US Senate passes the Epstein Files Transparency Act II; the bill goes to President Trump.",
    "Six Israeli MPs defect to prime minister-elect Eisenkot's side in the coalition race.",
    "Norway's ruling party removes the Nobel Peace Prize committee chair in a rare shake-up.",
    "Denmark and France sign a nuclear-deterrence cooperation declaration in Paris.",
    "More than 100 people feared dead after a migrant boat sinks off Mauritania.",
]
bcol_w = (CW - 24) // 2
yy = [by + 42, by + 42]
for i, b in enumerate(briefs):
    col = i % 2
    x = M + col * (bcol_w + 24)
    d.text((x, yy[col] + 2), "▪", font=F(SANS_B, 15), fill=RED)
    yy[col] = block(x + 22, yy[col], b, F(SANS, 17), SUB, bcol_w - 22, 22) + 9
assert max(yy) <= 966, f"briefs overflow: {max(yy)}"

# ------------------------------------------------------------------ footer
d.rectangle([0, 972, W, H], fill=NAVY)
foot = "Sources: Reuters · Associated Press · BBC · Al Jazeera — as reported on Thursday 3 December 2026"
tw = d.textlength(foot, font=F(SANS, 17))
d.text(((W - tw) / 2, 990), foot, font=F(SANS, 17), fill=(226, 220, 204))

import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(OUT, optimize=True)
print("written, briefs end at", max(yy))
