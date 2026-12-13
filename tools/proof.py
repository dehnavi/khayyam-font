"""Render Khayyam against its references.

Usage: .venv/bin/python tools/proof.py [Regular|Medium|Bold]
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "proofs"
DK = ROOT / "upstream" / "dastkhat" / "Dastkhat-v1.220" / "Desktop" / "Static" / "Main"
KASHI = ROOT / "upstream" / "kashi" / "package" / "fonts" / "Main" / "Kashi" / "TTF"

WIDTH, MARGIN = 1700, 56
INK, MUTED, RULE = (20, 24, 31), (120, 128, 140), (225, 228, 233)
DISPLAY = "سهی عون پیش بیژن"
JOINS = "ببب سهم تیغ"
TEXT = (
    "اسرار ازل را نه تو دانی و نه من، وین حرف معما نه تو خوانی و نه من. "
    "هست از پس پرده گفت‌وگوی من و تو، چون پرده برافتد نه تو مانی و نه من. "
    "نسخهٔ ۲٫۳ سامانه در ۱۴ آذر ۱۴۰۵ با ۱۲۸ بهبود منتشر شد."
)


def references(style):
    return [
        ("Dastkhat", DK / f"Dastkhat-{style}.ttf"),
        ("Dastkhat Round", DK / f"DastkhatRound-{style}.ttf"),
        ("Kashi", KASHI / f"Kashi-{style}.ttf"),
        ("Khayyam", ROOT / "fonts" / "ttf" / f"Khayyam-{style}.ttf"),  # desktop
    ]


def load(path, size):
    return ImageFont.truetype(str(path), size, layout_engine=ImageFont.Layout.RAQM)


def wrap(text, font, width):
    lines, line = [], ""
    for word in text.split(" "):
        candidate = f"{line} {word}".strip()
        if font.getlength(candidate, direction="rtl", language="fa") <= width:
            line = candidate
        else:
            lines.append(line)
            line = word
    return lines + [line]


def main():
    style = sys.argv[1] if len(sys.argv) > 1 else "Regular"
    fonts = references(style)
    label = ImageFont.truetype(str(fonts[-1][1]), 22)
    image = Image.new("RGB", (WIDTH, 4200), "white")
    draw = ImageDraw.Draw(image)
    y = 36

    def rtl(text, font, top):
        draw.text((WIDTH - MARGIN, top), text, font=font, fill=INK, anchor="ra", direction="rtl", language="fa")

    sections = [
        ("Display 120px", lambda p: [(DISPLAY, load(p, 120), 165)]),
        ("Joins 160px", lambda p: [(JOINS, load(p, 160), 220)]),
        ("Body 18px, line-height 1.9", lambda p: [(l, load(p, 18), 34) for l in wrap(TEXT, load(p, 18), 700)]),
        ("Body 14px, line-height 1.9", lambda p: [(l, load(p, 14), 27) for l in wrap(TEXT, load(p, 14), 540)]),
    ]
    for title, rows in sections:
        draw.text((MARGIN, y), f"{title} — {style}", font=label, fill=MUTED)
        y += 40
        for name, path in fonts:
            draw.text((MARGIN, y + 6), name, font=label, fill=MUTED)
            for text, font, step in rows(path):
                rtl(text, font, y)
                y += step
            y += 14
        draw.line((MARGIN, y, WIDTH - MARGIN, y), fill=RULE, width=2)
        y += 26

    OUT.mkdir(exist_ok=True)
    target = OUT / f"compare-{style}.png"
    image.crop((0, 0, WIDTH, y)).save(target)
    print(target)


if __name__ == "__main__":
    main()
