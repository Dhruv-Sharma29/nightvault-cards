"""Scriptorium Folio: the stats card as a manuscript leaf with a pointed-arch top.
Each stat is a row with a small sigil; a wax seal carries this year's contributions. Static."""
from xml.sax.saxutils import escape
from . import svg
from ..tokens import SERIF, SEAL, SEAL_TEXT

W, H = 420, 250


def stats(user):
    cc = user["contributionsCollection"]
    return [
        ("Stars earned", sum(r["stargazerCount"] for r in user["repositories"]["nodes"])),
        ("Commits this year", cc["totalCommitContributions"]),
        ("Pull requests", user["pullRequests"]["totalCount"]),
        ("Issues opened", user["issues"]["totalCount"]),
        ("Followers", user["followers"]["totalCount"]),
    ]


def build(user, t):
    name = user.get("name") or user["login"]
    rows = stats(user)
    total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    f = f'font-family="{SERIF}"'

    out = [f'<rect width="{W}" height="{H}" rx="10" fill="{t.card}"/>',
           # The leaf: pointed arch on top, double rule.
           f'<path d="M18 {H - 14}V78Q18 30 {W / 2} 14Q{W - 18} 30 {W - 18} 78V{H - 14}Z" fill="none" '
           f'stroke="{t.edge}" stroke-width="2"/>',
           f'<path d="M25 {H - 21}V80Q25 37 {W / 2} 22Q{W - 25} 37 {W - 25} 80V{H - 21}Z" fill="none" '
           f'stroke="{t.edge}" stroke-width=".8" opacity=".6"/>',
           f'<text x="{W / 2}" y="62" text-anchor="middle" {f} font-size="20" fill="{t.text}">{escape(name)}</text>',
           f'<text x="{W / 2}" y="80" text-anchor="middle" {f} font-size="11" letter-spacing="3" '
           f'fill="{t.muted}">FOLIO OF DEEDS</text>']

    for i, (label, n) in enumerate(rows):
        y = 112 + i * 25
        out.append(f'<path d="M46 {y - 4}l4 -4l4 4l-4 4Z" fill="{t.accent}"/>'
                   f'<text x="62" y="{y}" {f} font-size="13" fill="{t.text}">{label}</text>'
                   f'<path d="M178 {y}H222" stroke="{t.muted}" stroke-dasharray="1 4" opacity=".7"/>'
                   f'<text x="282" y="{y}" text-anchor="end" {f} font-size="15" font-weight="bold" '
                   f'fill="{t.number}">{n:,}</text>')

    # Wax seal: scalloped rim, inner ring, this year's contributions.
    cx, cy = 344, 158
    out.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="{SEAL}" stroke="{SEAL}" stroke-width="6" '
               f'stroke-dasharray="4 3" stroke-linecap="round"/>'
               f'<circle cx="{cx}" cy="{cy}" r="27" fill="none" stroke="{SEAL_TEXT}" stroke-width=".8" opacity=".5"/>'
               f'<text x="{cx}" y="{cy + 2}" text-anchor="middle" {f} font-size="16" font-weight="bold" '
               f'fill="{SEAL_TEXT}">{total:,}</text>'
               f'<text x="{cx}" y="{cy + 16}" text-anchor="middle" {f} font-size="9" fill="{SEAL_TEXT}">this year</text>')

    desc = "; ".join(f"{label}: {n:,}" for label, n in rows) + f"; contributions this year: {total:,}"
    return svg(W, H, f"GitHub stats for {name}", desc, "".join(out))
