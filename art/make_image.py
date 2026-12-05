#!/usr/bin/env python3
"""Render art/entry.png: a one-page front page summing up the world
news of Friday, 4 December 2026 (v1 of news-image-20261205, built
2026-12-05; the Dec 6 final rebuilds with 5 December news).

Drawn at 2x with Pillow at build time, downscaled to 1024x1024.
Deterministic: fixed text, no randomness, no network, so two runs
produce byte-identical PNGs. The grader runs ../main.py, which
copies art/entry.png to the output directory unchanged.

Every story printed here happened or was first reported on
4 December 2026. Sources checked 2026-12-04/05: U.S. Bureau of
Labor Statistics November employment release (Dec 4); Reuters
(Yoon sentence cut to 23 years; Kim Jong Un return; Abby Choi
verdicts; Chinese AI IPO halt, attributed to sources; Woolworths
breach factbox); WSJ (Bitcoin below $50,000 Friday afternoon,
$48,688 at 4 p.m. ET; OpenAI $50B annualized revenue, attributed
to people familiar with the matter); CNN/WSJ (Bolton six-month
sentence, Friday); Al Jazeera via army statement (three Lebanese
soldiers wounded, confirmed Friday); Reuters (UK-France-Russia
alleged transcript dispute, transcript unverified); SwimSwam
(Coetze 22.02 world record, Dec 4 finals). Disputed figures are
worded safely: Bitcoin prints the WSJ 4 p.m. level, not a daily
percentage; the transcript's claims are never printed as fact.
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
text(512, 92, "Friday, 4 December 2026", F(SERIF_B, 36), GOLD_L, anchor="ma")
text(34, 104, "ONE DAY", F(SANS_B, 16), GOLD_L)
text(990, 104, "ONE PAGE", F(SANS_B, 16), GOLD_L, anchor="ra")

# ---------------- lead: US November jobs ----------------
rect(24, 160, 1000, 392, fill=NAVY2)
rect(24, 160, 1000, 166, fill=GOLD)
text(48, 178, "UNITED STATES  ·  ECONOMY", F(SANS_B, 19), GOLD_L)
lhy = para(48, 202, "US payrolls stall: down 6,000 in November",
     F(SERIF_B, 44), 620, WHITE, leading=1.06, max_lines=2)
para(48, lhy + 4, "The Bureau of Labor Statistics said Friday payrolls "
     "were essentially unchanged; unemployment little changed at 4.0%. "
     "September-October revised down 78,000 combined.",
     F(SANS, 20), 620, (221, 225, 239), leading=1.15, max_lines=3)
text(48, 374, "WASHINGTON — BLS, FRIDAY RELEASE", F(SANS_B, 15), GOLD_L)
# jobs chart icon, right side
cx, cy = 845, 262
rect(cx - 95, cy - 72, cx + 95, cy + 72, fill=(16, 26, 50),
     outline=GOLD, width=3)
for i, bh in enumerate([46, 58, 40, 30, 12]):
    bx = cx - 72 + i * 30
    rect(bx, cy + 52 - bh, bx + 18, cy + 52, fill=GOLD_L if i < 4 else CRIMSON)
line(cx - 82, cy + 52, cx + 82, cy + 52, GOLD, 3)
pts = [(cx - 70, cy - 34), (cx - 40, cy - 22), (cx - 10, cy - 28),
       (cx + 20, cy - 12), (cx + 62, cy + 14)]
d.line([(px * S, py * S) for px, py in pts], fill=CRIMSON, width=4 * S,
       joint="curve")
d.polygon([(cx + 62) * S, (cy + 14) * S, (cx + 46) * S, (cy + 12) * S,
           (cx + 56) * S, (cy + 26) * S], fill=CRIMSON)
text(cx, cy - 96, "-6,000  ·  4.0%", F(SANS_B, 17), GOLD_L, anchor="ma")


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


def icon_scales(x, y):
    cx = x + 46
    line(cx, y + 8, cx, y + 62, INK, 4)
    line(cx - 34, y + 16, cx + 34, y + 16, INK, 4)
    for sx in (cx - 34, cx + 34):
        line(sx, y + 16, sx - 10, y + 34, INK, 2)
        line(sx, y + 16, sx + 10, y + 34, INK, 2)
        d.pieslice([(sx - 13) * S, (y + 28) * S, (sx + 13) * S, (y + 44) * S],
                   0, 180, fill=GOLD)
    rect(cx - 20, y + 62, cx + 20, y + 70, fill=INK)


def icon_bitcoin(x, y):
    cx, cy = x + 46, y + 40
    d.ellipse([(cx - 30) * S, (cy - 30) * S, (cx + 30) * S, (cy + 30) * S],
              fill=ORANGE, outline=(150, 80, 10), width=3)
    text(cx, cy - 17, "B", F(SERIF_B, 36), WHITE, anchor="ma")
    pts = [(x + 4, y + 78), (x + 30, y + 84), (x + 52, y + 80),
           (x + 84, y + 96)]
    d.line([(px * S, py * S) for px, py in pts], fill=CRIMSON, width=4 * S,
           joint="curve")
    d.polygon([(x + 84) * S, (y + 96) * S, (x + 70) * S, (y + 94) * S,
               (x + 78) * S, (y + 106) * S], fill=CRIMSON)


def icon_gavel(x, y):
    d.line([(x + 18) * S, (y + 62) * S, (x + 58) * S, (y + 22) * S],
           fill=(110, 72, 34), width=7 * S)
    rect(x + 52, y + 6, x + 84, y + 24, fill=(80, 52, 26))
    rect(x + 10, y + 76, x + 78, y + 84, fill=(80, 52, 26))


def icon_grenade(x, y):
    cx, cy = x + 40, y + 44
    d.ellipse([(cx - 17) * S, (cy - 17) * S, (cx + 17) * S, (cy + 17) * S],
              fill=(52, 66, 48), outline=(30, 40, 28), width=3)
    rect(cx - 5, cy - 26, cx + 5, cy - 16, fill=(90, 90, 100))
    burst(x + 76, y + 22, 15, CRIMSON)


def icon_phone(x, y):
    rect(x + 26, y + 4, x + 62, y + 74, fill=NAVY2, outline=GOLD, width=3)
    text(x + 44, y + 18, "?", F(SERIF_B, 34), GOLD_L, anchor="ma")


def icon_court(x, y):
    cx = x + 44
    d.polygon([(cx - 40) * S, (y + 22) * S, cx * S, (y + 2) * S,
               (cx + 40) * S, (y + 22) * S], fill=(120, 90, 50))
    rect(cx - 40, y + 22, cx + 40, y + 28, fill=(90, 66, 36))
    for i in range(4):
        cxp = cx - 30 + i * 20
        rect(cxp, y + 32, cxp + 7, y + 66, fill=(90, 90, 100))
    rect(cx - 42, y + 66, cx + 42, y + 73, fill=(60, 60, 70))


def icon_train(x, y):
    rect(x + 8, y + 34, x + 80, y + 62, fill=(40, 40, 52))
    rect(x + 56, y + 18, x + 80, y + 34, fill=(70, 70, 84))
    for i in range(4):
        rect(x + 14 + i * 13, y + 42, x + 22 + i * 13, y + 54, fill=GOLD_L)
    for wx in (x + 20, x + 44, x + 68):
        d.ellipse([(wx - 6) * S, (y + 62) * S, (wx + 6) * S, (y + 74) * S],
                  fill=INK)
    line(x + 2, y + 76, x + 86, y + 76, GREY, 3)


def icon_ai(x, y):
    cx, cy = x + 44, y + 38
    rect(cx - 30, cy - 30, cx + 30, cy + 30, fill=NAVY2, outline=PURPLE,
         width=3)
    text(cx, cy - 13, "AI", F(SANS_B, 24), GOLD_L, anchor="ma")
    for i in range(4):
        px = cx - 21 + i * 14
        line(px, cy - 30, px, cy - 42, PURPLE, 3)
        line(px, cy + 30, px, cy + 42, PURPLE, 3)


# row 1: two large cards
card(24, 406, 476, 164, "SOUTH KOREA  ·  COURTS", CRIMSON,
     "Court cuts Yoon's term to 23 years",
     "Seoul High Court on Friday cut the former president's "
     "drone-case sentence from 30 years.",
     icon_scales, "SEOUL")
card(524, 406, 476, 164, "MARKETS  ·  CRYPTO", ORANGE,
     "Bitcoin falls below $50,000",
     "Traded at $48,688 at 4 p.m. ET Friday, its lowest since "
     "August 2024.",
     icon_bitcoin, "WALL STREET JOURNAL")

# row 2: three cards
card(24, 582, 317, 158, "UNITED STATES  ·  COURTS", BLUE,
     "Bolton gets 6 months for classified notes",
     "Sentenced Friday; $2.25m fine.",
     icon_gavel, "GREENBELT, MD", hsize=22, ssize=16, iconw=94, smax=2)
card(353, 582, 317, 158, "LEBANON  ·  UNREST", GREEN,
     "Grenade wounds 3 soldiers in Beirut",
     "Army confirmed Friday's airport-road attack amid Hezbollah "
     "protests.",
     icon_grenade, "BEIRUT", hsize=22, ssize=16, iconw=94, smax=3)
card(682, 582, 318, 158, "EUROPE  ·  DIPLOMACY", PURPLE,
     "UK, France, Russia clash on transcript",
     "London called it 'a fake'. Reuters could not verify it.",
     icon_phone, "MOSCOW / PARIS", hsize=20, ssize=16, iconw=94, smax=2)

# row 3: three cards
card(24, 752, 317, 142, "HONG KONG  ·  COURTS", TEAL,
     "Three get life for Abby Choi murder",
     "Jury convicted ex-husband, father, brother.",
     icon_court, "HONG KONG", hsize=21, ssize=15, iconw=94, smax=2)
card(353, 752, 317, 142, "NORTH KOREA  ·  DIPLOMACY", TEAL,
     "Kim Jong Un returns home from China",
     "His train crossed home at dawn Friday, KCNA said.",
     icon_train, "PYONGYANG", hsize=21, ssize=15, iconw=94, smax=2)
card(682, 752, 318, 142, "UNITED STATES  ·  AI", PURPLE,
     "WSJ: OpenAI at $50B annualized revenue",
     "Roughly flat, sources told the Journal.",
     icon_ai, "WALL STREET JOURNAL", hsize=21, ssize=15, iconw=94, smax=2)

# ---------------- bottom strip (each column at most 3 lines) ----------------
rect(24, 906, 1000, 978, fill=NAVY)
cols = [
    ("CHINA  ·  TECH", "Sources say AI firms halted Hong Kong IPO "
     "plans after Shanghai chief's downfall."),
    ("SPORT  ·  SWIMMING", "Coetze breaks the 50m backstroke world "
     "record: 22.02 in Beijing."),
    ("AUSTRALIA  ·  CYBER", "Woolworths said Friday a breach exposed "
     "about 14 million customer records."),
]
for i, (tag, body) in enumerate(cols):
    x = 42 + i * 326
    if i:
        line(x - 18, 918, x - 18, 966, (52, 70, 110), 2)
    text(x, 914, tag, F(SANS_B, 15), GOLD_L)
    para(x, 934, body, F(SANS, 16), 300, (228, 231, 242),
         leading=1.12, max_lines=3)

text(512, 988, "World news of Friday, 4 December 2026  ·  events that "
     "happened or were first reported this day",
     F(SANS_I, 14), GREY, anchor="ma")

out = img.resize((1024, 1024), Image.LANCZOS)
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
out.save(path, optimize=True)
print(path, os.path.getsize(path), "bytes")
