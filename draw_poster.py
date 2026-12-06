#!/usr/bin/env python3
"""Draw the entry image for make.fun's 'Sum up 6 December's world news in one
image' bounty: a one-page newspaper front page for Sunday 6 December 2026.

Every headline below was first reported on 6 December 2026 (see README.md
for the sources): the F-16 down over the Strait of Hormuz, the Fujian
tunnel fire, the Fort Hood execution, the Reko Diq mine attack, the missile
aimed at Riyadh, and Trump's Reagan Library speech. Rendered with Pillow at
1024x1024, flat colours, big type: it must stay legible when the judge sees
it small.
"""
import random

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 238)
INK = (18, 30, 48)
NAVY = (16, 42, 74)
RED = (178, 34, 34)
BLUE = (28, 84, 150)
GOLD = (176, 124, 18)
GREY = (96, 92, 84)
CARD = (255, 253, 247)
LINE = (206, 199, 186)
TEAL = (0, 112, 102)
GREEN = (38, 110, 58)
PURPLE = (104, 62, 140)
SKY = (178, 210, 232)
SEA = (46, 110, 158)

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIFB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, width, fill, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    leading = leading if leading is not None else font.size + 5
    yy = y
    for line in wrap(d, text, font, width):
        d.text((x, yy), line, font=font, fill=fill)
        yy += leading
    return yy


def kicker(d, x, y, text, color, size=19):
    d.text((x, y), text, font=fnt(SANSB, size), fill=color)


def headline(d, x, y, text, size, width, color=INK):
    return text_block(d, x, y, text, fnt(SERIFB, size), width, color,
                      leading=size + 6)


def body(d, x, y, text, width, size=19):
    return text_block(d, x, y, text, fnt(SANS, size), width, INK,
                      leading=size + 5)


def hormuz_panel(d, x0, y0, x1, y1):
    """Strait of Hormuz at dusk: sea, a sinking jet's smoke trail, a small
    drone boat racing to the pilot's parachute."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun low over the strait
    d.ellipse([x1 - 84, y0 + 14, x1 - 28, y0 + 70], fill=(255, 196, 66))
    # distant tanker silhouette
    d.rectangle([x0 + 16, y0 + 96, x0 + 132, y0 + 118], fill=(90, 78, 70))
    d.rectangle([x0 + 52, y0 + 78, x0 + 76, y0 + 96], fill=(90, 78, 70))
    d.rectangle([x0 + 88, y0 + 84, x0 + 104, y0 + 96], fill=(90, 78, 70))
    # sea
    sea_y = y0 + 118
    d.rectangle([x0, sea_y, x1, y1], fill=SEA)
    rnd = random.Random(6)
    for _ in range(26):
        wx = rnd.randint(x0 + 6, x1 - 40)
        wy = rnd.randint(sea_y + 8, y1 - 14)
        d.line([wx, wy, wx + 26, wy], fill=(120, 178, 210), width=2)
    # smoke trail of the falling jet, upper left
    d.line([x0 + 30, y0 + 26, x0 + 96, y0 + 66], fill=(235, 235, 235),
           width=7)
    d.line([x0 + 96, y0 + 66, x0 + 132, y0 + 96], fill=(220, 220, 220),
           width=5)
    # jet diving, nose down
    jx, jy = x0 + 104, y0 + 72
    d.polygon([(jx, jy), (jx + 82, jy + 8), (jx + 18, jy + 24)],
              fill=(200, 205, 210), outline=INK)
    d.polygon([(jx + 28, jy - 4), (jx + 48, jy + 18), (jx + 36, jy - 8)],
              fill=(170, 175, 180), outline=INK)
    # parachute over the water
    px, py = x0 + 210, y0 + 62
    d.pieslice([px - 30, py - 26, px + 30, py + 10], 180, 360,
               fill=(255, 120, 60))
    d.line([px - 28, py + 8, px, py + 44], fill=INK, width=2)
    d.line([px + 28, py + 8, px, py + 44], fill=INK, width=2)
    d.ellipse([px - 5, py + 42, px + 5, py + 52], fill=INK)
    # drone boat on the water, heading for the pilot
    bx, by = x0 + 150, y1 - 46
    d.polygon([(bx, by), (bx + 78, by), (bx + 66, by + 16), (bx + 10, by + 16)],
              fill=(240, 240, 240), outline=INK)
    d.rectangle([bx + 30, by - 12, bx + 52, by], fill=(240, 240, 240),
                outline=INK)
    d.line([bx + 40, by - 22, bx + 40, by - 12], fill=INK, width=2)
    d.ellipse([bx + 36, by - 26, bx + 44, by - 18], fill=RED)
    d.line([bx + 78, by + 6, bx + 108, by + 2], fill=(255, 255, 255),
           width=3)
    d.rectangle([x0, y1 - 24, x1, y1], fill=INK)
    d.text((x0 + 10, y1 - 20), "STRAIT OF HORMUZ", font=fnt(SANSB, 15),
           fill=(235, 235, 235))


def story_card(d, x0, y0, w, h, kick, color, head, text):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=CARD, outline=LINE, width=2)
    kicker(d, x0 + 22, y0 + 14, kick, color)
    headline(d, x0 + 22, y0 + 42, head, 29, w - 44)
    body(d, x0 + 22, y0 + 118, text, w - 44, size=19)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 96], fill=NAVY)
d.text((36, 16), "THE WORLD IN ONE DAY", font=fnt(SERIFB, 42),
       fill=(250, 246, 238))
d.text((W - 36, 20), "make.fun daily news", font=fnt(SANS, 21),
       fill=(190, 205, 220), anchor="ra")
d.text((W - 36, 50), "one page · one day", font=fnt(SANS, 21),
       fill=(190, 205, 220), anchor="ra")
d.rectangle([0, 96, W, 103], fill=RED)
d.text((36, 118), "SUNDAY 6 DECEMBER 2026", font=fnt(SANSB, 46), fill=RED)
d.text((36, 176), "The day's world news, summed up on a single page",
       font=fnt(SANS, 23), fill=GREY)
d.line([36, 212, W - 36, 212], fill=LINE, width=2)

# ---------- lead story: F-16 over Hormuz ----------
LY = 228
d.rectangle([36, LY, W - 36, LY + 226], fill=CARD, outline=LINE, width=2)
kicker(d, 62, LY + 18, "STRAIT OF HORMUZ  ·  IRAN WAR", RED)
headline(d, 62, LY + 48, "F-16 down over Hormuz; drone boat saves pilot", 39,
         540)
body(d, 62, LY + 144,
     "A US F-16 went down near the Strait of Hormuz and its pilot was "
     "rescued by an uncrewed drone boat. Washington is probing whether "
     "friendly fire brought the jet down.", 540)
hormuz_panel(d, 636, LY + 16, W - 52, LY + 210)

# ---------- row 2: two cards ----------
RY = 470
CW = 460
story_card(d, 36, RY, CW, 196,
           "CHINA", TEAL,
           "Tunnel fire kills 26 in Fujian",
           "A truck caught fire in the Jikeng tunnel, trapping a bus behind "
           "it in thick smoke — the world's deadliest road tunnel fire in "
           "years.")
story_card(d, W - 36 - CW, RY, CW, 196,
           "UNITED STATES", BLUE,
           "Fort Hood gunman executed by firing squad",
           "Nidal Hasan, who killed 13 people in 2009, was put to death — "
           "the first US military execution in 65 years. Trump called it "
           "justice.")

# ---------- row 3: two cards ----------
RY2 = 682
story_card(d, 36, RY2, CW, 196,
           "PAKISTAN", GOLD,
           "Eight killed in attack on Reko Diq mine",
           "Militants stormed Barrick's copper-gold mine and took hostages. "
           "An Australian and two South Africans were among the eight dead.")
story_card(d, W - 36 - CW, RY2, CW, 196,
           "MIDDLE EAST", PURPLE,
           "Coalition downs missile aimed at Riyadh",
           "A Saudi-led coalition intercepted a missile bound for Riyadh as "
           "the Houthis threatened the Saudi capital, in the latest "
           "escalation around the Gulf.")

# ---------- also today strip ----------
AY = 894
d.rectangle([36, AY, W - 36, AY + 102], fill=INK)
d.text((58, AY + 10), "ALSO TODAY", font=fnt(SANSB, 20),
       fill=(255, 196, 66))
also = ("Trump defends his foreign policy in a Reagan Library speech  ·  "
        "Brazil's Lula has a cancerous skin lesion removed  ·  UK spy chief: "
        "over 600,000 Russian troops killed in Ukraine  ·  Blasts aboard five "
        "oil tankers in the Strait of Hormuz  ·  Gaza flooding raises health "
        "risks for families in tents  ·  France to halve Russian tourist "
        "visas in 2027")
yy = AY + 36
for ln in wrap(d, also, fnt(SANS, 18), W - 36 - 58 - 22):
    d.text((58, yy), ln, font=fnt(SANS, 18), fill=(250, 246, 238))
    yy += 23

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
