"""Belfry: your weekly rhythm. Seven bells hang from one beam; each rope's length is
that weekday's average contributions over the last year, so the bells read like bars
from a shared baseline. The busiest day's bell is gold and named in the heading. Static."""

import datetime as dt

from . import days, svg
from .art import frame, gradient, star, text, title

W, H = 420, 262
BEAM, ROPE_MAX = 90, 65  # zero baseline: rope length is proportional
NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]


def averages(user):
    """Mean contributions per weekday, Sunday first (GitHub's order)."""
    sums, n = [0] * 7, [0] * 7
    for date, c in days(user):
        wd = (dt.date.fromisoformat(date).weekday() + 1) % 7
        sums[wd] += c
        n[wd] += 1
    return [s / k if k else 0 for s, k in zip(sums, n)]


def bell(cx, top, c):
    return (
        f'<path d="M{cx - 4} {top}H{cx + 4}C{cx + 9} {top} {cx + 9} {top + 8} {cx + 10} {top + 14}'
        f"C{cx + 11} {top + 19} {cx + 14} {top + 20} {cx + 14} {top + 22}H{cx - 14}C{cx - 14} {top + 20} "
        f'{cx - 11} {top + 19} {cx - 10} {top + 14}C{cx - 9} {top + 8} {cx - 9} {top} {cx - 4} {top}Z" fill="{c}"/>'
        f'<circle cx="{cx}" cy="{top + 24}" r="2.6" fill="{c}"/>'
    )


def build(user, t):
    avg = averages(user)
    top = max(avg)
    loud = avg.index(top) if top else None
    out = [
        frame(W, H, t),
        title("The belfry", 34, 49, 30, t.text, 195),
        text("Daily average · past year", 34, 70, 13, t.muted),
        text(
            f"Peak · {NAMES[loud]}" if loud is not None else "Silent",
            382,
            47,
            14,
            t.number,
            "end",
            italic=True,
        ),
        f'<path d="M27 {BEAM}H393" stroke="{t.gold}" stroke-width="2"/>',
        "<defs>",
        gradient("bell", ["#79534b", "#d49b73", "#95624a"], True),
        gradient("best", ["#c67a34", "#fff3a7", "#cc7a2b"], True),
        "</defs>",
    ]
    for i, a in enumerate(avg):
        cx = 54 + i * 52
        y = BEAM + (a / top if top else 0) * ROPE_MAX
        hi = i == loud
        out += [
            f'<path d="M{cx} {BEAM}V{y:.1f}" stroke="{t.gold}" stroke-width="1.5"/>',
            star(cx, BEAM, 7, t.number if hi else t.gold),
            bell(cx, round(y, 1), "url(#best)" if hi else "url(#bell)"),
            f'<path d="M{cx - 11} {y + 18:g}h22" stroke="#73412d"/>',
            text(f"{a:.1f}", cx, 201, 15, t.number if hi else t.text, "middle", bold=True, width=48),
            text(NAMES[i][:3], cx, 222, 13, t.number if hi else t.muted, "middle"),
        ]
    desc = "Average contributions per day: " + "; ".join(f"{NAMES[i]} {a:.1f}" for i, a in enumerate(avg))
    return svg(
        W, H, "Weekly rhythm" if loud is None else f"Busiest weekday: {NAMES[loud]}", desc, "".join(out)
    )
