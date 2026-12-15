from xml.sax.saxutils import escape


def svg(w, h, title, desc, body, css="", motion=""):
    """Wrap a card. Motion only plays under prefers-reduced-motion: no-preference,
    so the static frame is always the complete picture."""
    if motion:
        css += f"@media (prefers-reduced-motion:no-preference){{{motion}}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-labelledby="t d"><title id="t">{escape(title)}</title>'
            f'<desc id="d">{escape(desc)}</desc><style>{css}</style>{body}</svg>')


def days(user):
    """[(date, count)] oldest first, from the contribution calendar."""
    cal = user["contributionsCollection"]["contributionCalendar"]
    return [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
