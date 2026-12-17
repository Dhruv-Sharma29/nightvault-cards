"""Crypt Pulse: contributions per day over the last 30 days as one line, with the
busiest day marked and labelled. Fills the slot of the old activity-graph service.
The line draws itself once (2.4 s) when motion is allowed; the still frame is complete."""

import datetime as dt

from . import days, svg
from .art import frame, gradient, star, text, title

W, H = 420, 262
L, R, TOP, BASE = 34, 386, 104, 202


def label(date):
    d = dt.date.fromisoformat(date)
    return f"{d.day} {d:%b}"


def build(user, t):
    recent = days(user)[-30:]
    counts = [c for _, c in recent]
    total, peak = sum(counts), max(counts, default=0)
    step = (R - L) / max(len(recent) - 1, 1)
    pts = [(L + i * step, BASE - (c / peak if peak else 0) * (BASE - TOP)) for i, c in enumerate(counts)]
    line = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    out = [
        frame(W, H, t),
        title("Crypt pulse", 34, 49, 30, t.text, 205),
        text(f"{total:,} contributions", 382, 46, 16, t.number, "end", bold=True, width=162),
        text("Last 30 days", 382, 66, 13, t.muted, "end"),
        "<defs>",
        gradient("pool", [t.accent, t.card]),
        "</defs>",
    ]
    for j in range(4):
        y = BASE - j * (BASE - TOP) / 3
        out.append(f'<path d="M{L} {y:g}H{R}" stroke="{t.edge}" opacity=".65" stroke-dasharray="2 3"/>')
    if pts:
        out.append(
            f'<path d="{line}L{R} {BASE}L{L} {BASE}Z" fill="url(#pool)" opacity=".44"/>'
            f'<path d="{line}" stroke="{t.accent}" fill="none" opacity=".68" stroke-width="1.5"/>'
            f'<path class="ln" d="{line}" pathLength="1" fill="none" stroke="{t.accent}" stroke-width="2.2" '
            f'stroke-linejoin="round" stroke-linecap="round"/>'
        )
    if peak:
        i = counts.index(peak)
        x, y = pts[i]
        anchor = "start" if x < L + 70 else "end" if x > R - 70 else "middle"
        out += [
            f'<circle cx="{x:.2f}" cy="{y}" r="7" fill="{t.card}"/>',
            star(x, y, 9, t.number),
            text(f"{peak} on {label(recent[i][0])}", x, y - 14, 13, t.number, anchor),
        ]
    labels = {0: "start", len(recent) // 2: "middle", len(recent) - 1: "end"}
    if len(recent) == 1:
        labels = {0: "start"}
    if recent:
        for i, anchor in labels.items():
            out.append(text(label(recent[i][0]), L + i * step, BASE + 24, 13, t.muted, anchor))
    motion = ".ln{stroke-dasharray:1;animation:draw 2.4s ease-out both}@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
    desc = (
        f"{total} contributions from {label(recent[0][0])} to {label(recent[-1][0])}, busiest day "
        f"{label(recent[counts.index(peak)][0])} with {peak}."
        if peak
        else "No contributions in the last 30 days."
    )
    return svg(W, H, "Contributions in the last 30 days", desc, "".join(out), motion=motion)
