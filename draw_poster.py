"""Render the Sunday 6 December 2026 world-news poster as a 1024x1024 PNG.

Everything here is drawn from scratch with Pillow: a newspaper front page
with a masthead, one lead story, four regional cards and an "also today"
strip.  Run it with no arguments; it writes entry.png next to this file.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SHEET = 1024
PAPER = (247, 243, 232)
INK = (18, 30, 54)
CRIMSON = (178, 32, 44)
GOLD = (198, 158, 74)
MUTED = (92, 96, 104)
CARD = (255, 253, 247)
RULE = (18, 30, 54)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default(size)


def wrap_text(canvas, words, font, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if canvas.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(canvas, xy, lines, font, fill, leading):
    x, y = xy
    for line in lines:
        canvas.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def rule(canvas, box, colour=RULE, width=2):
    canvas.line(box, fill=colour, width=width)


def masthead(canvas):
    canvas.rectangle([0, 0, SHEET, 148], fill=INK)
    canvas.rectangle([0, 148, SHEET, 154], fill=GOLD)
    big = load_font(SERIF, 62)
    canvas.text((512, 26), "THE WORLD TODAY", font=big, fill=PAPER, anchor="ma")
    small = load_font(SANS_BOLD, 25)
    canvas.text(
        (512, 104),
        "SUNDAY  6  DECEMBER  2026  •  ONE DAY, SIX STORIES",
        font=small,
        fill=GOLD,
        anchor="ma",
    )


def lead_story(canvas):
    top = 172
    canvas.rectangle([28, top, 996, top + 252], fill=CARD, outline=RULE, width=2)
    tag = load_font(SANS_BOLD, 22)
    canvas.rectangle([48, top + 18, 196, top + 52], fill=CRIMSON)
    canvas.text((122, top + 21), "LEAD STORY", font=tag, fill=(255, 255, 255), anchor="ma")
    head = load_font(SERIF, 44)
    canvas.text(
        (48, top + 62),
        "F-16 down over the Gulf",
        font=head,
        fill=INK,
    )
    canvas.text(
        (48, top + 118),
        "pilot saved by a drone boat",
        font=load_font(SERIF, 30),
        fill=CRIMSON,
    )
    body = load_font(SANS, 20)
    para = (
        "A US F-16 fighter went down near the Strait of Hormuz. "
        "Its pilot was picked up by a Saronic Corsair drone boat, "
        "and Washington is probing whether friendly fire "
        "brought it down."
    )
    draw_lines(
        canvas,
        (48, top + 158),
        wrap_text(canvas, para.split(), body, 620),
        body,
        INK,
        25,
    )
    # Stylised sea-and-sky panel on the right of the lead card.
    px0, py0, px1, py1 = 716, top + 18, 976, top + 234
    canvas.rectangle([px0, py0, px1, py1], fill=(173, 205, 224))
    canvas.rectangle([px0, py0 + 118, px1, py1], fill=(38, 84, 124))
    canvas.polygon(
        [(px0 + 30, py0 + 92), (px0 + 150, py0 + 52), (px0 + 190, py0 + 92)],
        fill=(40, 44, 52),
    )
    canvas.polygon(
        [(px0 + 150, py0 + 52), (px0 + 228, py0 + 88), (px0 + 196, py0 + 96)],
        fill=(40, 44, 52),
    )
    for wx in (20, 110, 190):
        canvas.arc(
            [px0 + wx, py0 + 150, px0 + wx + 52, py0 + 176],
            start=200,
            end=340,
            fill=(255, 255, 255),
            width=4,
        )
    canvas.rectangle([px0 + 96, py0 + 168, px0 + 164, py0 + 186], fill=(240, 240, 235))
    canvas.rectangle([px0 + 118, py0 + 152, px0 + 142, py0 + 170], fill=(240, 240, 235))
    canvas.text(
        (846, py1 - 30),
        "STRAIT OF HORMUZ",
        font=load_font(SANS_BOLD, 15),
        fill=(255, 255, 255),
        anchor="ma",
    )


def story_card(canvas, x, y, w, h, kicker, headline, text):
    canvas.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE, width=2)
    canvas.rectangle([x, y, x + w, y + 6], fill=CRIMSON)
    canvas.text(
        (x + 18, y + 18),
        kicker,
        font=load_font(SANS_BOLD, 17),
        fill=CRIMSON,
    )
    head_font = load_font(SERIF, 26)
    end_y = draw_lines(
        canvas,
        (x + 18, y + 46),
        wrap_text(canvas, headline.split(), head_font, w - 36),
        head_font,
        INK,
        32,
    )
    body_font = load_font(SANS, 18)
    draw_lines(
        canvas,
        (x + 18, end_y + 8),
        wrap_text(canvas, text.split(), body_font, w - 36),
        body_font,
        INK,
        25,
    )


def also_today(canvas):
    top = 872
    canvas.rectangle([28, top, 996, top + 116], fill=INK)
    canvas.text(
        (48, top + 12),
        "ALSO TODAY",
        font=load_font(SANS_BOLD, 20),
        fill=GOLD,
    )
    items = [
        "Trump defends foreign policy at the Reagan Library.",
        "Lula has a cancerous skin lesion removed.",
        "UK: 600,000+ Russian troops killed in Ukraine.",
        "Blasts aboard five oil tankers in the Gulf.",
        "Gaza flooding raises health risks.",
        "France to halve Russian tourist visas in 2027.",
    ]
    small = load_font(SANS, 15)
    col_w = 452
    for i, item in enumerate(items):
        cx = 48 + (i % 2) * 484
        cy = top + 44 + (i // 2) * 24
        canvas.text((cx, cy), "•", font=small, fill=GOLD)
        canvas.text((cx + 18, cy), item, font=small, fill=(240, 238, 230))


def build_poster():
    sheet = Image.new("RGB", (SHEET, SHEET), PAPER)
    canvas = ImageDraw.Draw(sheet)
    masthead(canvas)
    lead_story(canvas)
    story_card(
        canvas, 28, 448, 474, 200, "CHINA",
        "Tunnel fire kills 26 in Fujian",
        "A truck fire in the Jikeng tunnel in Ningde, on the "
        "Shenyang–Haikou expressway, trapped a bus. Twenty-six "
        "people were killed.",
    )
    story_card(
        canvas, 522, 448, 474, 200, "UNITED STATES",
        "Fort Hood gunman executed",
        "Nidal Hasan, the Fort Hood gunman, was executed by firing "
        "squad — the first US military execution in 65 years.",
    )
    story_card(
        canvas, 28, 664, 474, 192, "PAKISTAN",
        "Attack on Reko Diq mine",
        "Militants attacked the Reko Diq copper-gold mine; eight "
        "were killed, including an Australian and two South "
        "Africans. All the gunmen were killed.",
    )
    story_card(
        canvas, 522, 664, 474, 192, "SAUDI ARABIA",
        "Missile aimed at Riyadh stopped",
        "The Saudi-led coalition intercepted a missile aimed at "
        "Riyadh as Houthi forces threatened the capital.",
    )
    also_today(canvas)
    canvas.text(
        (512, 1000),
        "All events first reported on Sunday 6 December 2026.",
        font=load_font(SERIF_PLAIN, 15),
        fill=MUTED,
        anchor="ma",
    )
    return sheet


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    poster = build_poster()
    poster.save(here / "entry.png", format="PNG", optimize=True)
    print(f"wrote {here / 'entry.png'} ({poster.size[0]}x{poster.size[1]})")
