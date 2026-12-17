"""Epitaph: one public-domain passage, chosen by the date, so it changes with each
daily run. Centered on a framed leaf. Static.

Every passage is quoted exactly from its first published text. Add one only with its
author, work and year, and check it against a primary source."""

import datetime as dt
import textwrap

from . import days, svg
from .art import frame, rule, text

W = 840
QUOTES = [
    (
        "Once upon a midnight dreary, while I pondered, weak and weary,",
        "Edgar Allan Poe",
        "The Raven",
        1845,
    ),
    (
        (
            "Deep into that darkness peering, long I stood there wondering, fearing,\n"
            "Doubting, dreaming dreams no mortal ever dared to dream before;"
        ),
        "Edgar Allan Poe",
        "The Raven",
        1845,
    ),
    (
        "All that we see or seem\nIs but a dream within a dream.",
        "Edgar Allan Poe",
        "A Dream Within a Dream",
        1849,
    ),
    (
        "And Darkness and Decay and the Red Death held illimitable dominion over all.",
        "Edgar Allan Poe",
        "The Masque of the Red Death",
        1842,
    ),
    ("Out—out are the lights—out all!", "Edgar Allan Poe", "The Conqueror Worm", 1843),
    ("Listen to them, the children of the night. What music they make!", "Bram Stoker", "Dracula", 1897),
    ("Beware; for I am fearless, and therefore powerful.", "Mary Shelley", "Frankenstein", 1818),
    (
        "Whatever our souls are made of, his and mine are the same.",
        "Emily Brontë",
        "Wuthering Heights",
        1847,
    ),
    (
        "Darkling I listen; and, for many a time\nI have been half in love with easeful Death,",
        "John Keats",
        "Ode to a Nightingale",
        1819,
    ),
]


def pick(user):
    cal = days(user)
    today = dt.date.fromisoformat(cal[-1][0]) if cal else dt.date.today()
    return QUOTES[today.toordinal() % len(QUOTES)]


def build(user, t):
    quote, author, work, year = pick(user)
    lines = [ln for verse in quote.split("\n") for ln in textwrap.wrap(verse, 60)]
    h = 118 + len(lines) * 28
    out = [frame(W, h, t), rule(420, 31, 106, t)]
    for i, line in enumerate(lines):
        out.append(text(line, 420, 72 + i * 28, 22, t.text, "middle", italic=True, width=680))
    out.append(text(f"{author}  ·  {work}  ·  {year}", 420, h - 36, 15, t.number, "middle", width=680))
    return svg(W, h, f"{author}, {work}", quote.replace("\n", " / "), "".join(out))
