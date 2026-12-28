"""Make the logo files and the numbers the app draws them from.

    pip install fonttools mapbox_earcut shapely cairosvg pillow
    python brand/shapes.py

Change the outlines and cells here, or the letters in name.svg, then run it. It writes logo.svg,
slice.svg, app/hemogen.ico and parts/look/logo_shapes.blood.
"""
import io, math, re
from pathlib import Path

import cairosvg
import mapbox_earcut
import numpy as np
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path
from PIL import Image
from shapely.geometry import Polygon

HERE = Path(__file__).parent
APP = HERE.parent / "app"

RIM, BONE, CORE, CELL, DIMPLE = "#dcc3a3", "#fffaf2", "#a3182c", "#ea8fa1", "#d96f85"

# The slice, on a square of 64.
OUTER = "M32 3.5C49.5 3.5 60.5 15 60.5 31.2S50.5 60.5 33 60.5S3.5 49.5 3.5 32S14.5 3.5 32 3.5Z"
INNER = "M31 11.5C44 10.5 52.5 19 52.5 30.5S45.5 52.8 33.5 52.8S11.2 45 11.2 33S19 12.4 31 11.5Z"

# Blood cells: x, y and radius, with a tilt for one seen from the side.
CELLS = [
    (24, 24.6, 7.6), (40.6, 33.2, 6.8), (38.2, 19, 4.6, -0.45), (25.6, 42.2, 5.6, 0.35),
    (17.6, 34.4, 2.6), (37.4, 45.6, 3),
]
# Icons under 32 pixels only have room for two.
FEW_CELLS = [
    (25, 25.6, 8.6), (39.4, 38.6, 7.8),
]
# The large slice on the start screen.
MANY_CELLS = [
    (30.0, 34.51, 5.64), (37.46, 44.31, 4.78), (40.73, 24.24, 4.92, -1.2), (29.79, 19.01, 5.44, 0.4),
    (18.1, 31.81, 5.32, 1.25), (45.3, 36.35, 3.69), (26.61, 44.46, 4.17), (18.62, 41.49, 3.74),
    (19.3, 21.56, 2.79), (24.95, 26.33, 2.71), (38.24, 15.91, 2.87), (48.2, 29.14, 2.88),
    (39.06, 32.63, 3.02), (45.14, 44.17, 1.84), (33.13, 26.36, 2.06, 1.14), (31.34, 49.5, 1.99, -1.2),
    (48.04, 23.95, 1.18), (22.8, 37.52, 1.25), (39.6, 37.96, 1.23), (22.93, 16.9, 1.18),
    (44.17, 17.91, 1.25), (15.56, 24.56, 1.23), (46.86, 20.31, 1.27),
]


def outline(d, steps):
    """A path's closed outlines, as lists of points."""
    pen = RecordingPen()
    parse_path(d, pen)
    out, at = [], None
    for op, a in pen.value:
        if op == "moveTo":
            out.append([a[0]])
            at = a[0]
        elif op == "lineTo":
            out[-1].append(a[0])
            at = a[0]
        elif op in ("curveTo", "qCurveTo"):
            ctrl = [at, *a]
            long = sum(math.dist(p, q) for p, q in zip(ctrl, ctrl[1:]))
            n = steps(long)
            for i in range(1, n + 1):
                pts, t = ctrl, i / n
                while len(pts) > 1:
                    pts = [tuple((1 - t) * u + t * w for u, w in zip(p, q)) for p, q in zip(pts, pts[1:])]
                out[-1].append(pts[0])
            at = a[-1]
    return [[p for i, p in enumerate(c) if math.dist(p, c[i - 1]) > 1e-6] for c in out]


def grown(points, by):
    n, out = len(points), []
    for i, (x, y) in enumerate(points):
        a, b = points[i - 1], points[(i + 1) % n]
        tx, ty = b[0] - a[0], b[1] - a[1]
        long = math.hypot(tx, ty)
        out.append((x + ty / long * by, y - tx / long * by))
    return out


def triangles(d):
    """Cut a letter into triangles, with a flag for each edge that's inside it (see TRI_SHARP_*)."""
    area = lambda c: sum(c[i - 1][0] * c[i][1] - c[i][0] * c[i - 1][1] for i in range(len(c))) / 2
    curves = sorted(outline(d, lambda n: 4 if n > 500 else 3 if n > 200 else 2 if n > 60 else 1), key=lambda c: -abs(area(c)))
    straight = lambda a, b, c: abs((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])) <= 300
    curves = [[p for i, p in enumerate(c) if not straight(c[i - 1], p, c[(i + 1) % len(c)])] for c in curves]
    shape = Polygon()
    for c in curves:
        piece = Polygon(c).buffer(0)
        shape = shape.union(piece) if area(c) * area(curves[0]) > 0 else shape.difference(piece)
    out = []
    for g in getattr(shape, "geoms", [shape]):
        rings = [list(r.coords)[:-1] for r in (g.exterior, *g.interiors)]
        v = np.array([p for r in rings for p in r])
        ends = np.cumsum([len(r) for r in rings]).astype(np.uint32)
        outside, start = set(), 0
        for r in rings:
            outside |= {frozenset((start + i, start + (i + 1) % len(r))) for i in range(len(r))}
            start += len(r)
        for t in mapbox_earcut.triangulate_float64(v, ends).reshape(-1, 3):
            t = [int(i) for i in t]
            edges = ((8, t[0], t[1]), (16, t[1], t[2]), (32, t[2], t[0]))
            out.append(([tuple(v[i]) for i in t], sum(bit for bit, a, b in edges if frozenset((a, b)) not in outside)))
    return out


def draw_cell(c):
    x, y, r = c[:3]
    if len(c) == 4:
        dx, dy = math.cos(c[3]) * r * 0.62, math.sin(c[3]) * r * 0.62
        return f'<path d="M{x - dx:.2f} {y - dy:.2f}L{x + dx:.2f} {y + dy:.2f}" stroke="{CELL}" stroke-width="{r * 0.95:.2f}" stroke-linecap="round"/>'
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CELL}"/><circle cx="{x + r * 0.06:.2f}" cy="{y + r * 0.08:.2f}" r="{r * 0.48:.2f}" fill="{DIMPLE}"/>'


def draw_slice(cells, rim=2.2):
    return f'<path d="{OUTER}" fill="{BONE}" stroke="{RIM}" stroke-width="{rim}"/><path d="{INNER}" fill="{CORE}"/>' + "".join(map(draw_cell, cells))


def svg(box, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{inner}</svg>\n'


def table(name, values, doc):
    rows = ",\n    ".join(", ".join(values[i:i + 14]) for i in range(0, len(values), 14))
    return f"/// {doc}\nconst {name}: [f32; {len(values)}] = [\n    {rows}\n]\n\n"


def main():
    name = (HERE / "name.svg").read_text()
    letters = re.findall(r'<path d="([^"]+)"', name)
    width = float(re.search(r'viewBox="\S+ \S+ (\S+)', name)[1])
    (HERE / "slice.svg").write_text(svg("0 0 64 64", draw_slice(CELLS)), newline="\n")
    name_paths = "".join(f'<path d="{d}" fill="#4a0d17"/>' for d in letters)
    lockup = f'{draw_slice(CELLS)}<g transform="translate(81 16) scale({32 / 1400:.6f})">{name_paths}</g>'
    (HERE / "logo.svg").write_text(svg(f"0 0 {83 + width * 32 / 1400:.0f} 64", lockup), newline="\n")

    icons = []
    for px in (256, 128, 64, 48, 40, 32, 24, 20, 16):
        art = draw_slice(CELLS) if px >= 32 else draw_slice(FEW_CELLS, 3.2)
        png = cairosvg.svg2png(svg("1.6 1.6 60.8 60.8", art).encode(), output_width=px, output_height=px)
        icons.append(Image.open(io.BytesIO(png)).convert("RGBA"))
    icons[0].save(APP / "hemogen.ico", sizes=[i.size for i in icons], append_images=icons[1:])

    flat, ends = [], []
    for d in letters:
        for corners, inside in triangles(d):
            flat += [f"{v / 1400:.4f}" for p in corners for v in p] + [str(float(inside))]
        ends.append(len(flat) // 7)
    round_ = lambda pts: [f"{v:.2f}" for p in pts for v in p]
    smooth = lambda d: outline(d, lambda n: 24)[0]
    cells = lambda cs: [f"{v:.2f}" for c in cs for v in (*c, 9.0)[:4]]
    tail = " Center, radius, and the tilt of one seen from the side, or 9."
    text = "/// Shapes for the logo, as triangles and circles. `brand/shapes.py` writes this file.\nnamespace look\n\n"
    text += table("WORD_TRIS", flat, "Three corners and a flag for the edges inside a letter, seven numbers each. A capital is 1 tall.")
    text += f"/// Where each letter ends in `WORD_TRIS`, counted in triangles.\nconst WORD_ENDS: [u64; {len(ends)}] = {ends}\n\nconst WORD_W: f32 = {width / 1400:.4f}\n\n"
    text += table("SLICE_RIM", round_(grown(smooth(OUTER), 1.1)), "The bone's rim, on a 64-point square.")
    text += table("SLICE_BONE", round_(grown(smooth(OUTER), -1.1)), "The bone inside its rim.")
    text += table("SLICE_CORE", round_(smooth(INNER)), "The marrow.")
    text += table("CELLS", cells(CELLS), "The logo's blood cells." + tail)
    text += table("CELLS_ART", cells(MANY_CELLS), "The cells in the large slice." + tail)
    (APP.parent / "parts" / "look" / "logo_shapes.blood").write_text(text.rstrip() + "\n", newline="\n")


main()
