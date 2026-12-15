"""Lancet Window: top languages as stained glass. Each pane's width is the language's
share of bytes across owned, non-fork repos. Lead lines and text labels, so hue is never
the only cue. Static."""
from collections import Counter
from xml.sax.saxutils import escape
from . import svg
from ..tokens import SERIF

W, H = 420, 226
X0, X1, TOP, SPRING, SILL = 24, 396, 16, 72, 132
GLASS = {
    "dark": ["#b3122e", "#d4af6a", "#4f8a7b", "#e0334f", "#7a1426", "#6b5d61"],
    "light": ["#b3122e", "#c9a24e", "#3f7f70", "#e7a3ad", "#5c0a14", "#a89a8e"],
}


def shares(user, top=5):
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


def build(user, t):
    langs = shares(user)
    glass = GLASS[t.name]
    # Four-centred (Tudor) arch: tight haunches, then straight-ish rise to a point. Stays pointed when wide and low.
    arch = (f"M{X0} {SILL}V{SPRING}C{X0} {SPRING - 30} {X0 + 18} {TOP + 22} {X0 + 60} {TOP + 16}"
            f"L{W / 2} {TOP}L{X1 - 60} {TOP + 16}C{X1 - 18} {TOP + 22} {X1} {SPRING - 30} {X1} {SPRING}V{SILL}Z")
    lead = "#0d0a0e"
    f = f'font-family="{SERIF}"'

    out = [f'<rect width="{W}" height="{H}" rx="10" fill="{t.card}"/>',
           f'<defs><clipPath id="w"><path d="{arch}"/></clipPath>'
           '<pattern id="q" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
           f'<path d="M0 0V14M0 0H14" stroke="{lead}" stroke-width="1" opacity=".35"/></pattern>'
           '<linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".22"/>'
           '<stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>',
           '<g clip-path="url(#w)">']
    x = X0
    panes = langs or [("No languages yet", 1.0)]
    for i, (_, share) in enumerate(panes):
        w = (X1 - X0) * share
        out.append(f'<rect x="{x:.1f}" y="0" width="{w + .5:.1f}" height="{SILL}" '
                   f'fill="{glass[i] if langs else t.ash}"/>')
        if i:  # came (lead line) between panes
            out.append(f'<path d="M{x:.1f} 0V{SILL}" stroke="{lead}" stroke-width="2"/>')
        x += w
    out.append(f'<rect width="{W}" height="{SILL}" fill="url(#q)"/><rect width="{W}" height="{SILL}" fill="url(#sun)"/>'
               f'<path d="M0 {SPRING + 4}H{W}" stroke="{lead}" stroke-width="2"/></g>')
    out.append(f'<path d="{arch}" fill="none" stroke="{t.edge}" stroke-width="4"/>'
               f'<rect x="{X0 - 8}" y="{SILL}" width="{X1 - X0 + 16}" height="7" rx="2" fill="{t.edge}"/>')

    for i, (name, share) in enumerate(panes):
        cx, y = 32 + (i % 2) * 196, 166 + (i // 2) * 21
        label = f"{name} {share * 100:.1f}%" if langs else name
        out.append(f'<rect x="{cx}" y="{y - 10}" width="11" height="11" rx="2" fill="{glass[i] if langs else t.ash}" '
                   f'stroke="{t.muted}" stroke-width=".6"/>'
                   f'<text x="{cx + 18}" y="{y}" {f} font-size="12.5" fill="{t.text}">{escape(label)}</text>')

    desc = "; ".join(f"{n} {s * 100:.1f}%" for n, s in langs) or "No languages yet"
    return svg(W, H, "Most used languages", desc, "".join(out))
