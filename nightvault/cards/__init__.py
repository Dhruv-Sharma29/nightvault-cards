from xml.sax.saxutils import escape

from ..tokens import SERIF


def svg(w, h, title, desc, body, css="", motion=""):
    """Wrap a card. Motion only plays under prefers-reduced-motion: no-preference,
    so the static frame is always the complete picture."""
    if motion:
        css += f"@media (prefers-reduced-motion:no-preference){{{motion}}}"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'font-family="{SERIF}" role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title>'
        f'<desc id="d">{escape(desc)}</desc><style>{css}</style>{body}</svg>'
    )


def pointed(x1, x2, spring, bottom, ratio=0.7):
    """Path for a pointed (two-centred) arch. ratio = arc radius / span: 0.5 is round, 1 is equilateral."""
    s = x2 - x1
    r = s * ratio
    apex = spring - (r * r - (r - s / 2) ** 2) ** 0.5
    return (
        f"M{x1:g} {bottom:g}V{spring:g}A{r:g} {r:g} 0 0 1 {x1 + s / 2:g} {apex:.1f}"
        f"A{r:g} {r:g} 0 0 1 {x2:g} {spring:g}V{bottom:g}Z"
    )


def tudor(x1, x2, spring, top, bottom):
    """Path for a four-centred (Tudor) arch: tight haunches, then a straight rise to a point.
    Stays pointed when wide and low, where a true pointed arch would be too tall."""
    h, mid = spring - top, (x1 + x2) / 2
    return (
        f"M{x1:g} {bottom:g}V{spring:g}C{x1:g} {spring - 0.54 * h:.1f} {x1 + 18:g} {top + 0.39 * h:.1f} "
        f"{x1 + 60:g} {top + 0.29 * h:.1f}L{mid:g} {top:g}L{x2 - 60:g} {top + 0.29 * h:.1f}"
        f"C{x2 - 18:g} {top + 0.39 * h:.1f} {x2:g} {spring - 0.54 * h:.1f} {x2:g} {spring:g}V{bottom:g}Z"
    )


def days(user):
    """[(date, count)] oldest first, from the contribution calendar."""
    cal = user["contributionsCollection"]["contributionCalendar"]
    return [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
