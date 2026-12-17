"""Account statistics with a ribboned wax seal."""

from ..tokens import SEAL, SEAL_TEXT
from . import svg
from .art import frame, rule, star, text, title

W, H = 420, 262


# 12 x 12 icons, drawn from the top-left corner.
ICONS = {
    "star": "M6 0L7.6 4.2L12 4.5L8.6 7.3L9.7 11.6L6 9.2L2.3 11.6L3.4 7.3L0 4.5L4.4 4.2Z",
    "quill": "M11.5 0C6 1 2.5 5 1.5 10.5L0.5 12M11.5 0C10 4.5 7 7.5 2.6 8.6",
    "merge": "M3 3V12M3 5.5C3 8 9 6 9 9.5V12",
    "issue": "",
    "hood": "M6 0C2.6 0 1.6 3.4 1.6 6.4L0 12H12L10.4 6.4C10.4 3.4 9.4 0 6 0Z",
}


def icon(kind, x, y, c):
    if kind == "issue":
        return (
            f'<circle cx="{x + 6}" cy="{y + 6}" r="5.2" fill="none" stroke="{c}" stroke-width="1.4"/>'
            f'<circle cx="{x + 6}" cy="{y + 6}" r="1.6" fill="{c}"/>'
        )
    if kind == "merge":
        return (
            f'<g transform="translate({x},{y})"><path d="{ICONS[kind]}" fill="none" stroke="{c}" '
            f'stroke-width="1.4"/><circle cx="3" cy="2.2" r="2" fill="{c}"/><circle cx="9" cy="11" r="2" '
            f'fill="{c}"/></g>'
        )
    stroke = kind == "quill"
    paint = (
        f'fill="none" stroke="{c}" stroke-width="1.4" stroke-linecap="round"' if stroke else f'fill="{c}"'
    )
    return f'<path transform="translate({x},{y})" d="{ICONS[kind]}" {paint}/>'


def stats(user):
    cc = user["contributionsCollection"]
    return [
        ("star", "Stars earned", sum(r["stargazerCount"] for r in user["repositories"]["nodes"])),
        ("quill", "Commits this year", cc["totalCommitContributions"]),
        ("merge", "Pull requests", user["pullRequests"]["totalCount"]),
        ("issue", "Issues opened", user["issues"]["totalCount"]),
        ("hood", "Followers", user["followers"]["totalCount"]),
    ]


def seal(total, t):
    out = [
        '<g transform="translate(328 150)">',
        '<path d="M-29 24L-37 74L-19 62L-9 72L-2 24M29 24L37 74L19 62L9 72L2 24" fill="#912943"/>',
        '<path d="M-24 27L-30 64M24 27L30 64" stroke="#ea8271"/>',
        '<circle r="46" fill="#65152b" stroke="#65152b" stroke-width="6" stroke-dasharray="5 4" stroke-linecap="round"/>',
        (
            f'<circle r="44" fill="{SEAL}" stroke="#d95b62" stroke-width="2"/>'
            '<circle r="39" fill="none" stroke="#fbac7b" stroke-dasharray="1 3" stroke-width="2"/>'
        ),
        star(0, -23, 8, "#ffcf8a"),
        text(f"{total:,}", 0, 5, 20, SEAL_TEXT, "middle", bold=True, width=68),
        text("this year", 0, 21, 11, SEAL_TEXT, "middle"),
        "</g>",
    ]
    return "".join(out)


def build(user, t):
    name = (user.get("name") or "").strip() or user["login"]
    rows = stats(user)
    total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    out = [
        frame(W, H, t),
        title(name, 36, 50, 32, t.text, 345),
        text("@" + user["login"], 37, 72, 14, t.muted, width=345),
        rule(210, 87, 182, t),
        seal(total, t),
    ]
    for i, (kind, label, n) in enumerate(rows):
        y = 116 + i * 29
        out += [
            icon(kind, 34, y - 11, t.accent),
            text(label, 57, y, 14, t.text),
            text(f"{n:,}", 251, y, 16, t.number, "end", bold=True, width=65),
        ]
    desc = "; ".join(f"{label}: {n:,}" for _, label, n in rows) + f"; contributions this year: {total:,}"
    return svg(W, H, f"GitHub stats for {name}", desc, "".join(out))
