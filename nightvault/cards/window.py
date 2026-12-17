"""Language shares as the sectors of a stained-glass rose window."""

import math
import zlib
from collections import Counter

from . import svg
from .art import frame, glow, star, text, title

W, H = 420, 262


GLASS = {
    "dark": ["#c8203f", "#c88a1e", "#3b6fd0", "#2f9a62"],
    "light": ["#b3122e", "#b57712", "#2f5fb8", "#2f9358"],
}
GRISAILLE = {"dark": "#6f6a72", "light": "#a29a92"}


def shares(user, top=4):
    sizes = Counter()
    for repo in user["repositories"]["nodes"]:
        for e in repo["languages"]["edges"]:
            sizes[e["node"]["name"]] += e["size"]
    total = sum(sizes.values())
    if not total:
        return []
    ranked = sizes.most_common()
    head = ranked[:top]
    rest = sum(s for _, s in ranked[top:])
    if rest:
        head.append(("Other", rest))
    return [(name, s / total) for name, s in head]


def colours(names, glass, grey):
    """Colour follows the language, not its rank: a stable hash picks the slot, and a
    collision takes the next free one (names visited in sorted order, so it is stable too)."""
    taken = {}
    for name in sorted(n for n in names if n != "Other"):
        i = zlib.crc32(name.encode()) % len(glass)
        while i in taken.values():
            i = (i + 1) % len(glass)
        taken[name] = i
    return {n: glass[taken[n]] if n in taken else grey for n in names}


def glass(panes, fill, t):
    """Each angle of the rose window corresponds to the language share."""
    out = [
        '<g transform="translate(109 144)">',
        (
            f'<circle r="86" stroke="{t.gold}" fill="{t.well}"/>'
            f'<circle r="82" stroke="{t.gold}" stroke-dasharray="1 3" stroke-width="2" fill="none"/>'
        ),
    ]
    angle = -math.pi / 2
    for name, share in panes:
        end = angle + math.tau * share
        c = fill.get(name, t.ash)
        if share >= 1:
            out.append(f'<circle r="78" fill="{c}"/>')
        else:
            out.append(
                f'<path d="M0 0L{78 * math.cos(angle):.2f} {78 * math.sin(angle):.2f}'
                f'A78 78 0 {int(share > 0.5)} 1 {78 * math.cos(end):.2f} {78 * math.sin(end):.2f}Z" '
                f'fill="{c}" stroke="#201727" stroke-width="1.5"/>'
            )
        angle = end
    out += [
        "<defs>",
        glow("glint", "#ffebcd", 0.46),
        (
            '<g id="petal" stroke="#1d1628" stroke-width="2" fill="none">'
            '<path d="M0-14C-6-33-25-55 0-76C25-55 6-33 0-14Z" fill="#fff" fill-opacity=".12"/>'
            '<path d="M0-36L-9-53L0-70L9-53Z" fill="#08041e" fill-opacity=".18"/>'
            '<circle cy="-53" r="4" stroke-width="1" fill="#ffe1b2" fill-opacity=".55"/></g></defs>'
        ),
        '<circle r="78" fill="url(#glint)" stroke="#211a24" stroke-width="3"/>',
    ]
    out += [f'<use href="#petal" transform="rotate({i * 30})"/>' for i in range(12)]
    out += [
        (
            '<circle r="34" fill="none" stroke="#211a24" stroke-width="2"/>'
            '<circle r="16" stroke="#f5c98e" stroke-width="1.5" fill="#261626"/>'
        ),
        star(0, 0, 13, "#ffd694"),
        "</g>",
    ]
    return "".join(out)


def build(user, t):
    langs = shares(user)
    fill = colours([n for n, _ in langs], GLASS[t.name], GRISAILLE[t.name])
    out = [frame(W, H, t), title("Languages", 34, 49, 30, t.text, 240), glass(langs or [("", 1)], fill, t)]
    for i, (name, share) in enumerate(langs):
        y = 149 - (len(langs) - 1) * 15 + i * 30
        out += [
            f'<path d="M214 {y - 11}l6 6-6 6-6-6Z" fill="{fill[name]}" stroke="{t.muted}" stroke-width=".6"/>',
            text(name, 227, y, 14, t.text, width=101),
            text(f"{100 * share:.1f}%", 390, y, 14, t.number, "end", width=57, bold=True),
        ]
    if not langs:
        out.append(text("No languages yet", 222, 151, 16, t.muted))
    desc = "; ".join(f"{n} {s * 100:.1f}%" for n, s in langs) or "No languages yet"
    return svg(W, H, "Most used languages", desc, "".join(out))
