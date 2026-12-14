"""Build Khayyam from the Dastkhat v1.220 (OFL-1.1) static masters.

Dastkhat is itself a Vazirmatn derivative. The shapes follow Khayyam's tomb:
oblique straight ribs that meet as lozenges, drawn small enough that the letter
still reads as one soft stroke. Tuned mostly for panel UI, with the open
counters and separated dots kept for the occasional long text.

1. A short facet on clear convex corners. Most of the corner eases in a curve;
   only the middle of the facet is straight. Shallow turns and joining ends stay
   as they were.
2. Dots become soft lozenges, the tomb's own tile, sheared so neighbouring dots
   keep their gap.
3. Word space sits near a UI face rather than a book face.
4. Latin digits get the same corner facet. Persian and Arabic-Indic digits are
   tabular and centred for panels. Every digit then moves 12 units closer on
   each side. The Persian zero keeps Dastkhat's original outline size and
   shape through the facet pipeline only.

Usage: .venv/bin/python tools/build.py
"""

from __future__ import annotations

import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

from fontTools.pens.pointInsidePen import PointInsidePen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
UPSTREAM = ROOT / "upstream" / "dastkhat" / "Dastkhat-v1.220"
MASTERS = UPSTREAM / "Desktop" / "Static" / "Main"
DIST_TTF = ROOT / "fonts" / "ttf"
DIST_OTF = ROOT / "fonts" / "otf"
DIST_WEB = ROOT / "Webfonts" / "fonts"
DIST_CSS = ROOT / "Webfonts" / "khayyam.css"
SOURCES = ROOT / "sources"

VERSION = "0.313"
FAMILY_EN = "Khayyam"
FAMILY_FA = "خیام"
WEIGHTS = {"Regular": 400, "Medium": 500, "Bold": 700}
WEIGHT_FA = {"Regular": "معمولی", "Medium": "متوسط", "Bold": "ضخیم"}

COPYRIGHT = (
    "Copyright 2015 The Vazirmatn Project Authors (https://github.com/rastikerdar/vazirmatn). "
    "Copyright 2026 The Dastkhat Project Authors (https://github.com/dastyar-io/dastkhat-font). "
    "Copyright 2026 The Khayyam Project Authors."
)
LICENSE = (
    "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
    "This license is available with a FAQ at: https://openfontlicense.org"
)
LICENSE_URL = "https://openfontlicense.org"

ARABIC_PREFIXES = ("uni06", "uni07", "uni08", "uniFB", "uniFC", "uniFD", "uniFE")
ARABIC_WORDS = ("arabic", "LamAlef", "lamVabove", "toman", "rial")

FACET_CUT = 0.14         # panel-first: a short tomb rib, not a deep chamfer
FACET_LINE = 0.55
FACET_FLAT = 0.28
LATIN_FACET_LINE = 0.42  # Latin figures need a shorter straight to survive obtuse corners
LATIN_FACET_FLAT = 0.18
MIN_FLAT = 8
CORNER_MIN_TURN = 52     # Arabic letters: only clear corners
LATIN_MIN_TURN = 40
DIGIT_MIN_TURN = 46
EDGE_TOLERANCE = 3       # units; joining stroke ends at the sidebearings stay sharp

DOT_SHEAR = 0.20         # square tile leans into the tomb's lozenge
DOT_FACET = 0.34         # dots are small, so the same motif is cut deeper to read
DOT_GROW = 1.02

SPACE_SCALE = 1.04       # Kashi's panel spacing; Dastkhat's own space is the book setting

LATIN_FIGURES = {"zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"}
PERSIAN_DIGIT = re.compile(r"^uni06F[0-9](\.|$)")
ARABIC_DIGIT = re.compile(r"^uni066[0-9](\.|$)")
FIGURE_SIDE = 0.44       # tabular cell padding for panel columns
DIGIT_INSET = 12         # units off each side; a short closer setting, still tabular


# ---------------------------------------------------------------- outlines

def contour_points(glyph, start: int, end: int):
    return [(glyph.coordinates[i], bool(glyph.flags[i] & 1)) for i in range(start, end + 1)]


def to_segments(points):
    """Explicit segments: ("line", p0, p1) or ("quad", p0, c, p1), implied points resolved."""
    first_on = next((i for i, (_, on) in enumerate(points) if on), None)
    if first_on is None:
        return None
    points = points[first_on:] + points[:first_on]

    nodes = []
    for index, (point, on) in enumerate(points):
        prev_point, prev_on = points[index - 1]
        if index and not on and not prev_on:
            nodes.append(((prev_point[0] + point[0]) / 2, (prev_point[1] + point[1]) / 2, True))
        nodes.append((point[0], point[1], on))
    last_point, last_on = points[-1]
    if not last_on and not points[0][1]:
        nodes.append(((last_point[0] + points[0][0][0]) / 2, (last_point[1] + points[0][0][1]) / 2, True))

    segments = []
    index = 0
    count = len(nodes)
    while index < count:
        start = nodes[index][:2]
        following = nodes[(index + 1) % count]
        if following[2]:
            segments.append(("line", start, following[:2]))
            index += 1
        else:
            end = nodes[(index + 2) % count][:2]
            segments.append(("quad", start, following[:2], end))
            index += 2
    return segments


def quad_at(segment, t: float):
    _, p0, c, p1 = segment
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p1[0], u * u * p0[1] + 2 * u * t * c[1] + t * t * p1[1])


def length(segment) -> float:
    if segment[0] == "line":
        return math.dist(segment[1], segment[2])
    steps = 8
    samples = [quad_at(segment, i / steps) for i in range(steps + 1)]
    return sum(math.dist(a, b) for a, b in zip(samples, samples[1:]))


def start_tangent(segment):
    target = segment[2]
    return (target[0] - segment[1][0], target[1] - segment[1][1])


def end_tangent(segment):
    source = segment[-2]
    return (segment[-1][0] - source[0], segment[-1][1] - source[1])


def param_at_distance(segment, anchor, distance: float, from_start: bool) -> float:
    """Parameter whose point lies `distance` away from the segment end `anchor`."""
    low, high = (0.0, 1.0)
    for _ in range(40):
        middle = (low + high) / 2
        point = quad_at(segment, middle) if segment[0] == "quad" else (
            segment[1][0] + (segment[2][0] - segment[1][0]) * middle,
            segment[1][1] + (segment[2][1] - segment[1][1]) * middle,
        )
        near = math.dist(point, anchor) < distance
        if from_start:
            low, high = (middle, high) if near else (low, middle)
        else:
            low, high = (low, middle) if near else (middle, high)
    return (low + high) / 2


def sub_segment(segment, a: float, b: float):
    if segment[0] == "line":
        p0, p1 = segment[1], segment[2]
        lerp = lambda t: (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t)
        return ("line", lerp(a), lerp(b))
    _, p0, c, p1 = segment
    control = tuple(
        (1 - a) * (1 - b) * p0[k] + ((1 - a) * b + a * (1 - b)) * c[k] + a * b * p1[k] for k in range(2)
    )
    return ("quad", quad_at(segment, a), control, quad_at(segment, b))


def tangent_intersection(a, da, b, db, fallback):
    denominator = da[0] * db[1] - da[1] * db[0]
    if abs(denominator) < 1e-9:
        return fallback
    t = ((b[0] - a[0]) * db[1] - (b[1] - a[1]) * db[0]) / denominator
    point = (a[0] + da[0] * t, a[1] + da[1] * t)
    if t <= 0 or math.dist(point, fallback) > math.dist(a, fallback) * 2:
        return fallback
    return point


def turn(d_in, d_out) -> tuple[float, float]:
    cross = d_in[0] * d_out[1] - d_in[1] * d_out[0]
    dot = d_in[0] * d_out[0] + d_in[1] * d_out[1]
    return math.degrees(abs(math.atan2(cross, dot))), cross


def unit(vector):
    scale = math.hypot(*vector)
    return (vector[0] / scale, vector[1] / scale) if scale else (0.0, 0.0)


def facet(start, vertex, end, *, line_ratio: float = FACET_LINE, flat_ratio: float = FACET_FLAT):
    """A short straight lozenge edge with a curve easing back into each stroke."""
    incoming = unit((vertex[0] - start[0], vertex[1] - start[1]))
    outgoing = unit((end[0] - vertex[0], end[1] - vertex[1]))
    depth = math.dist(start, vertex)
    control_distance = depth * line_ratio
    near_in = (start[0] + incoming[0] * control_distance, start[1] + incoming[1] * control_distance)
    near_out = (end[0] - outgoing[0] * control_distance, end[1] - outgoing[1] * control_distance)
    flat = (1 - flat_ratio) / 2
    left = (
        near_in[0] + (near_out[0] - near_in[0]) * flat,
        near_in[1] + (near_out[1] - near_in[1]) * flat,
    )
    right = (
        near_out[0] + (near_in[0] - near_out[0]) * flat,
        near_out[1] + (near_in[1] - near_out[1]) * flat,
    )
    return [("quad", start, near_in, left), ("line", left, right), ("quad", right, near_out, end)], math.dist(left, right)


def facet_contour(
    segments,
    cut: float,
    keep_sharp,
    *,
    min_turn: float = CORNER_MIN_TURN,
    line_ratio: float = FACET_LINE,
    flat_ratio: float = FACET_FLAT,
) -> list:
    count = len(segments)
    trims = [[0.0, 1.0] for _ in range(count)]
    corners: dict[int, str] = {}

    for index in range(count):
        before, after = segments[index - 1], segments[index]
        vertex = after[1]
        angle, cross = turn(end_tangent(before), start_tangent(after))
        if angle < min_turn or cross >= 0 or keep_sharp(vertex):
            continue
        distance = min(cut, 0.45 * length(before), 0.45 * length(after))
        if distance < max(10, 0.28 * cut):
            continue
        incoming = unit(end_tangent(before))
        outgoing = unit(start_tangent(after))
        start = (vertex[0] - incoming[0] * distance, vertex[1] - incoming[1] * distance)
        end = (vertex[0] + outgoing[0] * distance, vertex[1] + outgoing[1] * distance)
        mode = "facet" if facet(start, vertex, end, line_ratio=line_ratio, flat_ratio=flat_ratio)[1] >= MIN_FLAT else "fillet"
        trims[index - 1][1] = param_at_distance(before, vertex, distance, from_start=False)
        trims[index][0] = param_at_distance(after, vertex, distance, from_start=True)
        corners[index] = mode

    result = []
    for index in range(count):
        if index in corners:
            previous = sub_segment(segments[index - 1], *trims[index - 1])
            following = sub_segment(segments[index], *trims[index])
            start, vertex, end = previous[-1], segments[index][1], following[1]
            if corners[index] == "facet":
                result.extend(facet(start, vertex, end, line_ratio=line_ratio, flat_ratio=flat_ratio)[0])
            else:
                control = tangent_intersection(
                    start,
                    end_tangent(previous),
                    end,
                    tuple(-value for value in start_tangent(following)),
                    vertex,
                )
                result.append(("quad", start, control, end))
        result.append(sub_segment(segments[index], *trims[index]))
    return result


def shaping_profile(name: str, cut: float):
    base = name.split(".")[0]
    if base in LATIN_FIGURES:
        return cut * 1.15, LATIN_MIN_TURN, LATIN_FACET_LINE, LATIN_FACET_FLAT
    if PERSIAN_DIGIT.match(name) or ARABIC_DIGIT.match(name):
        return cut * 0.92, DIGIT_MIN_TURN, FACET_LINE, 0.24
    return cut, CORNER_MIN_TURN, FACET_LINE, FACET_FLAT


def draw_segments(pen: TTGlyphPen, segments) -> None:
    """Draw segments, keeping smooth on-curve midpoints implied so integer snapping cannot kink them."""
    snap = lambda p: (round(p[0]), round(p[1]))
    pen.moveTo(snap(segments[0][1]))
    controls = []
    for index, segment in enumerate(segments):
        if segment[0] == "line":
            pen.lineTo(snap(segment[2]))
            continue
        controls.append(snap(segment[2]))
        following = segments[(index + 1) % len(segments)]
        implied = (
            index + 1 < len(segments)
            and following[0] == "quad"
            and math.dist(segment[3], ((segment[2][0] + following[2][0]) / 2, (segment[2][1] + following[2][1]) / 2)) < 0.75
        )
        if not implied:
            pen.qCurveTo(*controls, snap(segment[3]))
            controls = []
    pen.closePath()


# ---------------------------------------------------------------- dots

def is_shaped(name: str) -> bool:
    return is_arabic(name) or name.split(".")[0] in LATIN_FIGURES


def is_arabic(name: str) -> bool:
    base = name.split(".")[0]
    if base.startswith(ARABIC_PREFIXES):
        return not (base.startswith("uniFE") and len(base) >= 7 and base[5] in "0123456")
    return any(word in name for word in ARABIC_WORDS)


def dot_side(font: TTFont) -> float:
    glyph = font["glyf"]["arabic_dot"]
    glyph.recalcBounds(font["glyf"])
    return glyph.xMax - glyph.xMin


def is_square_dot(points, side: float) -> bool:
    if len(points) != 4 or not all(on for _, on in points):
        return False
    xs = sorted({round(p[0]) for p, _ in points})
    ys = sorted({round(p[1]) for p, _ in points})
    if len(xs) != 2 or len(ys) != 2:
        return False
    width, height = xs[1] - xs[0], ys[1] - ys[0]
    return abs(width - height) <= 4 and 0.8 * side <= width <= 1.25 * side


def nib_dot(points):
    cx = sum(p[0] for p, _ in points) / 4
    cy = sum(p[1] for p, _ in points) / 4
    corners = []
    for (x, y), _ in points:
        dx, dy = (x - cx) * DOT_GROW, (y - cy) * DOT_GROW
        corners.append((cx + dx + DOT_SHEAR * dy, cy + dy))
    side = min(math.dist(corners[i], corners[i - 1]) for i in range(4))
    return [("line", corners[i], corners[(i + 1) % 4]) for i in range(4)], side


# ---------------------------------------------------------------- glyphs

def soften_glyph(font: TTFont, name: str, base_cut: float, side: float) -> bool:
    cut, min_turn, line_ratio, flat_ratio = shaping_profile(name, base_cut)
    glyf, hmtx = font["glyf"], font["hmtx"]
    glyph = glyf[name]
    if glyph.isComposite() or glyph.numberOfContours <= 0:
        return False

    advance = hmtx[name][0]
    ends = [-1, *glyph.endPtsOfContours]
    contours = [contour_points(glyph, start + 1, end) for start, end in zip(ends, ends[1:])]

    def inside_other(vertex, own: int) -> bool:
        for index, points in enumerate(contours):
            if index == own:
                continue
            pen = PointInsidePen(None, vertex)
            segments = to_segments(points)
            if segments is None:
                continue
            draw_segments(pen, segments)
            if pen.getResult():
                return True
        return False

    pen = TTGlyphPen(font.getGlyphSet())
    for index, points in enumerate(contours):
        segments = to_segments(points)
        if segments is None:
            pen.qCurveTo(*[point for point, _ in points], None)
            pen.closePath()
            continue
        if is_square_dot(points, side):
            dot_segments, dot_edge = nib_dot(points)
            draw_segments(
                pen,
                facet_contour(
                    dot_segments,
                    dot_edge * DOT_FACET,
                    lambda _: False,
                    min_turn=LATIN_MIN_TURN,
                    flat_ratio=0.22,
                ),
            )
            continue

        def keep_sharp(vertex, own=index):
            at_edge = vertex[0] <= EDGE_TOLERANCE or vertex[0] >= advance - EDGE_TOLERANCE
            return at_edge or inside_other(vertex, own)

        draw_segments(
            pen,
            facet_contour(
                segments,
                cut,
                keep_sharp,
                min_turn=min_turn,
                line_ratio=line_ratio,
                flat_ratio=flat_ratio,
            ),
        )

    rebuilt = pen.glyph()
    rebuilt.recalcBounds(glyf)
    glyf[name] = rebuilt
    return True


def sync_side_bearings(font: TTFont) -> None:
    glyf, hmtx = font["glyf"], font["hmtx"]
    for name in font.getGlyphOrder():
        glyph = glyf[name]
        if glyph.numberOfContours == 0:
            continue
        glyph.recalcBounds(glyf)
        hmtx[name] = (hmtx[name][0], glyph.xMin)


def stem_width(font: TTFont) -> int:
    glyf = font["glyf"]
    alef = glyf[font.getBestCmap()[0x627]]
    alef.recalcBounds(glyf)
    return alef.xMax - alef.xMin


def tabularize(font: TTFont, pattern: re.Pattern, padding: float) -> None:
    """Centre every digit of one script in one shared advance, for panel columns."""
    glyf, hmtx = font["glyf"], font["hmtx"]
    names = [
        name for name in font.getGlyphOrder()
        if pattern.match(name) and not glyf[name].isComposite() and glyf[name].numberOfContours > 0
    ]
    for name in names:
        glyf[name].recalcBounds(glyf)
    cell = round(max(glyf[name].xMax - glyf[name].xMin for name in names) + 2 * padding)
    for name in names:
        glyph = glyf[name]
        shift = round((cell - (glyph.xMax - glyph.xMin)) / 2) - glyph.xMin
        if shift:
            for index, (x, y) in enumerate(glyph.coordinates):
                glyph.coordinates[index] = (x + shift, y)
        glyph.recalcBounds(glyf)
        hmtx[name] = (cell, glyph.xMin)


def digit_names(font: TTFont) -> list[str]:
    """Encoded figures only. Oldstyle and other alternates keep their own fit."""
    cmap = font.getBestCmap()
    names = []
    for codepoint in (
        *range(0x30, 0x3A),
        *range(0x660, 0x66A),
        *range(0x6F0, 0x6FA),
    ):
        name = cmap.get(codepoint)
        if name and name not in names:
            names.append(name)
    return names


def inset_digits(font: TTFont, inset: int) -> None:
    """Pull every figure toward its neighbours by the same few units."""
    glyf, hmtx = font["glyf"], font["hmtx"]
    for name in digit_names(font):
        glyph = glyf[name]
        if glyph.numberOfContours == 0 and not glyph.isComposite():
            continue
        glyph.recalcBounds(glyf)
        advance, _lsb = hmtx[name]
        if glyph.xMin - inset < 20 or advance - glyph.xMax - inset < 20:
            raise SystemExit(f"{name} has too little sidebearing to inset by {inset}")
        if glyph.isComposite():
            for component in glyph.components:
                component.x -= inset
        else:
            for index, (x, y) in enumerate(glyph.coordinates):
                glyph.coordinates[index] = (x - inset, y)
        glyph.recalcBounds(glyf)
        hmtx[name] = (advance - 2 * inset, glyph.xMin)


def widen_space(font: TTFont) -> None:
    hmtx, cmap = font["hmtx"], font.getBestCmap()
    for codepoint in (0x20, 0xA0):
        if codepoint in cmap:
            name = cmap[codepoint]
            advance, lsb = hmtx[name]
            hmtx[name] = (round(advance * SPACE_SCALE), lsb)


def rename(font: TTFont, style: str) -> None:
    name = font["name"]
    ps_name = f"{FAMILY_EN}-{style}"
    is_ribbi = style in ("Regular", "Bold")
    family = FAMILY_EN if is_ribbi else f"{FAMILY_EN} {style}"
    subfamily = style if is_ribbi else "Regular"

    name.names = [record for record in name.names if record.nameID not in range(0, 26)]
    english = {
        0: COPYRIGHT,
        1: family,
        2: subfamily,
        3: f"{VERSION};KHYM;{ps_name}",
        4: f"{FAMILY_EN} {style}",
        5: f"Version {VERSION}",
        6: ps_name,
        13: LICENSE,
        14: LICENSE_URL,
    }
    if not is_ribbi:
        english[16] = FAMILY_EN
        english[17] = style
    for name_id, value in english.items():
        name.setName(value, name_id, 3, 1, 0x409)

    persian_family = FAMILY_FA if is_ribbi else f"{FAMILY_FA} {WEIGHT_FA[style]}"
    name.setName(persian_family, 1, 3, 1, 0x429)
    name.setName(f"{FAMILY_FA} {WEIGHT_FA[style]}", 4, 3, 1, 0x429)
    if not is_ribbi:
        name.setName(FAMILY_FA, 16, 3, 1, 0x429)
        name.setName(WEIGHT_FA[style], 17, 3, 1, 0x429)

    font["head"].fontRevision = float(VERSION)
    font["OS/2"].achVendID = "KHYM"


def build_style(style: str) -> TTFont:
    font = TTFont(MASTERS / f"Dastkhat-{style}.ttf")
    cut = stem_width(font) * FACET_CUT
    side = dot_side(font)
    for name in font.getGlyphOrder():
        if is_shaped(name):
            soften_glyph(font, name, cut, side)
    padding = stem_width(font) * FIGURE_SIDE
    tabularize(font, PERSIAN_DIGIT, padding)
    tabularize(font, ARABIC_DIGIT, padding)
    inset_digits(font, DIGIT_INSET)
    sync_side_bearings(font)
    widen_space(font)
    rename(font, style)
    return font


def write_css(styles: list[str]) -> None:
    lines = [
        "/* Khayyam webfonts — SIL OFL 1.1 */",
        "/* Prefer WOFF2; WOFF is the fallback for older browsers. */",
        f':root {{ --font-khayyam: "{FAMILY_EN}", Tahoma, sans-serif; }}',
        "",
    ]
    for style in styles:
        base = f"fonts/{FAMILY_EN}-{style}"
        lines.append(
            "@font-face {\n"
            f"  font-family: \"{FAMILY_EN}\";\n"
            f"  src: url(\"{base}.woff2?v={VERSION}\") format(\"woff2\"),\n"
            f"       url(\"{base}.woff?v={VERSION}\") format(\"woff\");\n"
            f"  font-weight: {WEIGHTS[style]};\n"
            "  font-style: normal;\n"
            "  font-display: swap;\n"
            "}\n"
        )
    DIST_CSS.parent.mkdir(parents=True, exist_ok=True)
    DIST_CSS.write_text("\n".join(lines), encoding="utf-8")


def export_ufo(ttf_path: Path, style: str) -> Path:
    """Write the design UFO that fontmake and the Google Fonts builder compile."""
    import extractor
    from ufoLib2 import Font

    dest = SOURCES / f"{FAMILY_EN}-{style}.ufo"
    if dest.exists():
        shutil.rmtree(dest)
    SOURCES.mkdir(parents=True, exist_ok=True)
    ufo = Font()
    extractor.extractUFO(str(ttf_path), ufo)
    ufo.save(dest)
    return dest


def compile_ufo(ufo_path: Path, ttf_path: Path) -> None:
    ttf_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            sys.executable, "-m", "fontmake",
            "-u", str(ufo_path),
            "-o", "ttf",
            "--output-path", str(ttf_path),
            "--keep-overlaps",
            "--no-production-names",
        ],
        check=True,
    )


def save_formats(font: TTFont, style: str) -> None:
    """Write desktop (TTF, OTF) and web (WOFF, WOFF2) files for one weight.

    TTF and OTF are OpenType/SFNT with TrueType outlines — the usual desktop pair.
    WOFF2 is preferred on the web; WOFF remains for older browsers.
    EOT and SVG fonts are obsolete and are not shipped.
    """
    stem = f"{FAMILY_EN}-{style}"
    font.flavor = None
    font.save(DIST_TTF / f"{stem}.ttf")
    # Same SFNT payload with the .otf extension for installers that look for OTF.
    font.save(DIST_OTF / f"{stem}.otf")
    font.flavor = "woff"
    font.save(DIST_WEB / f"{stem}.woff")
    font.flavor = "woff2"
    font.save(DIST_WEB / f"{stem}.woff2")
    font.flavor = None


def ship_from_ufo(style: str) -> None:
    stem = f"{FAMILY_EN}-{style}"
    ufo_path = SOURCES / f"{stem}.ufo"
    ttf_path = DIST_TTF / f"{stem}.ttf"
    compile_ufo(ufo_path, ttf_path)
    save_formats(TTFont(ttf_path), style)
    print(f"compiled {stem} from {ufo_path.name}")


def main() -> None:
    for path in (DIST_TTF, DIST_OTF, DIST_WEB):
        if path.exists():
            shutil.rmtree(path)
        path.mkdir(parents=True)

    if "--from-ufo" in sys.argv:
        for style in WEIGHTS:
            ship_from_ufo(style)
        write_css(list(WEIGHTS))
        return

    for style in WEIGHTS:
        font = build_style(style)
        stem = f"{FAMILY_EN}-{style}"
        design_path = DIST_TTF / f"{stem}.ttf"
        font.flavor = None
        font.save(design_path)
        ufo_path = export_ufo(design_path, style)
        compile_ufo(ufo_path, design_path)
        save_formats(TTFont(design_path), style)
        print(f"built {stem} (ufo ttf otf woff woff2)")

    write_css(list(WEIGHTS))
    upstream_license = (UPSTREAM / "OFL.txt").read_text(encoding="utf-8").splitlines()
    (ROOT / "OFL.txt").write_text(
        "\n".join([upstream_license[0], "Copyright 2026 The Khayyam Project Authors.", *upstream_license[1:]]) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
