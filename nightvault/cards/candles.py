"""Seven vigil candles and one altar candle for the longest streak."""

import datetime as dt

from . import days, pointed, svg
from .art import frame, glow, gradient, text, title

W, H = 420, 262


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


def candle(x, base, height, active, i, t, today=False, altar=False):
    scale = 1.55 if altar else 1
    h = height / scale
    top = base - height
    out = [
        f'<g transform="translate({x} {top}) scale({scale})">',
        (
            f'<rect x="-8" width="16" height="{h:.2f}" rx="3" fill="url(#wax)" stroke="#9b7051"/>'
            '<path d="M-8 1Q0-2 8 1V9Q6 14 5 9V7Q4 5 3 8V19Q1 23 0 19V11Q-2 8-4 12V14Q-7 17-8 12Z" fill="#fff3d0" stroke="#bb885d" stroke-width=".5"/>'
            '<ellipse rx="8" ry="2" fill="#ffe8b2"/><path d="M0 1L-1-6" stroke="#6a3829" stroke-width="1.6"/>'
        ),
    ]
    if active:
        out += [
            '<circle cy="-12" r="33" fill="url(#fire)"/>',
            (
                f'<g class="fl" style="animation-delay:-{i * 0.43:.2f}s">'
                '<path d="M0-3C-12-7 0-18-2-27C8-14 7-6 0-3" fill="#ff9837" stroke="#ffca5b"/>'
                '<path d="M0-3Q-5-6 0-18Q6-5 0-3" fill="#ffffdb"/></g>'
            ),
        ]
    elif not today:
        out.append(f'<path d="M0-6C-11-15 8-18-2-29" fill="none" stroke="{t.muted}" opacity=".7"/>')
    out.append(f'<path d="M-12 {h - 4:g}h24l-3 5H-9Z" fill="url(#brass)"/></g>')
    return "".join(out)


def build(user, t):
    cal = days(user)
    current, longest = streaks([c for _, c in cal])
    total = user["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    out = [
        frame(W, H, t),
        "<defs>",
        glow("fire", "#ff9728", 0.58),
        gradient("wax", ["#ae775e", "#fff2c6", "#f6d595", "#a06d50"], True),
        gradient("brass", ["#7a4a30", "#ffc577", "#8c5033"], True),
        "</defs>",
        title("Vigil candles", 34, 49, 30, t.text, 242),
        text(
            f"{current} day" + ("" if current == 1 else "s") + " unbroken", 35, 79, 20, t.number, bold=True
        ),
        text(f"{total:,} contributions this year", 35, 100, 13, t.muted),
        f'<path d="{pointed(301, 387, 97, 202)}" fill="{t.well}" stroke="{t.edge}"/>',
        f'<path d="M29 204H391" stroke="{t.gold}" stroke-width="2"/>',
    ]
    week = cal[-7:]
    for i, (date, n) in enumerate(week):
        x = 45 + i * 38
        today = i == len(week) - 1
        out += [
            candle(x, 201, 43 + (i * 7) % 18, n, i, t, today),
            text(
                "Today" if today else dt.date.fromisoformat(date).strftime("%a"),
                x,
                229,
                12,
                t.number if today else t.muted,
                "middle",
                bold=today,
            ),
        ]
    out += [
        candle(344, 201, 93, longest, 8, t, altar=True),
        text(f"Best · {longest}", 344, 229, 13, t.number, "middle", bold=True),
    ]
    motion = (
        ".fl{transform-box:fill-box;transform-origin:50% 100%;animation:sway 2s ease-in-out infinite alternate}"
        "@keyframes sway{from{transform:skewX(-6deg) scaleY(.92);opacity:.85}to{transform:skewX(6deg) scaleY(1.05)}}"
    )
    lit = ", ".join(f"{d} {'lit' if n else 'unlit'}" for d, n in week)
    desc = f"Current streak {current} days, best {longest} days in the last year. Last 7 days: {lit}."
    return svg(W, H, f"Contribution streak: {current} days", desc, "".join(out), motion=motion)
