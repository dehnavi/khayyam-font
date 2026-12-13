"""Readability proxies: body height, counter size, dot size and gaps, word space."""
import sys
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

def load(path, wght=400):
    f = TTFont(path)
    if "fvar" in f:
        f = instantiateVariableFont(f, {"wght": wght})
    return f

def contour_areas(gs, name):
    rec = DecomposingRecordingPen(gs); gs[name].draw(rec)
    areas, pen = [], None
    for op, args in rec.value:
        if op == "moveTo": pen = AreaPen(); pen.moveTo(*args)
        elif op in ("closePath", "endPath"): pen.closePath(); areas.append(pen.value)
        else: getattr(pen, op)(*args)
    return areas

def bounds(f, name):
    from fontTools.pens.boundsPen import BoundsPen
    gs = f.getGlyphSet(); p = BoundsPen(gs); gs[name].draw(p); return p.bounds

def dot_gap(f, name):
    """Smallest distance between two dot outlines, sampled along their flattened edges."""
    import math
    from fontTools.pens.basePen import BasePen
    class Flatten(BasePen):
        def __init__(self, gs): super().__init__(gs); self.contours = []; self.cur = []
        def _moveTo(self, p): self.cur = [p]
        def _lineTo(self, p):
            a = self.cur[-1]
            self.cur += [(a[0] + (p[0]-a[0])*t/16, a[1] + (p[1]-a[1])*t/16) for t in range(1, 17)]
        def _curveToOne(self, c1, c2, p):
            a = self.cur[-1]
            for i in range(1, 17):
                t = i/16; u = 1-t
                self.cur.append(tuple(u**3*a[k] + 3*u*u*t*c1[k] + 3*u*t*t*c2[k] + t**3*p[k] for k in range(2)))
        def _closePath(self): self.contours.append(self.cur)
    gs = f.getGlyphSet(); pen = Flatten(gs); gs[name].draw(pen)
    c = pen.contours
    return min(math.dist(p, q) for i in range(len(c)) for j in range(i+1, len(c)) for p in c[i] for q in c[j])

print("per 1000 units of em; dot = side of a square with the same area")
print(f"{'font':16} {'upm':>5} {'ه height':>9} {'س tooth':>8} {'counter ه':>10} {'counter و':>10} {'dot':>5} {'2dot gap':>9} {'space':>6}")
for path in sys.argv[1:]:
    f = load(path); cmap = f.getBestCmap(); gs = f.getGlyphSet(); upm = f["head"].unitsPerEm
    k = 1000 / upm
    heh, seen, waw = cmap[0x647], cmap[0x633], cmap[0x648]
    holes = lambda n: sorted(abs(a) for a in contour_areas(gs, n))[0] if len(contour_areas(gs, n)) > 1 else 0
    dot = "arabic_dot" if "arabic_dot" in gs else None
    dsz = abs(contour_areas(gs, dot)[0]) ** 0.5 * k if dot else float("nan")
    twodots = "arabic_2dots" if "arabic_2dots" in gs else None
    gap = dot_gap(f, twodots) * k if twodots else float("nan")
    name = f["name"].getDebugName(1)
    print(f"{name:16} {upm:5} {bounds(f, heh)[3]*k:9.0f} {bounds(f, seen)[3]*k:8.0f} {holes(heh)*k*k:10.0f} {holes(waw)*k*k:10.0f} {dsz:5.0f} {gap:9.0f} {gs[cmap[0x20]].width*k:6.0f}")
