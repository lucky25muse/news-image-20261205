#!/usr/bin/env python3
"""Final front page for news-image-20261205.

Renders the world news of Saturday, 5 December 2026 as one
1024x1024 newspaper page. Every story below happened or was
first reported on 5 December 2026; sources are listed in the
repository README. The drawing is deterministic: fixed strings,
no randomness and no network, so repeated runs are identical.
Pillow is needed only here, at build time; the grader entrypoint
copies the committed PNG unchanged.
"""
import os
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
PAGE = 1024
W = PAGE * SCALE
H = PAGE * SCALE

PAPER = (246, 241, 227)
CARD = (252, 250, 243)
EDGE = (198, 190, 166)
INK = (25, 25, 36)
SOFT = (54, 54, 64)
FAINT = (128, 122, 102)
NAVY = (18, 31, 59)
NAVY_SOFT = (27, 44, 80)
GOLD = (201, 162, 39)
GOLD_PALE = (234, 207, 124)
WHITE = (250, 248, 240)
RED = (176, 48, 48)
BLUE = (42, 95, 170)
TEAL = (31, 122, 109)
GREEN = (31, 122, 77)
ORANGE = (214, 116, 32)
PURPLE = (104, 74, 160)
BROWN = (110, 88, 64)
GREY = (88, 88, 99)

FONT_DIR = "/usr/share/fonts/truetype/liberation/"
SERIF = FONT_DIR + "LiberationSerif-Bold.ttf"
SANS = FONT_DIR + "LiberationSans-Regular.ttf"
SANS_BOLD = FONT_DIR + "LiberationSans-Bold.ttf"
SANS_ITALIC = FONT_DIR + "LiberationSans-Italic.ttf"


def font(path, size):
    return ImageFont.truetype(path, size * SCALE)


canvas = Image.new("RGB", (W, H), PAPER)
pen = ImageDraw.Draw(canvas)


def box(x0, y0, x1, y1, fill=None, outline=None, width=1):
    pen.rectangle([x0 * SCALE, y0 * SCALE, x1 * SCALE, y1 * SCALE],
                  fill=fill, outline=outline, width=width * SCALE)


def stroke(x0, y0, x1, y1, fill, width=2):
    pen.line([x0 * SCALE, y0 * SCALE, x1 * SCALE, y1 * SCALE],
             fill=fill, width=width * SCALE)


def put(x, y, words, face, fill=INK, anchor="la"):
    pen.text((x * SCALE, y * SCALE), words, font=face,
             fill=fill, anchor=anchor)


def width_of(words, face):
    return pen.textlength(words, font=face) / SCALE


def wrapped(words, face, limit):
    rows = []
    current = ""
    for word in words.split():
        trial = word if not current else current + " " + word
        if width_of(trial, face) <= limit or not current:
            current = trial
        else:
            rows.append(current)
            current = word
    if current:
        rows.append(current)
    return rows


def paragraph(x, y, words, face, limit, fill=INK, gap=1.16, cap=4):
    rows = wrapped(words, face, limit)[:cap]
    step = face.size / SCALE * gap
    for index, row in enumerate(rows):
        put(x, y + index * step, row, face, fill)
    return y + len(rows) * step


def star(cx, cy, radius, fill):
    for dx, dy in ((0, -1), (1, -1), (1, 0), (1, 1),
                   (0, 1), (-1, 1), (-1, 0), (-1, -1)):
        stroke(cx, cy, cx + dx * radius * 0.75,
               cy + dy * radius * 0.75, fill, 3)
    pen.ellipse([(cx - 5) * SCALE, (cy - 5) * SCALE,
                 (cx + 5) * SCALE, (cy + 5) * SCALE], fill=fill)


# Masthead
box(0, 0, PAGE, 140, fill=NAVY)
box(0, 140, PAGE, 146, fill=GOLD)
put(512, 20, "THE WORLD TODAY", font(SERIF, 60), WHITE, "ma")
put(512, 92, "Saturday, 5 December 2026", font(SERIF, 36), GOLD_PALE, "ma")
put(34, 104, "ONE DAY", font(SANS_BOLD, 16), GOLD_PALE)
put(990, 104, "ONE PAGE", font(SANS_BOLD, 16), GOLD_PALE, "ra")

# Lead story: Fujian tunnel fire
box(24, 160, 1000, 392, fill=NAVY_SOFT)
box(24, 160, 1000, 166, fill=GOLD)
put(48, 178, "CHINA  ·  DISASTER", font(SANS_BOLD, 19), GOLD_PALE)
after_head = paragraph(48, 202, "Fujian tunnel truck fire kills 26",
                       font(SERIF, 42), 620, WHITE, gap=1.06, cap=2)
paragraph(48, after_head + 4,
          "A semi-trailer caught fire in the Jikeng Tunnel on the "
          "Shenyang-Haikou Expressway just after midnight Saturday. "
          "Most victims were on a bus behind it; 36 people were rescued.",
          font(SANS, 20), 620, (221, 225, 239), gap=1.15, cap=3)
put(48, 374, "FUJIAN — XINHUA / CCTV, SATURDAY", font(SANS_BOLD, 15), GOLD_PALE)

cx, cy = 845, 262
put(cx, cy - 96, "26 DEAD  ·  36 RESCUED", font(SANS_BOLD, 17), GOLD_PALE, "ma")
box(cx - 95, cy - 72, cx + 95, cy + 72, fill=(16, 26, 50), outline=GOLD, width=3)
pen.pieslice([(cx - 62) * SCALE, (cy - 58) * SCALE,
              (cx + 62) * SCALE, (cy + 66) * SCALE],
             180, 360, fill=(58, 66, 88), outline=GOLD_PALE, width=3 * SCALE)
box(cx - 62, cy + 4, cx + 62, cy + 66, fill=(58, 66, 88))
box(cx - 44, cy - 34, cx + 44, cy + 66, fill=(10, 14, 26))
stroke(cx - 70, cy + 66, cx - 18, cy + 30, GOLD_PALE, 3)
stroke(cx + 70, cy + 66, cx + 18, cy + 30, GOLD_PALE, 3)
for flame_x, flame_h, colour in ((cx - 26, 44, ORANGE), (cx, 58, RED),
                                 (cx + 26, 40, GOLD)):
    pen.polygon([(flame_x - 13) * SCALE, (cy + 52) * SCALE,
                 flame_x * SCALE, (cy + 52 - flame_h) * SCALE,
                 (flame_x + 13) * SCALE, (cy + 52) * SCALE], fill=colour)


# Story cards
def card(x, y, w, h, tag, colour, headline, summary, icon, dateline,
         head_size=27, body_size=18, icon_w=104, cap=3):
    box(x, y, x + w, y + h, fill=CARD, outline=EDGE)
    box(x, y, x + w, y + 6, fill=colour)
    put(x + 14, y + 13, tag, font(SANS_BOLD, 14), colour)
    icon(x + w - icon_w, y + 12)
    text_w = w - icon_w - 20
    after = paragraph(x + 14, y + 36, headline, font(SERIF, head_size),
                      text_w, INK, gap=1.07, cap=3)
    paragraph(x + 14, after + 5, summary, font(SANS, body_size),
              text_w, SOFT, gap=1.14, cap=cap)
    put(x + w - 14, y + h - 22, dateline, font(SANS_BOLD, 12), FAINT, "ra")


def icon_missile(x, y):
    stroke(x + 14, y + 84, x + 66, y + 26, RED, 5)
    pen.polygon([(x + 66) * SCALE, (y + 26) * SCALE,
                 (x + 82) * SCALE, (y + 10) * SCALE,
                 (x + 76) * SCALE, (y + 34) * SCALE], fill=RED)
    star(x + 30, y + 78, 18, ORANGE)


def icon_mine(x, y):
    pen.polygon([(x + 6) * SCALE, (y + 82) * SCALE,
                 (x + 46) * SCALE, (y + 18) * SCALE,
                 (x + 86) * SCALE, (y + 82) * SCALE], fill=BROWN)
    pen.polygon([(x + 34) * SCALE, (y + 82) * SCALE,
                 (x + 46) * SCALE, (y + 52) * SCALE,
                 (x + 58) * SCALE, (y + 82) * SCALE], fill=(30, 26, 22))


def icon_tanker(x, y):
    box(x + 8, y + 58, x + 84, y + 74, fill=NAVY_SOFT)
    pen.polygon([(x + 8) * SCALE, (y + 74) * SCALE,
                 (x + 84) * SCALE, (y + 74) * SCALE,
                 (x + 72) * SCALE, (y + 88) * SCALE,
                 (x + 20) * SCALE, (y + 88) * SCALE], fill=RED)
    box(x + 62, y + 38, x + 80, y + 58, fill=GREY)
    star(x + 34, y + 34, 20, ORANGE)
    stroke(x + 2, y + 96, x + 90, y + 96, BLUE, 3)


def icon_shield(x, y):
    middle = x + 46
    pen.polygon([(middle - 32) * SCALE, (y + 8) * SCALE,
                 (middle + 32) * SCALE, (y + 8) * SCALE,
                 (middle + 32) * SCALE, (y + 48) * SCALE,
                 middle * SCALE, (y + 84) * SCALE,
                 (middle - 32) * SCALE, (y + 48) * SCALE], fill=TEAL)
    put(middle, y + 24, "$10M", font(SANS_BOLD, 20), WHITE, "ma")


def icon_thermo(x, y):
    middle = x + 40
    box(middle - 7, y + 6, middle + 7, y + 66, fill=WHITE, outline=GREY, width=2)
    box(middle - 4, y + 22, middle + 4, y + 66, fill=RED)
    pen.ellipse([(middle - 15) * SCALE, (y + 58) * SCALE,
                 (middle + 15) * SCALE, (y + 88) * SCALE], fill=RED)
    put(x + 62, y + 18, "28°+", font(SANS_BOLD, 20), RED)


def icon_gavel(x, y):
    pen.line([(x + 18) * SCALE, (y + 62) * SCALE,
              (x + 58) * SCALE, (y + 22) * SCALE],
             fill=(110, 72, 34), width=7 * SCALE)
    box(x + 52, y + 6, x + 84, y + 24, fill=(80, 52, 26))
    box(x + 10, y + 76, x + 78, y + 84, fill=(80, 52, 26))


def icon_ballot(x, y):
    box(x + 16, y + 44, x + 76, y + 88, fill=NAVY_SOFT)
    box(x + 10, y + 38, x + 82, y + 48, fill=GOLD)
    box(x + 30, y + 8, x + 62, y + 40, fill=WHITE, outline=GREY, width=2)
    pen.ellipse([(x + 40) * SCALE, (y + 18) * SCALE,
                 (x + 52) * SCALE, (y + 30) * SCALE], fill=GREEN)


def icon_pole(x, y):
    box(x + 6, y + 30, x + 40, y + 52, fill=BLUE)
    box(x + 52, y + 30, x + 86, y + 52, fill=RED)
    pen.ellipse([(x + 32) * SCALE, (y + 34) * SCALE,
                 (x + 60) * SCALE, (y + 62) * SCALE], fill=(222, 184, 140))
    put(x + 46, y + 70, "POLE", font(SANS_BOLD, 14), INK, "ma")


card(24, 406, 476, 164, "UKRAINE  ·  WAR", RED,
     "Four killed as Russian strikes hit Kyiv and Kaniv",
     "Kyiv said 25 cruise missiles were shot down and most of "
     "123 drones neutralised Saturday.",
     icon_missile, "KYIV — REUTERS")
card(524, 406, 476, 164, "PAKISTAN  ·  MINE ATTACK", ORANGE,
     "Reko Diq rescue ends; Pakistan says 8 killed",
     "Government said Saturday night 1,000+ employees were "
     "evacuated and all 7 attackers killed.",
     icon_mine, "BALOCHISTAN — ISPR")

card(24, 582, 317, 158, "UAE  ·  ENERGY", BLUE,
     "Projectile strikes tanker off Fujairah",
     "Fire put out; all 33 Indian crew safe Saturday.",
     icon_tanker, "FUJAIRAH — REUTERS", head_size=22, body_size=16, icon_w=94, cap=2)
card(353, 582, 317, 158, "CRYPTO  ·  SECURITY", TEAL,
     "Binance launches $10m quantum shield",
     "Fund to prepare crypto for AI-driven encryption threats.",
     icon_shield, "BINANCE / REUTERS", head_size=22, body_size=16, icon_w=94, cap=2)
card(682, 582, 318, 158, "CHINA  ·  WEATHER", RED,
     "Five cities break December heat records",
     "Four passed 28°C Saturday; Shanghai hit 25.2°C.",
     icon_thermo, "CHINA WEATHER", head_size=22, body_size=16, icon_w=94, cap=2)

card(24, 752, 317, 142, "UNITED STATES  ·  ARMY", BLUE,
     "Fort Hood shooter Hasan executed by firing squad",
     "First US military execution since 1961, Saturday.",
     icon_gavel, "U.S. ARMY", head_size=21, body_size=15, icon_w=94, cap=2)
card(353, 752, 317, 142, "GAMBIA  ·  ELECTION", GREEN,
     "Gambians vote as Barrow seeks third term",
     "Seven candidates; 1.1m voters.",
     icon_ballot, "BANJUL — REUTERS", head_size=21, body_size=15, icon_w=94, cap=2)
card(682, 752, 318, 142, "SPORT  ·  FORMULA 1", PURPLE,
     "Hadjar takes maiden pole in Abu Dhabi",
     "1:23.956 Saturday; Antonelli 2nd, Verstappen 4th.",
     icon_pole, "FORMULA1.COM", head_size=21, body_size=15, icon_w=94, cap=2)

# Bottom strip
box(24, 906, 1000, 978, fill=NAVY)
strip = [
    ("GAZA  ·  FLOODS",
     "12 displacement camps flooded overnight; 4,000+ people affected."),
    ("SPORT  ·  SWIMMING",
     "Douglass 22.65 world record in Beijing; Zhang Yufei takes bronze."),
    ("SPACE  ·  SPACEX",
     "Falcon 9 launches NROL-132 spy satellites from Vandenberg Saturday."),
]
for index, (tag, body) in enumerate(strip):
    x = 42 + index * 326
    if index:
        stroke(x - 18, 918, x - 18, 966, (52, 70, 110), 2)
    put(x, 914, tag, font(SANS_BOLD, 15), GOLD_PALE)
    paragraph(x, 934, body, font(SANS, 16), 300, (228, 231, 242), gap=1.12, cap=3)

put(512, 988,
    "World news of Saturday, 5 December 2026  ·  events that "
    "happened or were first reported this day",
    font(SANS_ITALIC, 14), GREY, "ma")

final = canvas.resize((PAGE, PAGE), Image.LANCZOS)
target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
final.save(target, optimize=True)
print(target, os.path.getsize(target), "bytes")
