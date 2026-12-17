"""Contribution calendar as a night graveyard walked by a reaper.

Every day with contributions is a grave, coloured by GitHub's contribution level.
The reaper visits the graves week by week; as it passes, a soul rises and the grave
briefly fades before recovering its original colour.
Each grave is one <use> of a shared symbol, so a full year stays under the 60 KB budget.
"""

import datetime as dt
import math

from . import svg
from .art import frame, gradient, star, text

LEVELS = {"FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
CELL, GAP = 11, 4
STEP = CELL + GAP
LEFT, TOP = 36, 82  # grid origin inside the scene
SPEED = 80  # reaper speed, px per second

SCENE = {
    "dark": {
        "sky": ("#17131f", "#613049"),
        "ground": "#18131e",
        "soil": "#362736",
        "ash": "#564256",
        "flash": "#ffe0a6",
        "graves": ["#76364f", "#bb4962", "#f17878", "#ffcf89"],
        "bat": "#120f19",
        "fog": "#ffd0dc",
        "moon": ("#fff4d3", "#ffc198"),
        "robe": "#0a0709",
        "soul": "#fff6ce",
        "text": "#c9b7be",
        "horizon": "#211826",
    },
    "light": {
        "sky": ("#f9efdc", "#e3a892"),
        "ground": "#f9efdc",
        "soil": "#e8d8c0",
        "ash": "#b5a392",
        "flash": "#db4560",
        "graves": ["#d78e82", "#c0575b", "#922941", "#51182c"],
        "bat": "#682e43",
        "fog": "#fffaf0",
        "moon": ("#fffaf0", "#ffdc94"),
        "robe": "#1b1418",
        "soul": "#ffffff",
        "text": "#6c5154",
        "horizon": "#9c5760",
    },
}


def calendar(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    cells = [
        (w, d["weekday"], LEVELS.get(d["contributionLevel"], 0))
        for w, week in enumerate(cal["weeks"])
        for d in week["contributionDays"]
    ]
    return cal["totalContributions"], len(cal["weeks"]), cells


def months(user):
    """[(week index, 'Jan')] for each week that holds the 1st of a month."""
    weeks = user["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [
        (w, dt.date.fromisoformat(d["date"]).strftime("%b"))
        for w, week in enumerate(weeks)
        for d in week["contributionDays"]
        if d["date"].endswith("-01")
    ]


def horizon(width, s):
    """Chapel, cypresses and the far ridge on the skyline."""
    return (
        f'<g transform="translate({width - 335} 0)">'
        f'<circle cx="196" cy="42" r="21" fill="url(#moon)"/>'
        f'<path d="M0 74L60 59L108 68L164 49L221 63L297 44L335 54V75Z" fill="{s["horizon"]}" opacity=".45"/>'
        f'<path fill="{s["horizon"]}" d="M0 74L83 65L108 61V51L132 40L151 50V36H148L157 16L166 36H163V60'
        'L180 66L224 61L234 55L239 36L243 55L248 60L257 51L262 27L267 53L290 57L306 41L310 56L335 39V74Z"/>'
        f'<path stroke="{s["horizon"]}" d="M157 12V24M154 15H160"/>'
        '<path d="M154 50V42L155 39L156 42V50ZM158 50V42L159 39L160 42V50ZM130 56V49L132 47L134 49V56Z" fill="#ffcc83"/></g>'
    )


def centre(w, d):
    return LEFT + w * STEP + CELL / 2, TOP + d * STEP + CELL / 2


def route(cells):
    """Graves in visiting order: week by week, zig-zagging down then up the days."""
    return sorted((c for c in cells if c[2]), key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))


START = (LEFT - 17, TOP + 3 * STEP + CELL / 2)


def timings(path):
    """Seconds at which the reaper reaches each grave, and the loop length."""
    t, out, prev = 1.0, [], START  # 1 s walk-in from the left edge
    for w, d, _ in path:
        here = centre(w, d)
        t += math.dist(prev, here) / SPEED
        out.append(t)
        prev = here
    return out, t + 2.5  # pause before the loop restarts


def build(user, t):
    s = SCENE[t.name]
    total, weeks, cells = calendar(user)
    path = route(cells)
    times, loop = timings(path) if path else ([], 6.0)
    width = LEFT * 2 + max(weeks, 53) * STEP - GAP
    height = TOP + 7 * STEP + 42
    pct = lambda sec: f"{100 * sec / loop:.2f}%"
    g = s["graves"]

    css = (
        "".join(f".l{i + 1}{{fill:{c}}}" for i, c in enumerate(g))
        + f".s{{fill:{s['soul']};opacity:0}}.bat{{opacity:0}}"
    )
    motion = [
        f"""
.g{{animation:reap {loop:.2f}s linear infinite;animation-delay:var(--a)}}
.s{{animation:rise {loop:.2f}s linear infinite;animation-delay:var(--a)}}
.glow{{animation:fl .9s ease-in-out infinite alternate}}
.bat{{opacity:1;animation:fly 14s linear infinite}}
.wing{{transform-box:fill-box;transform-origin:center;animation:flap .35s ease-in-out infinite alternate}}
.fog{{animation:drift 38s ease-in-out infinite alternate}}
@keyframes fl{{from{{opacity:.35}}to{{opacity:.6}}}}
@keyframes flap{{from{{transform:scaleY(1)}}to{{transform:scaleY(-.6)}}}}
@keyframes fly{{from{{transform:translate(390px,0)}}to{{transform:translate({width + 60}px,-14px)}}}}
@keyframes rise{{0%{{opacity:.95;transform:translateY(0)}}{100 * 2.5 / loop:.2f}%{{opacity:0;transform:translateY(-30px)}}100%{{opacity:0}}}}
@keyframes drift{{from{{transform:translateX(-70px)}}to{{transform:translateX(70px)}}}}
"""
    ]
    # Graves share one keyframe per level: flash, ash, then rise again before the next pass.
    for i, c in enumerate(g, 1):
        motion.append(
            f".l{i}{{animation-name:reap{i}}}"
            f"@keyframes reap{i}{{0%{{fill:{s['flash']}}}{90 / loop:.2f}%{{fill:{s['ash']}}}{230 / loop:.2f}%,100%{{fill:{c}}}}}"
        )

    grave = '<path d="M.5 11V4C.5-1 10.5-1 10.5 4V11Z"/>'
    out = [
        "<defs>",
        gradient("sky", s["sky"]),
        gradient("moon", s["moon"]),
        (
            '<linearGradient id="fade"><stop offset=".26" stop-color="white" stop-opacity="0"/>'
            '<stop offset=".78" stop-color="white"/></linearGradient>'
            '<mask id="dusk"><rect width="100%" height="100%" fill="url(#fade)"/></mask>'
            '<radialGradient id="lamp"><stop stop-color="#ff3b52"/><stop offset="1" stop-color="#ff3b52" stop-opacity="0"/></radialGradient>'
            '<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
        ),
        f'<g id="stone">{grave}<circle class="s" cx="5.5" cy="2" r="2.4"/></g>',
        (
            f'<g id="c">{grave}<path d="M5.5 3V9M3.5 5H7.5" stroke="{t.card}" opacity=".72"/>'
            '<circle class="s" cx="5.5" cy="2" r="2.4"/></g>'
        ),
        f'<rect id="e" x=".5" y="1" width="10" height="10" rx="2" fill="{s["soil"]}"/>',
        "</defs>",
        frame(width, height, t),
        f'<g mask="url(#dusk)"><rect x="8" y="8" width="{width - 16}" height="66" fill="url(#sky)"/>',
        horizon(width - 8, s),
        "</g>",
    ]
    for i in range(11):
        out.append(star(width - 435 + i * 37, 18 + (17 * i) % 34, 2 + i % 3, t.gold))
    for y, delay in [(26, 0), (40, 6), (18, 10)]:
        out.append(
            f'<g class="bat" style="animation-delay:-{delay}s"><g transform="translate(0,{y})">'
            f'<path class="wing" d="M0 0Q-5 -4 -10 0Q-6 -1 -4 2ZM0 0Q5 -4 10 0Q6 -1 4 2Z" fill="{s["bat"]}"/>'
            f'<circle r="1.6" fill="{s["bat"]}"/></g></g>'
        )

    # Ground line and the graveyard grid.
    gy = TOP + 7 * STEP + 6
    out.append(f'<path d="M24 74H{width - 24}" stroke="{t.gold}" opacity=".56"/>')
    when = {(w, d): sec for (w, d, _), sec in zip(path, times)}
    for w, d, lv in cells:
        x, y = LEFT + w * STEP, TOP + d * STEP
        if not lv:
            out.append(f'<use href="#e" x="{x}" y="{y}"/>')
        else:
            out.append(
                f'<use href="#{"c" if lv >= 3 else "stone"}" x="{x}" y="{y}" class="g l{lv}" '
                f'style="--a:{when[(w, d)]:.2f}s"/>'
            )

    fy = TOP + 5 * STEP
    for i, (fx, rx, op) in enumerate(
        [(width * 0.2, 160, 0.10), (width * 0.55, 200, 0.08), (width * 0.85, 150, 0.10)]
    ):
        out.append(
            f'<ellipse class="fog" style="animation-delay:-{i * 11}s" cx="{fx:.0f}" cy="{fy + i % 2 * 12}" '
            f'rx="{rx}" ry="14" fill="{s["fog"]}" opacity="{op}" filter="url(#blur)"/>'
        )

    # The reaper: one keyframe per grave so it walks the route at constant speed.
    # Without motion it stands at the gate (the transform attribute), which is a complete frame.
    if path:
        frames = [f"0%{{transform:translate({START[0]}px,{START[1]}px)}}"]
        frames += [
            f"{pct(sec)}{{transform:translate({centre(w, d)[0]:g}px,{centre(w, d)[1]:g}px)}}"
            for (w, d, _), sec in zip(path, times)
        ]
        last = centre(*path[-1][:2])
        frames.append(f"100%{{transform:translate({last[0]:g}px,{last[1]:g}px)}}")
        motion.append(
            f".reaper{{animation:walk {loop:.2f}s linear infinite}}@keyframes walk{{{''.join(frames)}}}"
        )
        out.append(
            f'<g class="reaper" transform="translate({START[0]},{START[1]})">'
            '<circle class="glow" r="30" fill="url(#lamp)" opacity=".45"/>'
            '<g transform="translate(0,-9) scale(1.4)">'
            '<path d="M8 -13V11" stroke="#7d7378" stroke-width="1.3"/>'
            '<path d="M8 -13Q-3 -16 -7 -8Q0 -12 8 -10Z" fill="#cfc6c9"/>'
            '<path d="M0 -11C-5 -11 -6 -6 -6 -2L-8 11L8 11L6 -2C6 -6 5 -11 0 -11Z" '
            f'fill="{s["robe"]}" stroke="#7a1426" stroke-width=".7"/>'
            '<ellipse cy="-4.5" rx="2.6" ry="3.2" fill="#000"/>'
            '<circle cx="-1" cy="-5" r=".7" fill="#ff3b52"/><circle cx="1" cy="-5" r=".7" fill="#ff3b52"/>'
            "</g></g>"
        )

    out.extend(
        [
            text(f"{total:,}", LEFT, 45, 30, t.number, bold=True, width=177),
            text("contributions this year", LEFT, 64, 14, t.text),
            text("Less", 254, 52, 13, t.muted, "end"),
            text("More", 344, 52, 13, t.muted),
        ]
    )
    for i, color in enumerate([s["soil"]] + g):
        out.append(f'<rect x="{263 + i * 16}" y="42" width="11" height="11" rx="2" fill="{color}"/>')
    for w, month in months(user):
        if w < weeks - 1:
            out.append(text(month, LEFT + w * STEP, gy + 13, 13, t.muted))
    desc = f"{total:,} contributions in the last year. Each headstone marks an active day."
    return svg(
        width, height, f"{total:,} contributions in the last year", desc, "".join(out), css, "".join(motion)
    )
