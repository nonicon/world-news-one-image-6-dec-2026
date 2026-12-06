#!/usr/bin/env python3
"""Render entry.png: a 1024x1024 newspaper front page for 6 December 2026.

Local-only build step (uses Pillow). The shipped entry program, main.py, is
standard-library only and copies the pre-rendered entry.png bytes, because
the grading environment has no third-party packages. All artwork is drawn
in code; no photographs or external assets are used. Output is
deterministic: identical bytes on every run.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 241, 227)
INK = (20, 20, 20)
RED = (139, 26, 26)
GREY = (70, 66, 60)
RULE = (120, 112, 98)
PANEL = (238, 229, 208)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, y, text, fnt, fill, tracking=0):
    if tracking:
        widths = [draw.textlength(ch, font=fnt) for ch in text]
        total = sum(widths) + tracking * (len(text) - 1)
        x = (W - total) / 2
        for ch, w in zip(text, widths):
            draw.text((x, y), ch, font=fnt, fill=fill)
            x += w + tracking
    else:
        w = draw.textlength(text, font=fnt)
        draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)


# --- flat pictograms, drawn with simple shapes inside a box (x, y, w, h) ---

def pic_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 205, 170))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.35),
               (x + w * 0.55, y + h)], fill=(122, 94, 64))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.72, y + h * 0.25),
               (x + w, y + h)], fill=(94, 70, 46))
    d.ellipse([x + w * 0.78, y + h * 0.08, x + w * 0.92, y + h * 0.08 + w * 0.14],
              fill=(212, 160, 32))
    d.text((x + w * 0.8, y + h * 0.1), "Au", font=font(SANS_B, 20), fill=INK)
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.52, y + h * 0.68),
               (x + w * 0.62, y + h)], fill=(40, 32, 24))


def pic_columns(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 220, 228))
    d.polygon([(x + w * 0.08, y + h * 0.3), (x + w * 0.5, y + h * 0.08),
               (x + w * 0.92, y + h * 0.3)], fill=(90, 100, 118))
    for i in range(4):
        cx = x + w * (0.16 + i * 0.2)
        d.rectangle([cx, y + h * 0.36, cx + w * 0.09, y + h * 0.82],
                    fill=(240, 242, 245), outline=(90, 100, 118))
    d.rectangle([x + w * 0.08, y + h * 0.85, x + w * 0.92, y + h * 0.93],
                fill=(90, 100, 118))
    d.rectangle([x + w * 0.44, y + h * 0.14, x + w * 0.56, y + h * 0.26],
                fill=RED)


def pic_tunnel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 58, 62))
    d.pieslice([x + w * 0.15, y + h * 0.1, x + w * 0.85, y + h * 1.15],
               180, 360, fill=(20, 18, 18))
    d.rectangle([x + w * 0.15, y + h * 0.62, x + w * 0.85, y + h], fill=(20, 18, 18))
    for i, (fx, fh, col) in enumerate([(0.38, 0.42, (232, 110, 30)),
                                       (0.5, 0.55, (245, 160, 40)),
                                       (0.62, 0.38, (232, 110, 30))]):
        cx = x + w * fx
        d.polygon([(cx - w * 0.07, y + h * 0.95), (cx, y + h * (0.95 - fh)),
                   (cx + w * 0.07, y + h * 0.95)], fill=col)


def pic_missile(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 216, 190))
    for i, bh in enumerate([0.45, 0.65, 0.35, 0.55]):
        bx = x + w * (0.06 + i * 0.22)
        d.rectangle([bx, y + h * (1 - bh), bx + w * 0.16, y + h],
                    fill=(120, 110, 96))
    d.line([(x + w * 0.15, y + h * 0.75), (x + w * 0.72, y + h * 0.22)],
           fill=RED, width=5)
    d.polygon([(x + w * 0.72, y + h * 0.12), (x + w * 0.88, y + h * 0.3),
               (x + w * 0.66, y + h * 0.32)], fill=RED)


def pic_shield(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(205, 218, 232))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(240, 205, 90))
    cx, cy, r = x + w * 0.5, y + h * 0.48, w * 0.34
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PAPER, outline=INK, width=4)
    label = "600k"
    fnt = font(SANS_B, 24)
    tw = d.textlength(label, font=fnt)
    d.text((cx - tw / 2, cy - 14), label, font=fnt, fill=RED)


def pic_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 222, 230))
    d.polygon([(x + w * 0.15, y + h * 0.62), (x + w * 0.85, y + h * 0.62),
               (x + w * 0.74, y + h * 0.8), (x + w * 0.26, y + h * 0.8)],
              fill=(52, 72, 96))
    d.rectangle([x + w * 0.32, y + h * 0.42, x + w * 0.68, y + h * 0.62],
                fill=(180, 60, 50))
    d.rectangle([x + w * 0.58, y + h * 0.26, x + w * 0.68, y + h * 0.42],
                fill=(52, 72, 96))
    for row in range(2):
        yy = y + h * (0.86 + row * 0.09)
        for i in range(6):
            xx = x + w * (0.06 + i * 0.16)
            d.arc([xx, yy - 6, xx + w * 0.13, yy + 6], 0, 180,
                  fill=(52, 96, 128), width=3)


def pic_f1(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 226, 222))
    for r in range(3):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * w / 8, y + r * h * 0.09,
                             x + (c + 1) * w / 8, y + (r + 1) * h * 0.09],
                            fill=INK)
    d.polygon([(x + w * 0.08, y + h * 0.78), (x + w * 0.45, y + h * 0.6),
               (x + w * 0.62, y + h * 0.6), (x + w * 0.92, y + h * 0.78),
               (x + w * 0.92, y + h * 0.86), (x + w * 0.08, y + h * 0.86)],
              fill=(30, 60, 140))
    d.rectangle([x + w * 0.78, y + h * 0.42, x + w * 0.94, y + h * 0.52],
                fill=RED)
    for cx in (0.24, 0.76):
        r = w * 0.11
        d.ellipse([x + w * cx - r, y + h * 0.86 - r, x + w * cx + r,
                   y + h * 0.86 + r], fill=INK)
        d.ellipse([x + w * cx - r * 0.4, y + h * 0.86 - r * 0.4,
                   x + w * cx + r * 0.4, y + h * 0.86 + r * 0.4],
                  fill=(200, 200, 200))


STORIES = [
    ("UNITED STATES", "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, who killed 13 soldiers in 2009, was executed at Fort "
     "Hood, Texas - the first U.S. military firing squad since World War II.",
     pic_columns),
    ("CHINA", "Expressway tunnel fire kills 26 in Fujian",
     "A burning semi-trailer trapped vehicles in the Jikeng tunnel; most "
     "of the dead were bus passengers. Five people were detained.",
     pic_tunnel),
    ("MIDDLE EAST", "Saudi strikes Houthis; Riyadh threatened",
     "After a missile hit a Red Sea port pier, the coalition launched a "
     "'decisive response' in Yemen.",
     pic_missile),
    ("UKRAINE WAR", "MI6 chief: 600,000 Russian troops killed",
     "Blaise Metreweli put Russian casualties above 1.6 million, with "
     "50,000 killed or wounded a month, in a rare public speech in Doha.",
     pic_shield),
    ("DIPLOMACY", "UN chief floats Hormuz-for-enrichment deal",
     "Guterres said Iran could reopen the Strait of Hormuz if Washington "
     "accepts civilian uranium enrichment under inspection.",
     pic_ship),
    ("SPORT - FORMULA 1", "Hadjar takes maiden pole for Abu Dhabi finale",
     "Red Bull's Isack Hadjar topped qualifying at Yas Marina ahead of "
     "champion Kimi Antonelli for Sunday's season-ending grand prix.",
     pic_f1),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36

    centred(d, 24, "THE WORLD IN ONE PAGE", font(SERIF_B, 56), INK)
    d.line([(m, 100), (W - m, 100)], fill=INK, width=4)
    centred(d, 110, "SUNDAY, 6 DECEMBER 2026", font(SANS_B, 24), RED, tracking=4)
    d.line([(m, 148), (W - m, 148)], fill=RULE, width=1)

    # Lead story
    ly = 162
    d.text((m, ly), "LEAD STORY - PAKISTAN", font=font(SANS_B, 19), fill=RED)
    y = text_block(d, (m, ly + 28), "Eight killed in attack on Reko Diq copper-gold mine",
                   font(SERIF_B, 42), INK, 600, 46)
    text_block(d, (m, y + 8),
               "Separatist gunmen stormed Barrick Mining's camp in Balochistan, "
               "killing three foreign workers and five Pakistanis. All seven "
               "attackers were killed; over 1,000 staff were evacuated.",
               font(SERIF, 21), GREY, 600, 27)
    pic_mine(d, 672, ly + 4, 316, 196)
    d.rectangle([672, ly + 4, 988, ly + 200], outline=RULE, width=2)

    d.line([(m, 392), (W - m, 392)], fill=INK, width=2)

    # Six story cards, two columns by three rows
    col_w = (W - 2 * m - 28) // 2
    row_h = 172
    for i, (kicker, headline, standfirst, pic) in enumerate(STORIES):
        cx = m + (i % 2) * (col_w + 28)
        cy = 408 + (i // 2) * row_h
        if i % 2 == 1:
            d.line([(cx - 14, cy + 4), (cx - 14, cy + row_h - 16)],
                   fill=RULE, width=1)
        d.text((cx, cy), kicker, font=font(SANS_B, 16), fill=RED)
        y = text_block(d, (cx, cy + 24), headline, font(SERIF_B, 27),
                       INK, col_w - 118, 31)
        text_block(d, (cx, y + 4), standfirst, font(SERIF, 17),
                   GREY, col_w - 118, 21)
        pic(d, cx + col_w - 104, cy + 26, 104, 92)
        d.rectangle([cx + col_w - 104, cy + 26, cx + col_w, cy + 118],
                    outline=RULE, width=1)
        if i < 4:
            d.line([(cx, cy + row_h - 12), (cx + col_w, cy + row_h - 12)],
                   fill=RULE, width=1)

    # Bottom ticker
    ty = 936
    d.rectangle([0, ty, W, H], fill=INK)
    d.text((m, ty + 12), "ALSO TODAY", font=font(SANS_B, 17), fill=(240, 205, 90))
    text_block(d, (m, ty + 38),
               "Chelsea beat 10-man Liverpool 3-0 at Stamford Bridge  |  "
               "Bitcoin slid to about $41,000 amid encryption fears  |  "
               "Nvidia delayed its quarterly filing, citing control weaknesses",
               font(SANS, 18), (247, 241, 227), W - 2 * m, 23)

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
