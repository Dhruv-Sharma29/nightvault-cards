"""Shared lettering, metalwork and borders. All artwork travels inside each SVG."""

import json
from pathlib import Path
from unicodedata import east_asian_width
from xml.sax.saxutils import escape

# Latin outlines from Pirata One, in 256 units per em. See type/OFL.txt.
LETTERS = json.loads((Path(__file__).parents[1] / "type/lettering.json").read_text(encoding="utf8"))


NARROW = set("il.,:;!'|ftrj()-I")
WIDE = set("WMmw@%")


def ems(value, bold=False):
    """Estimated width in ems. Calibrated to Georgia (measured: space .25, upper .68, lower .52,
    narrow .32, wide .88, digits .55; bold about 15% wider), plus 6% for wider serif
    fallbacks. Wide scripts count as a full em."""
    units = sum(
        1.0 if east_asian_width(c) in "WF"
        else 0.25 if c == " "
        else 0.9 if c in WIDE
        else 0.32 if c in NARROW
        else 0.7 if c.isupper()
        else 0.54
        for c in value
    )
    return units * (1.15 if bold else 1.0) * 1.06


def text(value, x, y, size, color, anchor="start", *, width=None, italic=False, bold=False, spacing=0):
    """Fit long labels by shrinking the font, never by stretching: textLength would also
    widen a line that the estimate wrongly thought too long."""
    value = str(value)
    if width:
        est = size * ems(value, bold) + len(value) * spacing
        if est > width:
            size = round(size * width / est, 2)
    attrs = f'font-size="{size:g}" fill="{color}" text-anchor="{anchor}"'
    if italic:
        attrs += ' font-style="italic"'
    if bold:
        attrs += ' font-weight="bold"'
    if spacing:
        attrs += f' letter-spacing="{spacing}"'
    return f'<text x="{x:g}" y="{y:g}" {attrs}>{escape(value)}</text>'


def title(value, x, y, size, color, width, anchor="start"):
    """Set a short display line. Preserve other scripts as native text."""
    if (
        not value.strip()
        or len(value) > 36
        or any(c not in LETTERS for c in value)
        or sum(len(LETTERS[c][1]) for c in value) > 29500
    ):
        return text(value, x, y, size * 0.83, color, anchor, width=width)
    span = sum(LETTERS[c][0] + 3 for c in value)
    scale = min(size / 256, width / max(span, 1))
    if anchor == "middle":
        x -= span * scale / 2
    parts = []
    pos = 0
    for c in value:
        advance, path = LETTERS[c]
        if path:
            parts.append(f'<path transform="translate({pos})" d="{path}"/>')
        pos += advance + 3
    return (
        f'<g transform="translate({x:.2f} {y}) scale({scale:.5f})" fill="{color}">'
        + "".join(parts)
        + "</g>"
    )


def star(x, y, r, color):
    return (
        f'<path transform="translate({x:g} {y:g}) scale({r / 10:g})" fill="{color}" '
        'd="M0-10Q1-1 7 0Q1 1 0 10Q-1 1-7 0Q-1-1 0-10Z"/>'
    )


def rule(x, y, half, t):
    return (
        f'<g transform="translate({x} {y})" fill="{t.gold}">'
        f'<path d="M-{half} 0L-9 -1V1ZM{half} 0L9 -1V1Z"/>'
        f'<path d="M0-5L4 0 0 5-4 0Z" fill="{t.accent}"/></g>'
    )


def frame(w, h, t, *, background=True, cut=12):
    """Double engraved rule with four mirrored leaf terminals."""
    edge = f"M{cut} 0H{w - cut}L{w} {cut}V{h - cut}L{w - cut} {h}H{cut}L0 {h - cut}V{cut}Z"
    out = [
        f'<path d="{edge}" fill="{t.card if background else "none"}" stroke="{t.edge}" stroke-width="2"/>',
        (
            f'<path d="M{cut + 4} 6H{w - cut - 4}L{w - 6} {cut + 4}V{h - cut - 4}L{w - cut - 4} {h - 6}H{cut + 4}L6 {h - cut - 4}V{cut + 4}Z" '
            f'fill="none" stroke="{t.gold}" stroke-width=".75" opacity=".66"/>'
        ),
        (
            f'<defs><g id="leaf" fill="{t.gold}"><path d="M10 33Q8 8 33 10Q19 12 20 18Q13 16 10 33Z"/>'
            '<path d="M12 12L17 11 11 17ZM11 25Q19 23 16 17Q11 17 11 25ZM24 12Q25 17 33 15Q29 11 24 12Z"/>'
            f'<path d="M19 23L23 19 22 22Z" stroke="{t.gold}"/>'
            f'<path d="M18 14L21 18 18 22 15 18Z" fill="{t.accent}"/></g></defs>'
        ),
    ]
    for x, sx in ((0, 1), (w, -1)):
        for y, sy in ((0, 1), (h, -1)):
            out.append(f'<use href="#leaf" transform="translate({x} {y}) scale({sx} {sy})"/>')
    return "".join(out)


def glow(key, color, strength):
    return (
        f'<radialGradient id="{key}"><stop stop-color="{color}" stop-opacity="{strength}"/>'
        f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
    )


def gradient(key, colors, horizontal=False):
    axis = 'x2="1" y2="0"' if horizontal else 'x2="0" y2="1"'
    stops = "".join(
        f'<stop offset="{i / (len(colors) - 1):.3f}" stop-color="{c}"/>' for i, c in enumerate(colors)
    )
    return f'<linearGradient id="{key}" {axis}>{stops}</linearGradient>'
