"""Reliquary: trophies as relics in a row of lancet niches. Each earned relic is a casket
in iron, silver or gold with one to three gems; an unearned niche holds an ash outline.
Every niche also carries a text label, so metal colour is never the only cue. Static."""

from . import pointed, svg
from .art import frame, star, text, title

W, H = 420, 262
TIERS = ["Unearned", "Iron", "Silver", "Gold"]
METAL = {"dark": ["", "#8a8590", "#cfccd3", "#d4af6a"], "light": ["", "#6e6870", "#9a97a0", "#b08a3a"]}
GEM = "#e0334f"


def relics(user):
    """[(label, value, tier)] with tier 0-3 from fixed thresholds."""
    cc = user["contributionsCollection"]
    rows = [
        ("Stars", sum(r["stargazerCount"] for r in user["repositories"]["nodes"]), (10, 100, 1000)),
        ("Commits", cc["totalCommitContributions"], (100, 500, 1000)),
        ("PRs", user["pullRequests"]["totalCount"], (10, 50, 250)),
        ("Issues", user["issues"]["totalCount"], (10, 50, 250)),
        ("Followers", user["followers"]["totalCount"], (10, 100, 1000)),
        ("Repos", user["repositories"]["totalCount"], (5, 20, 50)),
    ]
    return [(label, n, sum(n >= t for t in steps)) for label, n, steps in rows]


def casket(cx, base, tier, metal, t):
    """A gabled reliquary with a cross finial; tier gems on its face."""
    body = (
        f'<rect x="{cx - 13}" y="{base - 16}" width="26" height="16" rx="1.5"/>'
        f'<path d="M{cx - 16} {base - 16}L{cx} {base - 29}L{cx + 16} {base - 16}Z"/>'
        f'<path d="M{cx} {base - 29}v-9M{cx - 3.5} {base - 35}h7" stroke-width="1.6"/>'
    )
    if not tier:
        return (
            f'<g fill="none" stroke="{t.muted}" stroke-width="1" stroke-dasharray="2 2" opacity=".8">'
            f"{body}</g>"
        )
    gems = "".join(
        f'<circle cx="{cx + (i - (tier - 1) / 2) * 7:g}" cy="{base - 8}" r="2.1" fill="{GEM}" '
        f'stroke="{t.card}" stroke-width=".6"/>'
        for i in range(tier)
    )
    return f'<g fill="{metal[tier]}" stroke="{metal[tier]}" stroke-linejoin="round">{body}</g>{gems}'


def build(user, t):
    rows = relics(user)
    metal = METAL[t.name]
    won = sum(1 for *_, tier in rows if tier)
    out = [
        frame(W, H, t),
        title("Reliquary", 34, 49, 30, t.text, 205),
        text(f"{won} of {len(rows)} earned", 381, 47, 14, t.number, "end", italic=True),
    ]
    for i, (label, n, tier) in enumerate(rows):
        cx = 55 + i * 62
        out += [
            (
                f'<path d="{pointed(cx - 26, cx + 26, 108, 175, 0.8)}" fill="{t.well}" stroke="{t.gold}"/>'
                f'<path d="{pointed(cx - 22, cx + 22, 110, 171, 0.8)}" fill="none" stroke="{t.edge}"/>'
            ),
            star(cx, 99, 8, t.gold if tier else t.edge),
            f'<circle cx="{cx}" cy="143" r="20" fill="{metal[tier] or t.muted}" opacity=".12"/>',
            casket(cx, 162, tier, metal, t),
            f'<path d="M{cx - 27} 176h54" stroke="{t.gold}" stroke-width="3"/>',
            text(label, cx, 199, 12, t.text, "middle", width=58),
            text(TIERS[tier], cx, 220, 12, t.number if tier else t.muted, "middle", width=55, italic=True),
        ]
    earned = [f"{label} {TIERS[tier].lower()} ({n:,})" for label, n, tier in rows if tier]
    desc = ("Earned relics: " + "; ".join(earned)) if earned else "No relics earned yet"
    return svg(W, H, f"Trophies: {won} of {len(rows)} relics earned", desc, "".join(out))
