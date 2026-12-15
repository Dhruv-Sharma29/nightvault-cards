"""Contribution calendar as a night graveyard walked by a reaper.

Every day with contributions is a grave, coloured by GitHub's contribution level.
The reaper visits the graves week by week; as it passes, a soul rises and the grave
goes to ash, then rises again before the reaper comes back on the next loop.
Each grave is one <use> of a shared symbol, so a full year stays under the 60 KB budget.
"""
import math
from . import svg
from ..tokens import SERIF

LEVELS = {"FIRST_QUARTILE": 1, "SECOND_QUARTILE": 2, "THIRD_QUARTILE": 3, "FOURTH_QUARTILE": 4}
CELL, GAP = 11, 4
STEP = CELL + GAP
LEFT, TOP = 22, 58          # grid origin inside the scene
SPEED = 80                  # reaper speed, px per second

SCENE = {
    "dark": dict(sky=("#140a10", "#07060a"), ground="#0d0a0e", soil="#17131a", ash="#2b2427",
                 flash="#ff8a9a", graves=["#4a1019", "#7a1426", "#b3122e", "#e0334f"], star="#e8dcc4",
                 bat="#4a3a40", fog="#cbb9c0", moon=("#f3e6d8", "#c9a99a"), robe="#0a0709",
                 soul="#f3e6d8", text="#a8999c"),
    "light": dict(sky=("#f2e8d5", "#e2d1b4"), ground="#d6c3a1", soil="#c4ad86", ash="#b5a392",
                  flash="#e5485f", graves=["#e7a3ad", "#cf5b6c", "#a3172f", "#5c0a14"], star="#8a7a6e",
                  bat="#6b5a60", fog="#fffaf0", moon=("#fffaf0", "#d9c6b4"), robe="#1b1418",
                  soul="#ffffff", text="#4a3a3e"),
}


def calendar(user):
    cal = user["contributionsCollection"]["contributionCalendar"]
    cells = [(w, d["weekday"], LEVELS.get(d["contributionLevel"], 0))
             for w, week in enumerate(cal["weeks"]) for d in week["contributionDays"]]
    return cal["totalContributions"], len(cal["weeks"]), cells


def centre(w, d):
    return LEFT + w * STEP + CELL / 2, TOP + d * STEP + CELL / 2


def route(cells):
    """Graves in visiting order: week by week, zig-zagging down then up the days."""
    return sorted((c for c in cells if c[2]), key=lambda c: (c[0], c[1] if c[0] % 2 == 0 else -c[1]))


START = (LEFT - 20, TOP + 3 * STEP + CELL / 2)


def timings(path):
    """Seconds at which the reaper reaches each grave, and the loop length."""
    t, out, prev = 1.0, [], START   # 1 s walk-in from the left edge
    for w, d, _ in path:
        here = centre(w, d)
        t += math.dist(prev, here) / SPEED
        out.append(t)
        prev = here
    return out, t + 2.5             # pause before the loop restarts


def build(user, t):
    s = SCENE[t.name]
    total, weeks, cells = calendar(user)
    path = route(cells)
    times, loop = timings(path) if path else ([], 6.0)
    width = LEFT * 2 + weeks * STEP - GAP
    height = TOP + 7 * STEP + 34
    pct = lambda sec: f"{100 * sec / loop:.2f}%"
    g = s["graves"]

    css = "".join(f".l{i + 1}{{fill:{c}}}" for i, c in enumerate(g)) + \
        f".s{{fill:{s['soul']};opacity:0}}.bat{{opacity:0}}"
    motion = [f"""
.g{{animation:reap {loop:.2f}s linear infinite}}
.s{{animation:rise {loop:.2f}s linear infinite;animation-delay:inherit}}
.f{{transform-box:fill-box;transform-origin:50% 100%;animation:flick .6s ease-in-out infinite alternate;animation-delay:inherit}}
.star{{animation:tw 3s ease-in-out infinite}}
.glow{{animation:fl .9s ease-in-out infinite alternate}}
.bat{{opacity:1;animation:fly 14s linear infinite}}
.wing{{transform-box:fill-box;transform-origin:center;animation:flap .35s ease-in-out infinite alternate}}
.fog{{animation:drift 38s ease-in-out infinite alternate}}
@keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:.9}}}}
@keyframes fl{{from{{opacity:.35}}to{{opacity:.6}}}}
@keyframes flap{{from{{transform:scaleY(1)}}to{{transform:scaleY(-.6)}}}}
@keyframes fly{{from{{transform:translate(-60px,0)}}to{{transform:translate({width + 60}px,-14px)}}}}
@keyframes rise{{0%{{opacity:.95;transform:translateY(0)}}{100 * 2.5 / loop:.2f}%{{opacity:0;transform:translateY(-30px)}}100%{{opacity:0}}}}
@keyframes drift{{from{{transform:translateX(-70px)}}to{{transform:translateX(70px)}}}}
@keyframes flick{{from{{transform:scale(1,1);opacity:.85}}to{{transform:scale(.8,1.25);opacity:1}}}}"""]
    # Graves share one keyframe per level: flash, ash, then rise again before the next pass.
    for i, c in enumerate(g, 1):
        motion.append(f".l{i}{{animation-name:reap{i}}}"
                      f"@keyframes reap{i}{{0%{{fill:{s['flash']}}}1.5%,80%{{fill:{s['ash']}}}90%,100%{{fill:{c}}}}}")

    grave = 'd="M1 11V4Q1 0 5.5 0Q10 0 10 4V11Z"'
    out = ["<defs>",
           f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{s["sky"][0]}"/>'
           f'<stop offset="1" stop-color="{s["sky"][1]}"/></linearGradient>',
           f'<radialGradient id="moon" cx=".4" cy=".4"><stop offset="0" stop-color="{s["moon"][0]}"/>'
           f'<stop offset="1" stop-color="{s["moon"][1]}"/></radialGradient>',
           '<radialGradient id="lamp"><stop offset="0" stop-color="#ff3b52" stop-opacity=".9"/>'
           '<stop offset="1" stop-color="#ff3b52" stop-opacity="0"/></radialGradient>',
           '<filter id="blur" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>',
           # t: grave + soul; c: grave + soul + candle (levels 3-4); e: empty plot.
           f'<symbol id="t" overflow="visible"><path {grave}/><circle class="s" cx="5.5" cy="2" r="2.4"/></symbol>',
           f'<symbol id="c" overflow="visible"><path {grave}/><circle class="s" cx="5.5" cy="2" r="2.4"/>'
           '<circle cx="5.5" cy="-4" r="5" fill="#ff8a3d" opacity=".18"/>'
           '<rect x="4.6" y="-3" width="1.8" height="3.2" fill="#e8dcc4"/>'
           '<ellipse class="f" cx="5.5" cy="-4.6" rx="1.1" ry="2" fill="#ffb347"/></symbol>',
           f'<symbol id="e" overflow="visible"><rect x="2" y="7" width="{CELL - 4}" height="3" rx="1.5" '
           f'fill="{s["soil"]}"/></symbol>',
           "</defs>",
           f'<rect width="{width}" height="{height}" rx="10" fill="url(#sky)"/>']

    # Sky: moon, stars, bats.
    out.append(f'<circle cx="{width - 52}" cy="28" r="16" fill="url(#moon)"/>'
               f'<circle cx="{width - 45}" cy="24" r="14" fill="{s["sky"][0]}" opacity=".55"/>')
    for i, (sx, sy) in enumerate([(60, 14), (140, 30), (230, 12), (330, 26), (420, 10), (510, 32),
                                  (600, 16), (690, 34), (760, 12)]):
        if sx < width - 80:
            out.append(f'<circle class="star" cx="{sx}" cy="{sy}" r="1" fill="{s["star"]}" '
                       f'style="animation-delay:{i * 0.37:.2f}s"/>')
    for y, delay in [(26, 0), (40, 6), (18, 10)]:
        out.append(f'<g class="bat" style="animation-delay:-{delay}s"><g transform="translate(0,{y})">'
                   f'<path class="wing" d="M0 0Q-5 -4 -10 0Q-6 -1 -4 2ZM0 0Q5 -4 10 0Q6 -1 4 2Z" fill="{s["bat"]}"/>'
                   f'<circle r="1.6" fill="{s["bat"]}"/></g></g>')

    # Ground line and the graveyard grid.
    gy = TOP + 7 * STEP + 6
    out.append(f'<path d="M0 {gy}Q{width / 4} {gy - 5} {width / 2} {gy}T{width} {gy}V{height}H0Z" '
               f'fill="{s["ground"]}"/>')
    when = {(w, d): sec for (w, d, _), sec in zip(path, times)}
    for w, d, lv in cells:
        x, y = LEFT + w * STEP, TOP + d * STEP
        if not lv:
            out.append(f'<use href="#e" x="{x}" y="{y}"/>')
        else:
            out.append(f'<use href="#{"c" if lv >= 3 else "t"}" x="{x}" y="{y}" class="g l{lv}" '
                       f'style="animation-delay:{when[(w, d)]:.2f}s"/>')

    fy = TOP + 5 * STEP
    for i, (fx, rx, op) in enumerate([(width * .2, 160, .10), (width * .55, 200, .08), (width * .85, 150, .10)]):
        out.append(f'<ellipse class="fog" style="animation-delay:-{i * 11}s" cx="{fx:.0f}" cy="{fy + i % 2 * 12}" '
                   f'rx="{rx}" ry="14" fill="{s["fog"]}" opacity="{op}" filter="url(#blur)"/>')

    # The reaper: one keyframe per grave so it walks the route at constant speed.
    # Without motion it stands at the gate (the transform attribute), which is a complete frame.
    if path:
        frames = [f"0%{{transform:translate({START[0]}px,{START[1]}px)}}"]
        frames += [f"{pct(sec)}{{transform:translate({centre(w, d)[0]:g}px,{centre(w, d)[1]:g}px)}}"
                   for (w, d, _), sec in zip(path, times)]
        last = centre(*path[-1][:2])
        frames.append(f"100%{{transform:translate({last[0]:g}px,{last[1]:g}px)}}")
        motion.append(f".reaper{{animation:walk {loop:.2f}s linear infinite}}@keyframes walk{{{''.join(frames)}}}")
        out.append(f'<g class="reaper" transform="translate({START[0]},{START[1]})">'
                   '<circle class="glow" r="30" fill="url(#lamp)" opacity=".45"/>'
                   '<g transform="translate(0,-9) scale(1.4)">'
                   '<path d="M8 -13V11" stroke="#7d7378" stroke-width="1.3"/>'
                   '<path d="M8 -13Q-3 -16 -7 -8Q0 -12 8 -10Z" fill="#cfc6c9"/>'
                   '<path d="M0 -11C-5 -11 -6 -6 -6 -2L-8 11L8 11L6 -2C6 -6 5 -11 0 -11Z" '
                   f'fill="{s["robe"]}" stroke="#7a1426" stroke-width=".7"/>'
                   '<ellipse cy="-4.5" rx="2.6" ry="3.2" fill="#000"/>'
                   '<circle cx="-1" cy="-5" r=".7" fill="#ff3b52"/><circle cx="1" cy="-5" r=".7" fill="#ff3b52"/>'
                   "</g></g>")

    out.append(f'<text x="{LEFT}" y="{height - 10}" fill="{s["text"]}" font-family="{SERIF}" font-size="11" '
               f'font-style="italic">{total:,} souls gathered this year</text>')
    desc = (f"GitHub contribution graph drawn as a graveyard: {total:,} contributions in the last year. "
            "Each grave is a day with contributions; darker or brighter graves mean more.")
    return svg(width, height, f"{total:,} contributions in the last year", desc, "\n".join(out), css,
               "".join(motion))
