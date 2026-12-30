"""Convert SVG <text> to outlined paths.

GitHub serves README images in a sandbox that cannot load web fonts, so live
text falls back to whatever the visitor has installed. Outlining keeps the
typography identical everywhere; alt text in the README carries the words.
"""
import io
import re
from functools import lru_cache
from html import unescape
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

FONTS = Path(__file__).parent / "fonts"
FILES = {
    ("display", 600): "bricolage-grotesque-latin-600-normal.woff2",
    ("display", 700): "bricolage-grotesque-latin-700-normal.woff2",
    ("text", 400): "ibm-plex-sans-latin-400-normal.woff2",
    ("text", 600): "ibm-plex-sans-latin-600-normal.woff2",
}


@lru_cache
def _font(family: str, weight: int) -> hb.Font:
    ttf = TTFont(FONTS / FILES[(family, weight)])
    ttf.flavor = None
    buf = io.BytesIO()
    ttf.save(buf)
    return hb.Font(hb.Face(buf.getvalue()))


def _shape(text: str, family: str, weight: int, size: float):
    font = _font(family, weight)
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    if any(g.codepoint == 0 for g in buf.glyph_infos):
        raise ValueError(f"glyph missing in {family}: {text!r}")
    return font, buf, size / font.face.upem


def width(text: str, family: str = "text", weight: int = 400, size: float = 16) -> float:
    _, buf, k = _shape(text, family, weight, size)
    return sum(p.x_advance for p in buf.glyph_positions) * k


def draw(x, y, text, size, fill, family="text", weight=400, anchor="start") -> str:
    font, buf, k = _shape(text, family, weight, size)
    x -= {"start": 0, "middle": 0.5, "end": 1}[anchor] * width(text, family, weight, size)
    out = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        d = font.glyph_to_svg_path(info.codepoint) if hasattr(font, "glyph_to_svg_path") else _path(font, info.codepoint)
        if d:
            out.append(f'<path transform="translate({x + pos.x_offset * k:.2f} {y:.2f}) scale({k:.5f} {-k:.5f})" d="{d}"/>')
        x += pos.x_advance * k
    return f'<g fill="{fill}">{"".join(out)}</g>'


def _path(font: hb.Font, gid: int) -> str:
    cmds = []
    fn = hb.DrawFuncs()
    fn.set_move_to_func(lambda x, y, c: c.append(f"M{x:g} {y:g}"))
    fn.set_line_to_func(lambda x, y, c: c.append(f"L{x:g} {y:g}"))
    fn.set_quadratic_to_func(lambda a, b, x, y, c: c.append(f"Q{a:g} {b:g} {x:g} {y:g}"))
    fn.set_cubic_to_func(lambda a, b, e, f, x, y, c: c.append(f"C{a:g} {b:g} {e:g} {f:g} {x:g} {y:g}"))
    fn.set_close_path_func(lambda c: c.append("Z"))
    font.draw_glyph(gid, fn, cmds)
    return "".join(cmds)
