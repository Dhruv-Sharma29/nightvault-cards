"""Epitaph Plaques: one stone memorial plaque per pinned repo, with a carved title and
engraved corner fleurons. Returns {repo-name: svg}. Links inside an SVG <img> don't work,
so wrap each image in <a href> in the README. Static."""

import re
import textwrap

from . import svg
from .art import frame, rule, star, text, title

W, H = 420, 182
STAR = "M0 -6L1.5 -2L6 -1.5L2.5 1L3.6 5.5L0 3L-3.6 5.5L-2.5 1L-6 -1.5L-1.5 -2Z"
FORK = "M-4 -5V-1Q-4 1 0 1Q4 1 4 -1V-5M0 1V6"


def plaque(repo, t):
    name = repo["name"]
    lines = textwrap.wrap(repo.get("description") or "", 47) or ["No description yet."]
    if len(lines) > 3:
        lines = lines[:3]
        lines[-1] = lines[-1][:44].rstrip(" ,.;:") + "…"
    lang = (repo.get("primaryLanguage") or {}).get("name")
    out = [frame(W, H, t), title(name, 35, 48, 28, t.text, 348), rule(210, 126, 180, t)]
    for i, line in enumerate(lines):
        out.append(text(line, 35, 74 + i * 19, 14, t.muted, width=348))
    if lang:
        out += [star(42, 146, 7, t.accent), text(lang, 55, 151, 14, t.text, width=143)]
    for x, key, path in [(226, "stargazerCount", STAR), (314, "forkCount", FORK)]:
        fill = t.gold if path == STAR else "none"
        out += [
            f'<path transform="translate({x} 146)" d="{path}" fill="{fill}" stroke="{t.gold}" stroke-width="1.5"/>',
            text(f"{repo[key]:,}", x + 13, 151, 14, t.number, width=61, bold=True),
        ]
    desc = (
        f"{repo.get('description') or 'No description'} {lang or 'No language'}, "
        f"{repo['stargazerCount']:,} stars, {repo['forkCount']:,} forks."
    )
    return svg(W, H, f"Repository {name}", desc, "".join(out))


def build(user, t):
    # ponytail: files are named by repo name; two pinned repos with the same name from different owners collide.
    return {
        re.sub(r"[^A-Za-z0-9._-]", "-", r["name"]): plaque(r, t)
        for r in (user.get("pinnedItems") or {}).get("nodes", [])
        if r
    }
