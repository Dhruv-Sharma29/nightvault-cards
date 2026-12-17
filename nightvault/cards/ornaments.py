"""Ornament kit: four dividers written to your own output branch, so your README never
loads images from someone else's repo. Decorative, transparent background, static.
Gold on dark pages, bronze on light pages."""

import math

from . import svg

W, H = 800, 48
MID = H / 2
PAGE = {"dark": "#0d1117", "light": "#ffffff"}  # GitHub page colour, for knock-out details


def _rules(c, gap):
    """Tapered rules from both edges toward a centre gap."""
    return (
        f'<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
        f'<stop offset="1" stop-color="{c}"/></linearGradient><linearGradient id="r" x1="1" x2="0">'
        f'<stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'
        f'<path d="M40 {MID}L{400 - gap} {MID - 1.4}V{MID + 1.4}Z" fill="url(#l)"/>'
        f'<path d="M760 {MID}L{400 + gap} {MID - 1.4}V{MID + 1.4}Z" fill="url(#r)"/>'
    )


def moon(c, page):
    return (
        _rules(c, 44)
        + f'<g fill="{c}"><path d="M330 {MID}l5 -5l5 5l-5 5Z"/><path d="M460 {MID}l5 -5l5 5l-5 5Z"/>'
        f'<path d="M376 16A8 8 0 0 1 376 32A9 9 0 0 0 376 16Z"/><circle cx="400" cy="{MID}" r="8.5"/>'
        f'<circle cx="400" cy="{MID}" r="4" fill="none" stroke="{page}" stroke-opacity=".45" stroke-width="1.2"/>'
        f'<path d="M424 16A8 8 0 0 0 424 32A9 9 0 0 1 424 16Z"/></g>'
    )


def vine(c, page):
    """A thorned vine waving out from a five-petal rose."""
    out = [f'<g fill="none" stroke="{c}" stroke-width="1.4">']
    for sign in (-1, 1):
        pts = [(400 + sign * x, MID + 5 * math.sin(x / 18)) for x in range(18, 361, 4)]
        out.append('<path d="M' + "L".join(f"{x:g} {y:.1f}" for x, y in pts) + '"/>')
    out.append(f'</g><g fill="{c}">')
    for sign in (-1, 1):
        for k, x in enumerate(range(40, 360, 24)):
            px, py = 400 + sign * x, MID + 5 * math.sin(x / 18)
            up = -1 if k % 2 else 1
            if k % 3 == 2:  # leaf
                out.append(
                    f'<ellipse cx="{px:g}" cy="{py + up * 5:.1f}" rx="5" ry="2" '
                    f'transform="rotate({sign * up * 30} {px:g} {py + up * 5:.1f})"/>'
                )
            else:  # thorn
                out.append(
                    f'<path d="M{px - 2:g} {py:.1f}L{px + sign * 2:g} {py + up * 6:.1f}L{px + 2:g} {py:.1f}Z"/>'
                )
    out.append(
        "".join(
            f'<circle cx="{400 + 5 * math.cos(a):.1f}" cy="{MID + 5 * math.sin(a):.1f}" r="4"/>'
            for a in (i * 2 * math.pi / 5 - math.pi / 2 for i in range(5))
        )
    )
    out.append(f'<circle cx="400" cy="{MID}" r="2.6" fill="{page}"/></g>')
    return "".join(out)


def arcade(c, page):
    """A blind arcade of small lancets with a rose window at the centre."""
    out = [_rules(c, 300), f'<g fill="none" stroke="{c}" stroke-width="1.2">']
    for x in list(range(110, 372, 20)) + list(range(410, 690, 20)):
        out.append(f'<path d="M{x} 34V31A20 20 0 0 1 {x + 10} 13.7A20 20 0 0 1 {x + 20} 31V34"/>')
    out.append(
        f'<path d="M110 34H370M430 34H690"/><circle cx="400" cy="{MID}" r="13"/>'
        f'<circle cx="400" cy="{MID}" r="5"/>'
        + "".join(
            f'<path d="M{400 + 5 * math.cos(a):.1f} {MID + 5 * math.sin(a):.1f}'
            f'L{400 + 13 * math.cos(a):.1f} {MID + 13 * math.sin(a):.1f}"/>'
            for a in (i * math.pi / 4 for i in range(8))
        )
        + "</g>"
    )
    return "".join(out)


def chain(c, page):
    """Iron chain links either side of a cross pattée."""
    out = [f'<g fill="none" stroke="{c}" stroke-width="1.8">']
    for x in list(range(90, 371, 14)) + list(range(430, 711, 14)):
        flat = (x // 14) % 2
        out.append(f'<ellipse cx="{x}" cy="{MID}" rx="9" ry="{1.2 if flat else 4.5}"/>')
    out.append(
        f'</g><path d="M400 {MID - 14}l3 9l9 -3l-6 7l6 7l-9 -3l-3 9l-3 -9l-9 3l6 -7l-6 -7l9 3Z" fill="{c}"/>'
    )
    return "".join(out)


DIVIDERS = {"moon": moon, "vine": vine, "arcade": arcade, "chain": chain}


def build(user, t):
    c = t.gold
    return {
        name: svg(W, H, f"{name} divider", "Decorative divider", draw(c, PAGE[t.name]))
        for name, draw in DIVIDERS.items()
    }
