"""Vigil Candles: the streak card. One candle per day of the last week, lit if that day
had contributions, snuffed with a smoke wisp if not. A tall altar candle stands for the
longest streak. Today with no contributions yet is unlit, not snuffed, and does not break
the current streak."""
import datetime as dt
from . import svg, days
from ..tokens import SERIF

W, H = 420, 210
SHELF = 168
FLAME, FLAME_CORE, FLAME_EDGE = "#f6c177", "#fff3c4", "#b0641e"
WAX = {"dark": ("#d9ccb4", "#8a7a6e"), "light": ("#fbf6ea", "#b9a990")}


def streaks(counts):
    """(current, longest). A zero on the last day (today) is 'not yet', not a break."""
    current = 0
    for c in reversed(counts[:-1] if counts and counts[-1] == 0 else counts):
        if not c:
            break
        current += 1
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    return current, longest


def flame(cx, top, i, big=False):
    s = 1.6 if big else 1
    return (f'<g transform="translate({cx},{top - 3}) scale({s})">'
            f'<circle cy="-8" r="12" fill="{FLAME}" opacity=".16"/>'
            f'<path class="fl" style="animation-delay:-{i * .45:.2f}s" d="M0 -16C5 -9 5 -3 0 0C-5 -3 -5 -9 0 -16Z" '
            f'fill="{FLAME}" stroke="{FLAME_EDGE}" stroke-width=".6"/>'
            f'<ellipse cy="-4" rx="1.6" ry="3" fill="{FLAME_CORE}"/></g>')


def build(user, t):
    cal = days(user)
    counts = [c for _, c in cal]
    current, longest = streaks(counts)
    total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    wax, wax_edge = WAX[t.name]
    f = f'font-family="{SERIF}"'

    out = [f'<rect width="{W}" height="{H}" rx="10" fill="{t.card}"/>',
           f'<text x="24" y="44" {f} font-size="13" fill="{t.text}"><tspan font-size="30" font-weight="bold" '
           f'fill="{t.number}">{current}</tspan> day streak</text>',
           f'<text x="24" y="64" {f} font-size="11.5" fill="{t.muted}">{total:,} contributions this year</text>',
           f'<rect x="14" y="{SHELF}" width="{W - 28}" height="6" rx="2" fill="{t.edge}"/>']

    week = cal[-7:]
    for i, (date, n) in enumerate(week):
        cx, top = 36 + i * 38, SHELF - 44
        today = i == len(week) - 1
        out.append(f'<rect x="{cx - 7}" y="{top}" width="14" height="44" rx="2" fill="{wax}" stroke="{wax_edge}"/>'
                   f'<path d="M{cx} {top}v-4" stroke="{t.text}" stroke-width="1.2"/>')
        if n:
            out.append(flame(cx, top, i))
        elif not today:  # snuffed
            out.append(f'<path d="M{cx} {top - 6}c-4 -6 4 -10 0 -16c-3 -4 2 -8 0 -12" fill="none" '
                       f'stroke="{t.muted}" stroke-width="1" opacity=".7"/>')
        label = "today" if today else dt.date.fromisoformat(date).strftime("%a")
        out.append(f'<text x="{cx}" y="{SHELF + 22}" text-anchor="middle" {f} font-size="11" '
                   f'fill="{t.text if today else t.muted}">{label}</text>')

    # Altar candle, one wax drip per week of the longest streak (capped), number printed below.
    cx, top = 350, SHELF - 96
    out.append(f'<rect x="{cx - 15}" y="{top}" width="30" height="96" rx="3" fill="{wax}" stroke="{wax_edge}"/>'
               f'<path d="M{cx} {top}v-5" stroke="{t.text}" stroke-width="1.4"/>')
    for k in range(min(longest // 7 + (1 if longest else 0), 8)):
        dx, dl = -11 + (k * 7) % 24, 8 + (k * 13) % 22
        out.append(f'<path d="M{cx + dx - 2} {top}v{dl}a2 2 0 0 0 4 0v-{dl}Z" fill="{wax}" stroke="{wax_edge}" '
                   f'stroke-width=".6"/>')
    if longest:
        out.append(flame(cx, top - 2, 8, big=True))
    out.append(f'<text x="{cx}" y="{SHELF + 22}" text-anchor="middle" {f} font-size="11" fill="{t.muted}">'
               f'longest <tspan fill="{t.number}" font-weight="bold">{longest}</tspan></text>')

    motion = (".fl{transform-box:fill-box;transform-origin:50% 100%;animation:sway 3s ease-in-out infinite alternate}"
              "@keyframes sway{from{transform:scaleY(.97);opacity:.85}to{transform:scaleY(1.03);opacity:1}}")
    lit = ", ".join(f"{dt.date.fromisoformat(d).strftime('%a')} {'lit' if n else 'unlit'}" for d, n in week)
    desc = f"Current streak {current} days; longest streak {longest} days in the last year. Last 7 days: {lit}."
    return svg(W, H, f"Contribution streak: {current} days", desc, "".join(out), motion=motion)
