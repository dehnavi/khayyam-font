"""Sanity-check built fonts against the Dastkhat masters.

Fails when names still carry the upstream family, shaping changes (other than the
word space), or the outlines gain kinks: on-curve points where the direction
breaks by 8-45 degrees instead of being smooth or a deliberate corner.
"""

import math
import sys
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import ARABIC_DIGIT, LATIN_FIGURES, PERSIAN_DIGIT

ROOT = Path(__file__).resolve().parent.parent
MASTERS = ROOT / "upstream" / "dastkhat" / "Dastkhat-v1.220" / "Desktop" / "Static" / "Main"
SAMPLE = "اسرار ازل را نه تو دانی و نه من، لا ۱۴۰۵ گفت‌وگوی پیش ثبت شتر بیژن ې عیسی قهوه 0123456789"


def shape(path, text):
    face = hb.Face(Path(path).read_bytes())
    font = hb.Font(face)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    return [(i.codepoint, p.x_advance, p.x_offset, p.y_offset) for i, p in zip(buf.glyph_infos, buf.glyph_positions)]


def turns(glyph):
    coords, flags = glyph.coordinates, glyph.flags
    ends = [-1, *glyph.endPtsOfContours]
    for start, end in zip(ends, ends[1:]):
        indices = list(range(start + 1, end + 1))
        for k, i in enumerate(indices):
            if not flags[i] & 1:
                continue
            a, b = coords[indices[k - 1]], coords[indices[(k + 1) % len(indices)]]
            v1 = (coords[i][0] - a[0], coords[i][1] - a[1])
            v2 = (b[0] - coords[i][0], b[1] - coords[i][1])
            if v1 == (0, 0) or v2 == (0, 0) or min(math.hypot(*v1), math.hypot(*v2)) < 12:
                continue
            yield math.degrees(abs(math.atan2(v1[0] * v2[1] - v1[1] * v2[0], v1[0] * v2[0] + v1[1] * v2[1])))


def is_figure(name: str) -> bool:
    return name.split(".")[0] in LATIN_FIGURES or bool(PERSIAN_DIGIT.match(name) or ARABIC_DIGIT.match(name))


def outline_stats(font):
    glyf, cmap = font["glyf"], font.getBestCmap()
    kinks = sharp = 0
    for codepoint, name in cmap.items():
        covered = 0x0600 <= codepoint <= 0x06FF or 0x30 <= codepoint <= 0x39
        if not covered or glyf[name].isComposite():
            continue
        for angle in turns(glyf[name]):
            kinks += 8 < angle <= 45
            sharp += angle > 45
    return kinks, sharp


def figure_report(font):
    glyf, hmtx, cmap = font["glyf"], font["hmtx"], font.getBestCmap()

    def advances(start):
        return [hmtx[cmap[codepoint]][0] for codepoint in range(start, start + 10)]

    def height(codepoint):
        glyph = glyf[cmap[codepoint]]
        glyph.recalcBounds(glyf)
        return glyph.yMax - glyph.yMin

    latin, persian, arabic = advances(0x30), advances(0x6F0), advances(0x660)
    zero_height = height(0x6F0)
    return latin, persian, arabic, zero_height


failed = False
for style in ("Regular", "Medium", "Bold"):
    built_path = ROOT / "fonts" / "ttf" / f"Khayyam-{style}.ttf"  # desktop
    upstream_path = MASTERS / f"Dastkhat-{style}.ttf"
    built, upstream = TTFont(built_path), TTFont(upstream_path)

    ignored = {built.getGlyphID(name) for name in built.getGlyphOrder() if is_figure(name)}
    ignored.add(built.getGlyphID(built.getBestCmap()[0x20]))
    strip = lambda run: [(g, 0 if g in ignored else adv, x, y) for g, adv, x, y in run]
    same_shaping = strip(shape(built_path, SAMPLE)) == strip(shape(upstream_path, SAMPLE))
    latin, persian, arabic, zero_height = figure_report(built)
    upstream_zero = figure_report(upstream)[3]
    figures_ok = (
        len(set(latin)) == 1
        and len(set(persian)) == 1
        and len(set(arabic)) == 1
        and abs(zero_height - upstream_zero) < 24
    )

    names = {r.nameID: r.toUnicode() for r in built["name"].names if r.langID == 0x409}
    stale = [r.nameID for r in built["name"].names if "Dastkhat" in r.toUnicode() and r.nameID != 0]
    kinks, sharp = outline_stats(built)
    base_kinks, base_sharp = outline_stats(upstream)
    stem = f"Khayyam-{style}"
    formats = {
        "ttf": (ROOT / "fonts" / "ttf" / f"{stem}.ttf", None),
        "otf": (ROOT / "fonts" / "otf" / f"{stem}.otf", None),
        "woff": (ROOT / "Webfonts" / "fonts" / f"{stem}.woff", "woff"),
        "woff2": (ROOT / "Webfonts" / "fonts" / f"{stem}.woff2", "woff2"),
    }
    format_ok = True
    for label, (path, flavor) in formats.items():
        opened = TTFont(path)
        if opened.flavor != flavor:
            format_ok = False
        if label == "otf" and "glyf" not in opened:
            format_ok = False

    print(
        f"{style:8} {names[1]} / {names[2]} | shaping same: {same_shaping} | stale names: {stale or 'none'} | "
        f"kinks {base_kinks} -> {kinks} | sharp corners {base_sharp} -> {sharp} | "
        f"digits L{latin[0]} P{persian[0]} A{arabic[0]} zero {zero_height}~{upstream_zero} | "
        f"formats ttf/otf/woff/woff2: {format_ok}"
    )
    failed |= not same_shaping or bool(stale) or kinks > base_kinks or not figures_ok or not format_ok

sys.exit(1 if failed else 0)
