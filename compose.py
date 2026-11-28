#!/usr/bin/env python3
"""Draw the 27 November 2026 front page: 'The World in One Picture'.

Build-time renderer only. It draws entry.png (1024x1024, deterministic)
from the verified research brief. At grade time main.py simply copies the
pre-rendered entry.png; nothing here runs in the grader.
"""
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

FONT_DIR = "/usr/share/fonts/truetype/liberation"
W, H = 1024, 1024
MARGIN = 30

PAPER = (250, 246, 236)
INK = (17, 17, 17)
GRAY = (90, 86, 78)
RED = (176, 30, 30)
NAVY = (22, 50, 74)
SEA = (20, 48, 74)
SKY = (16, 36, 58)
GOLD = (255, 214, 23)
EU_BLUE = (0, 51, 153)
CLOUD_GRAY = (214, 222, 230)
STEEL = (120, 130, 140)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF_R = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS_R = lambda s: font("LiberationSans-Regular.ttf", s)


def wrap(text, fnt, max_w):
    """Greedy word wrap by pixel width; returns a list of lines."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if fnt.getlength(trial) <= max_w:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, line_h, align="left", width=None):
    for line in lines:
        if align == "center":
            lx = x + (width - fnt.getlength(line)) // 2
        else:
            lx = x
        draw.text((lx, y), line, font=fnt, fill=fill)
        y += line_h
    return y


def rule(draw, x0, x1, y, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def five_star(draw, cx, cy, r, fill):
    """Five-pointed star polygon centred at (cx, cy)."""
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    draw.polygon(pts, fill=fill)


def draw_ship_scene(draw, x0, y0, x1, y1):
    """Cargo ship on a dark sea under a dashed red blockade line."""
    draw.rectangle([x0, y0, x1, y1], fill=SEA)
    # moon glow
    draw.ellipse([x1 - 90, y0 + 8, x1 - 50, y0 + 48], fill=(235, 228, 200))
    # dashed red blockade line across the upper third
    ly = y0 + 18
    for sx in range(x0 + 6, x1 - 6, 16):
        draw.line([(sx, ly), (sx + 9, ly)], fill=RED, width=3)
    draw.text((x0 + 10, ly + 5), "B L O C K A D E", font=SANS_B(13), fill=(255, 120, 110))
    # waves
    for wy, amp in ((y1 - 26, 5), (y1 - 14, 4)):
        pts = []
        for px in range(x0, x1 + 1, 8):
            pts.append((px, wy + amp * math.sin(px / 34.0)))
        draw.line(pts, fill=(150, 190, 220), width=2)
    # ship hull
    hx0, hx1 = x0 + 180, x0 + 560
    hy = y1 - 30
    draw.polygon(
        [(hx0, hy - 26), (hx1, hy - 26), (hx1 - 26, hy), (hx0 + 14, hy)],
        fill=(10, 10, 12),
    )
    # container stacks
    cols = [(176, 40, 40), (70, 90, 110), (150, 60, 60)]
    cx = hx0 + 30
    for ci, (r, g, b) in enumerate(cols):
        for row in range(2 if ci != 1 else 1):
            draw.rectangle(
                [cx, hy - 26 - (row + 1) * 16, cx + 62, hy - 26 - row * 16],
                fill=(r, g, b),
                outline=(30, 30, 30),
            )
        cx += 70
    # bridge tower
    draw.rectangle([hx1 - 60, hy - 62, hx1 - 26, hy - 26], fill=(225, 225, 225))
    draw.rectangle([hx1 - 56, hy - 58, hx1 - 30, hy - 48], fill=(60, 90, 120))
    # second, distant ship
    dx0, dx1 = x1 - 220, x1 - 90
    draw.polygon(
        [(dx0, y1 - 22), (dx1, y1 - 22), (dx1 - 12, y1 - 8), (dx0 + 6, y1 - 8)],
        fill=(8, 8, 10),
    )
    draw.rectangle([dx0 + 40, y1 - 40, dx0 + 78, y1 - 22], fill=(40, 40, 44))


def draw_eu_circle(draw, x0, y0, x1, y1):
    """EU flag: blue field, ring of twelve gold stars."""
    draw.rectangle([x0, y0, x1, y1], fill=(238, 240, 244))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    r = min(x1 - x0, y1 - y0) // 2 - 6
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=EU_BLUE)
    for i in range(12):
        ang = -math.pi / 2 + i * (2 * math.pi / 12)
        sx = cx + int(0.68 * r * math.cos(ang))
        sy = cy + int(0.68 * r * math.sin(ang))
        five_star(draw, sx, sy, 6, GOLD)


def draw_drones(draw, x0, y0, x1, y1):
    """Night sky, drone silhouettes and interception bursts."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    # stars
    for sx, sy in ((x0 + 22, y0 + 12), (x0 + 90, y0 + 30), (x0 + 160, y0 + 10),
                   (x0 + 230, y0 + 26), (x0 + 280, y0 + 12)):
        draw.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(220, 220, 220))
    # interception bursts
    for bx, by in ((x0 + 70, y0 + 26), (x0 + 200, y0 + 18), (x0 + 260, y0 + 34)):
        five_star(draw, bx, by, 7, (255, 200, 60))
    # drones: small dark triangles with a red light
    for dx, dy in ((x0 + 40, y0 + 52), (x0 + 130, y0 + 44), (x0 + 210, y0 + 58),
                   (x0 + 170, y0 + 66), (x0 + 90, y0 + 70)):
        draw.polygon([(dx, dy), (dx + 16, dy + 5), (dx, dy + 10)], fill=(5, 5, 8))
        draw.ellipse([dx + 12, dy + 2, dx + 16, dy + 6], fill=RED)
    # city skyline at the bottom
    base = y1
    for bx, bw, bh in ((x0 + 8, 34, 18), (x0 + 48, 26, 26), (x0 + 80, 40, 14),
                       (x0 + 126, 30, 22), (x0 + 162, 36, 16), (x0 + 204, 28, 24),
                       (x0 + 238, 34, 15), (x0 + 278, 24, 20)):
        draw.rectangle([bx, base - bh, bx + bw, base], fill=(8, 10, 14))
        draw.rectangle([bx + 8, base - bh - 6, bx + 14, base - bh], fill=(8, 10, 14))


def draw_cloud(draw, x0, y0, x1, y1):
    """A breached cloud over server racks."""
    draw.rectangle([x0, y0, x1, y1], fill=(238, 240, 244))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 12
    draw.ellipse([cx - 78, cy - 26, cx - 8, cy + 22], fill=CLOUD_GRAY)
    draw.ellipse([cx - 30, cy - 40, cx + 52, cy + 22], fill=CLOUD_GRAY)
    draw.ellipse([cx + 18, cy - 24, cx + 82, cy + 22], fill=CLOUD_GRAY)
    draw.rectangle([cx - 78, cy, cx + 82, cy + 22], fill=CLOUD_GRAY)
    # red lightning bolt splitting the cloud
    draw.polygon(
        [(cx + 6, cy - 34), (cx - 12, cy + 8), (cx + 2, cy + 8),
         (cx - 8, cy + 40), (cx + 18, cy - 2), (cx + 4, cy - 2)],
        fill=RED,
    )
    # server racks below
    for i, rx in enumerate((x0 + 34, x0 + 128, x0 + 222)):
        draw.rectangle([rx, y1 - 26, rx + 52, y1 - 4], fill=(50, 58, 66))
        for ly in range(y1 - 22, y1 - 6, 6):
            draw.line([(rx + 5, ly), (rx + 47, ly)], fill=(90, 100, 110), width=1)
        draw.ellipse([rx + 40, y1 - 12, rx + 45, y1 - 7], fill=(255, 200, 60))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=3)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=1)

    # masthead
    title = "THE WORLD IN ONE PICTURE"
    d.text(((W - SERIF_B(56).getlength(title)) // 2, 34), title,
           font=SERIF_B(56), fill=INK)
    rule(d, MARGIN, W - MARGIN, 116)
    date = "FRIDAY 27 NOVEMBER 2026"
    d.text(((W - SANS_B(23).getlength(date)) // 2, 126), date,
           font=SANS_B(23), fill=INK)
    rule(d, MARGIN, W - MARGIN, 160, width=1)

    # hero kicker + headline
    d.text((MARGIN, 172), "IRAN BLOCKADE — DAY 16", font=SANS_B(19), fill=RED)
    d.text((MARGIN, 196), "SECOND SHIP DISABLED", font=SERIF_B(60), fill=INK)
    d.text((MARGIN, 262), "US TIGHTENS IRAN BLOCKADE", font=SERIF_B(48), fill=INK)

    # hero drawing: ship under the blockade line
    draw_ship_scene(d, MARGIN, 322, W - MARGIN, 402)

    # hero body
    hero_body = (
        "US forces disabled a second merchant ship — a Palau-flagged vessel in "
        "the Gulf of Oman — trying to breach the blockade of Iranian ports on "
        "day 16 of the standoff. Houthis hit Saudi Aramco's Jazan refinery on "
        "Thursday, killing one Nepali worker and halting some operations."
    )
    lines = wrap(hero_body, SERIF_R(23), W - 2 * MARGIN)
    draw_lines(d, lines, MARGIN, 414, SERIF_R(23), INK, 28)

    rule(d, MARGIN, W - MARGIN, 528)

    # three panels
    col_w = (W - 2 * MARGIN - 2 * 24) // 3
    panels = [
        {
            "kicker": "EUROPE",
            "head": ["NO DEAL"],
            "body": (
                "EU leaders ended their summit with no deal on the 2028–2034 "
                "budget or an extra €45bn loan for Ukraine after 12+ hours "
                "in Brussels. 24 states backed the loan for 2027; a final "
                "decision waits until December. Next try: 17–18 Dec."
            ),
            "draw": draw_eu_circle,
        },
        {
            "kicker": "UKRAINE",
            "head": ["155 DRONES"],
            "body": (
                "Russia launched 155 drones at Ukraine overnight, including "
                "83 jet-powered Shaheds; air defences downed 110. Strikes "
                "hit 27 locations; one man was killed in Zaporizhzhia. "
                "Estonia scrambled NATO jets."
            ),
            "draw": draw_drones,
        },
        {
            "kicker": "CYBER",
            "head": ["AIR FORCE CLOUD", "BREACHED"],
            "body": (
                "Hackers breached the US Air Force's Cloud One computing "
                "platform, Reuters reported. No verified figure for data "
                "taken or systems affected."
            ),
            "draw": draw_cloud,
        },
    ]
    for i, p in enumerate(panels):
        x0 = MARGIN + i * (col_w + 24)
        x1 = x0 + col_w
        p["draw"](d, x0, 540, x1, 620)
        d.text((x0, 628), p["kicker"], font=SANS_B(16), fill=RED)
        hy = 650
        for hline in p["head"]:
            d.text((x0, hy), hline, font=SERIF_B(27), fill=INK)
            hy += 32
        body_lines = wrap(p["body"], SERIF_R(18), col_w)
        draw_lines(d, body_lines, x0, 716, SERIF_R(18), INK, 21)

    rule(d, MARGIN, W - MARGIN, 850)

    # footer briefs
    d.text((MARGIN, 858), "IN BRIEF", font=SANS_B(20), fill=INK)
    credit = "Figures verified from Reuters, AP, BBC and other wire reports."
    d.text((W - MARGIN - SANS_R(13).getlength(credit), 864), credit,
           font=SANS_R(13), fill=GRAY)
    briefs = [
        "Spain votes Sunday in a snap election; conservatives lead the polls.",
        "Congo Ebola: 12,021 infections, 5,904 deaths, ministry data says.",
        "Thanksgiving storms leave hundreds of thousands without power in the eastern US.",
        "Kim Jong Un toured two nuclear-material factories, urging wider nuclear deployment.",
        "New Zealand: coalition one seat short — 65 of 130; PM Luxon seeks a deal.",
        "Kenya court convicts cult leader Paul Mackenzie over 123 more deaths.",
        "Gaza: Israeli attacks killed at least 4 Palestinians on Friday.",
        "Trump called pre-election GDP figures fake, demanding a probe after a 4.3% revision.",
        "Markets: Brent about $97.71; Dow futures +683; Shanghai +3.74%.",
    ]
    bcol_w = (W - 2 * MARGIN - 2 * 24) // 3
    for i, b in enumerate(briefs):
        bx = MARGIN + (i % 3) * (bcol_w + 24)
        by = 884 + (i // 3) * 38
        blines = wrap("•  " + b, SANS_R(15), bcol_w)
        draw_lines(d, blines, bx, by, SANS_R(15), INK, 17)

    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = build()
    img.save(out, format="PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
