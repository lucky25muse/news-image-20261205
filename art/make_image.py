#!/usr/bin/env python3
"""Render art/entry.png: a one-page front page summing up the world
news of Saturday, 5 December 2026 (final of
news-image-20261205, rebuilt 2026-12-06 with full-day Dec 5 news).

Drawn at 2x with Pillow at build time, downscaled to 1024x1024.
Deterministic: fixed text, no randomness, no network, so two runs
produce byte-identical PNGs. The grader runs ../main.py, which
copies art/entry.png to the output directory unchanged.

Every story printed here happened or was first reported on
5 December 2026. Sources checked 2026-12-05: Xinhua/CCTV via Dayoo
(Fujian tunnel fire, 26 dead; southern cities' December heat
records); Reuters Dec 5 (Russian attacks kill 4 in Ukraine; tanker
struck off Fujairah, 33 crew safe; Gambians vote; Binance $10m
post-quantum programme); Pakistan government / ISPR Dec 5 night
(Reko Diq rescue ended, government says 8 killed, 1,000+ evacuated);
U.S. Army Dec 5 (Nidal Hasan executed by firing squad at Fort Hood,
pronounced dead 1:17 p.m. CST); Formula1.com Dec 5 (Hadjar maiden
pole in Abu Dhabi, 1:23.956); Al Jazeera Dec 5 (twelve Gaza
displacement camps flooded); SwimSwam Dec 5 (Douglass 22.65 world
record, Zhang Yufei Asian-record bronze); Spaceflight Now Dec 5
(SpaceX NROL-132 launch, NRO confirmed deployment).
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
PAPER = (247, 242, 228)
INK = (24, 24, 35)
NAVY = (19, 32, 60)
NAVY2 = (26, 43, 79)
GOLD = (201, 162, 39)
GOLD_L = (233, 206, 122)
WHITE = (251, 249, 241)
GREY = (88, 88, 99)
CRIMSON = (176, 48, 48)
BLUE = (42, 95, 170)
TEAL = (31, 122, 109)
GREEN = (31, 122, 77)
ORANGE = (214, 116, 32)
PURPLE = (104, 74, 160)
CARD_EDGE = (199, 191, 167)

FD = "/usr/share/fonts/truetype/liberation/"
SERIF_B = FD + "LiberationSerif-Bold.ttf"
SANS_B = FD + "LiberationSans-Bold.ttf"
SANS = FD + "LiberationSans-Regular.ttf"
SANS_I = FD + "LiberationSans-Italic.ttf"


def F(path, size):
    return ImageFont.truetype(path, size * S)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill,
                outline=outline, width=width * S)


def line(x0, y0, x1, y1, fill, width=2):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, width=width * S)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def tw(s, font):
    return d.textlength(s, font=font) / S


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, font, maxw, fill=INK, leading=1.16, max_lines=4):
    lines = wrap(s, font, maxw)[:max_lines]
    for i, ln in enumerate(lines):
        text(x, y + i * font.size / S * leading, ln, font, fill)
    return y + len(lines) * font.size / S * leading


def burst(cx, cy, r, fill):
    for dx, dy in [(0, -1), (0.7, -0.7), (1, 0), (0.7, 0.7),
                   (0, 1), (-0.7, 0.7), (-1, 0), (-0.7, -0.7)]:
        line(cx, cy, cx + dx * r, cy + dy * r, fill, 3)
    d.ellipse([(cx - 5) * S, (cy - 5) * S, (cx + 5) * S, (cy + 5) * S],
              fill=fill)


# ---------------- masthead ----------------
rect(0, 0, 1024, 140, fill=NAVY)
rect(0, 140, 1024, 146, fill=GOLD)
text(512, 20, "THE WORLD TODAY", F(SERIF_B, 60), WHITE, anchor="ma")
text(512, 92, "Saturday, 5 December 2026", F(SERIF_B, 36), GOLD_L,
     anchor="ma")
text(34, 104, "ONE DAY", F(SANS_B, 16), GOLD_L)
text(990, 104, "ONE PAGE", F(SANS_B, 16), GOLD_L, anchor="ra")

# ---------------- lead: Fujian tunnel fire ----------------
rect(24, 160, 1000, 392, fill=NAVY2)
rect(24, 160, 1000, 166, fill=GOLD)
text(48, 178, "CHINA  ·  DISASTER", F(SANS_B, 19), GOLD_L)
lhy = para(48, 202, "Fujian tunnel truck fire kills 26",
     F(SERIF_B, 42), 620, WHITE, leading=1.06, max_lines=2)
para(48, lhy + 4, "A semi-trailer caught fire in the Jikeng Tunnel "
     "on the Shenyang-Haikou Expressway just after midnight Saturday. "
     "Most victims were on a bus behind it; 36 people were rescued.",
     F(SANS, 20), 620, (221, 225, 239), leading=1.15, max_lines=3)
text(48, 374, "FUJIAN — XINHUA / CCTV, SATURDAY", F(SANS_B, 15), GOLD_L)
# tunnel icon, right side: arch, road, flames
cx, cy = 845, 262
rect(cx - 95, cy - 72, cx + 95, cy + 72, fill=(16, 26, 50),
     outline=GOLD, width=3)
d.pieslice([(cx - 62) * S, (cy - 58) * S, (cx + 62) * S, (cy + 66) * S],
           180, 360, fill=(58, 66, 88), outline=GOLD_L, width=3 * S)
rect(cx - 62, cy + 4, cx + 62, cy + 66, fill=(58, 66, 88))
rect(cx - 44, cy - 34, cx + 44, cy + 66, fill=(10, 14, 26))
line(cx - 70, cy + 66, cx - 18, cy + 30, GOLD_L, 3)
line(cx + 70, cy + 66, cx + 18, cy + 30, GOLD_L, 3)
for fx, fh, fc in [(cx - 26, 44, ORANGE), (cx, 58, CRIMSON),
                   (cx + 26, 40, GOLD)]:
    d.polygon([(fx - 13) * S, (cy + 52) * S, fx * S, (cy + 52 - fh) * S,
               (fx + 13) * S, (cy + 52) * S], fill=fc)
text(cx, cy - 96, "26 DEAD  ·  36 RESCUED", F(SANS_B, 17), GOLD_L,
     anchor="ma")


# ---------------- story cards ----------------
def card(x, y, w, h, tag, tagcolor, headline, summary, icon, dateline,
         hsize=27, ssize=18, iconw=104, smax=3):
    rect(x, y, x + w, y + h, fill=WHITE, outline=CARD_EDGE, width=1)
    rect(x, y, x + w, y + 6, fill=tagcolor)
    text(x + 14, y + 13, tag, F(SANS_B, 14), tagcolor)
    icon(x + w - iconw, y + 12)
    hy = para(x + 14, y + 36, headline, F(SERIF_B, hsize),
              w - iconw - 20, INK, leading=1.07, max_lines=3)
    para(x + 14, hy + 5, summary, F(SANS, ssize), w - iconw - 20,
         (52, 52, 62), leading=1.14, max_lines=smax)
    text(x + w - 14, y + h - 22, dateline, F(SANS_B, 12),
         (130, 124, 104), anchor="ra")


def icon_missile(x, y):
    line(x + 14, y + 84, x + 66, y + 26, CRIMSON, 5)
    d.polygon([(x + 66) * S, (y + 26) * S, (x + 82) * S, (y + 10) * S,
               (x + 76) * S, (y + 34) * S], fill=CRIMSON)
    burst(x + 30, y + 78, 14, ORANGE)


def icon_mine(x, y):
    d.polygon([(x + 6) * S, (y + 82) * S, (x + 46) * S, (y + 18) * S,
               (x + 86) * S, (y + 82) * S], fill=(110, 88, 64))
    d.polygon([(x + 34) * S, (y + 82) * S, (x + 46) * S, (y + 52) * S,
               (x + 58) * S, (y + 82) * S], fill=(30, 26, 22))


def icon_tanker(x, y):
    rect(x + 8, y + 58, x + 84, y + 74, fill=NAVY2)
    d.polygon([(x + 8) * S, (y + 74) * S, (x + 84) * S, (y + 74) * S,
               (x + 72) * S, (y + 88) * S, (x + 20) * S, (y + 88) * S],
              fill=CRIMSON)
    rect(x + 62, y + 38, x + 80, y + 58, fill=GREY)
    burst(x + 34, y + 34, 16, ORANGE)
    line(x + 2, y + 96, x + 90, y + 96, BLUE, 3)


def icon_shield(x, y):
    cx = x + 46
    d.polygon([(cx - 32) * S, (y + 8) * S, (cx + 32) * S, (y + 8) * S,
               (cx + 32) * S, (y + 48) * S, cx * S, (y + 84) * S,
               (cx - 32) * S, (y + 48) * S], fill=TEAL)
    text(cx, y + 24, "$10M", F(SANS_B, 20), WHITE, anchor="ma")


def icon_thermo(x, y):
    cx = x + 40
    rect(cx - 7, y + 6, cx + 7, y + 66, fill=WHITE, outline=GREY, width=2)
    rect(cx - 4, y + 22, cx + 4, y + 66, fill=CRIMSON)
    d.ellipse([(cx - 15) * S, (y + 58) * S, (cx + 15) * S, (y + 88) * S],
              fill=CRIMSON)
    text(x + 62, y + 18, "28°+", F(SANS_B, 20), CRIMSON)


def icon_gavel(x, y):
    d.line([(x + 18) * S, (y + 62) * S, (x + 58) * S, (y + 22) * S],
           fill=(110, 72, 34), width=7 * S)
    rect(x + 52, y + 6, x + 84, y + 24, fill=(80, 52, 26))
    rect(x + 10, y + 76, x + 78, y + 84, fill=(80, 52, 26))


def icon_ballot(x, y):
    rect(x + 16, y + 44, x + 76, y + 88, fill=NAVY2)
    rect(x + 10, y + 38, x + 82, y + 48, fill=GOLD)
    rect(x + 30, y + 8, x + 62, y + 40, fill=WHITE, outline=GREY, width=2)
    d.ellipse([(x + 40) * S, (y + 18) * S, (x + 52) * S, (y + 30) * S],
              fill=GREEN)


def icon_handshake(x, y):
    rect(x + 6, y + 30, x + 40, y + 52, fill=BLUE)
    rect(x + 52, y + 30, x + 86, y + 52, fill=CRIMSON)
    d.ellipse([(x + 32) * S, (y + 34) * S, (x + 60) * S, (y + 62) * S],
              fill=(222, 184, 140))
    text(x + 46, y + 70, "POLE", F(SANS_B, 14), INK, anchor="ma")


def icon_tent(x, y):
    d.polygon([(x + 8) * S, (y + 78) * S, (x + 46) * S, (y + 24) * S,
               (x + 84) * S, (y + 78) * S], fill=(150, 140, 110))
    d.polygon([(x + 36) * S, (y + 78) * S, (x + 46) * S, (y + 50) * S,
               (x + 56) * S, (y + 78) * S], fill=(70, 62, 48))
    for wy in (84, 94):
        pts = [(x + 4 + i * 12, y + wy + (4 if i % 2 else 0))
               for i in range(8)]
        d.line([(px * S, py * S) for px, py in pts], fill=BLUE, width=3 * S)


# row 1: two large cards
card(24, 406, 476, 164, "UKRAINE  ·  WAR", CRIMSON,
     "Four killed as Russian strikes hit Kyiv and Kaniv",
     "Kyiv said 25 cruise missiles were shot down and most of 123 "
     "drones neutralised Saturday.",
     icon_missile, "KYIV — REUTERS")
card(524, 406, 476, 164, "PAKISTAN  ·  MINE ATTACK", ORANGE,
     "Reko Diq rescue ends; Pakistan says 8 killed",
     "Government said Saturday night 1,000+ employees were "
     "evacuated and all 7 attackers killed.",
     icon_mine, "BALOCHISTAN — ISPR")

# row 2: three cards
card(24, 582, 317, 158, "UAE  ·  ENERGY", BLUE,
     "Projectile strikes tanker off Fujairah",
     "Fire put out; all 33 Indian crew safe Saturday.",
     icon_tanker, "FUJAIRAH — REUTERS", hsize=22, ssize=16, iconw=94,
     smax=2)
card(353, 582, 317, 158, "CRYPTO  ·  SECURITY", TEAL,
     "Binance launches $10m quantum shield",
     "Fund to prepare crypto for AI-driven encryption threats.",
     icon_shield, "BINANCE / REUTERS", hsize=22, ssize=16, iconw=94,
     smax=2)
card(682, 582, 318, 158, "CHINA  ·  WEATHER", CRIMSON,
     "Five cities break December heat records",
     "Four passed 28°C Saturday; Shanghai hit 25.2°C.",
     icon_thermo, "CHINA WEATHER", hsize=22, ssize=16, iconw=94,
     smax=2)

# row 3: three cards
card(24, 752, 317, 142, "UNITED STATES  ·  ARMY", BLUE,
     "Fort Hood shooter Hasan executed by firing squad",
     "First US military execution since 1961, Saturday.",
     icon_gavel, "U.S. ARMY", hsize=21, ssize=15, iconw=94, smax=2)
card(353, 752, 317, 142, "GAMBIA  ·  ELECTION", GREEN,
     "Gambians vote as Barrow seeks third term",
     "Seven candidates; 1.1m voters.",
     icon_ballot, "BANJUL — REUTERS", hsize=21, ssize=15, iconw=94,
     smax=2)
card(682, 752, 318, 142, "SPORT  ·  FORMULA 1", PURPLE,
     "Hadjar takes maiden pole in Abu Dhabi",
     "1:23.956 Saturday; Antonelli 2nd, Verstappen 4th.",
     icon_handshake, "FORMULA1.COM", hsize=21, ssize=15, iconw=94,
     smax=2)

# ---------------- bottom strip (each column at most 3 lines) ----------------
rect(24, 906, 1000, 978, fill=NAVY)
cols = [
    ("GAZA  ·  FLOODS", "12 displacement camps flooded overnight; "
     "4,000+ people affected."),
    ("SPORT  ·  SWIMMING", "Douglass 22.65 world record in Beijing; "
     "Zhang Yufei takes bronze."),
    ("SPACE  ·  SPACEX", "Falcon 9 launches NROL-132 spy satellites "
     "from Vandenberg Saturday."),
]
for i, (tag, body) in enumerate(cols):
    x = 42 + i * 326
    if i:
        line(x - 18, 918, x - 18, 966, (52, 70, 110), 2)
    text(x, 914, tag, F(SANS_B, 15), GOLD_L)
    para(x, 934, body, F(SANS, 16), 300, (228, 231, 242),
         leading=1.12, max_lines=3)

text(512, 988, "World news of Saturday, 5 December 2026  ·  events that "
     "happened or were first reported this day",
     F(SANS_I, 14), GREY, anchor="ma")

out = img.resize((1024, 1024), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(path, os.path.getsize(path), "bytes")
