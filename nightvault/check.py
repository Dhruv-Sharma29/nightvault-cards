"""Self-test: `python3 -m nightvault --check`. Covers the reaper route, streak rules,
XML validity, contrast, the motion gate and the 60 KB size budget, for an empty,
a typical and a maxed-out account, in both themes."""

import datetime as dt
import xml.etree.ElementTree as ET
from random import Random

from . import tokens
from .cards import belfry, candles, epitaph, graveyard, reliquary, window
from .cards.art import ems

BUDGET = 60_000
LEVEL = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]


def sample(kind="typical"):
    """A synthetic account: 'empty', 'typical' or 'busy' (every day at the top level)."""
    end = dt.date(2026, 12, 14)
    start = end - dt.timedelta(days=(end - dt.date(2025, 12, 14)).days + (end.weekday() + 1) % 7)
    weeks, day = [], start
    rng = Random(17)
    while day <= end:
        i = (day - start).days
        typical = (
            rng.randrange(1, 12) if rng.random() < (0.4, 0.75, 0.88, 0.68, 0.76, 0.58, 0.32)[i % 7] else 0
        )
        if (end - day).days < 7:
            typical = [4, 0, 3, 8, 7, 5, 2][6 - (end - day).days]
        n = {"empty": 0, "busy": 20}.get(kind, typical)
        level = 0 if not n else 4 if kind == "busy" else min(4, 1 + n // 3)
        if i % 7 == 0:
            weeks.append({"contributionDays": []})
        weeks[-1]["contributionDays"].append(
            {
                "date": day.isoformat(),
                "weekday": i % 7,
                "contributionCount": n,
                "contributionLevel": LEVEL[level],
            }
        )
        day += dt.timedelta(days=1)
    total = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    langs = (
        []
        if kind == "empty"
        else [
            ("Python", 520_000),
            ("TypeScript", 210_000),
            ("Swift", 96_000),
            ("Shell", 30_000),
            ("C", 22_000),
            ("HTML", 9_000),
            ("Dockerfile", 2_000),
        ]
    )
    return {
        "login": "rowanvale",
        "name": None if kind == "empty" else "Rowan Vale",
        "followers": {"totalCount": 0 if kind == "empty" else 128},
        "pullRequests": {"totalCount": 0 if kind == "empty" else 342},
        "issues": {"totalCount": 0 if kind == "empty" else 57},
        "tagline": "" if kind == "empty" else "Building tools for the small hours",
        "pinnedItems": {
            "nodes": []
            if kind == "empty"
            else [
                {
                    "name": "lantern-cli",
                    "description": "A terminal log viewer that highlights errors and remembers where you left off.",
                    "stargazerCount": 1234,
                    "forkCount": 56,
                    "primaryLanguage": {"name": "Rust"},
                },
                {
                    "name": "grimoire",
                    "description": "A local notebook for collecting code snippets, shell commands and shortcuts.",
                    "stargazerCount": 82,
                    "forkCount": 7,
                    "primaryLanguage": {"name": "Python"},
                },
            ]
        },
        "repositories": {
            "totalCount": 2,
            "nodes": [
                {"stargazerCount": 0 if kind == "empty" else 82, "languages": {"edges": []}},
                {
                    "stargazerCount": 0 if kind == "empty" else 1234,
                    "languages": {"edges": [{"size": s, "node": {"name": n}} for n, s in langs]},
                },
            ],
        },
        "contributionsCollection": {
            "totalCommitContributions": total,
            "restrictedContributionsCount": 0,
            "contributionCalendar": {"totalContributions": total, "weeks": weeks},
        },
    }


def run():
    from .__main__ import CARDS

    # Reaper: two graves in week 0 walked downward, two in week 1 walked upward.
    path = graveyard.route([(0, 1, 1), (0, 5, 3), (1, 2, 2), (1, 6, 4), (1, 0, 0)])
    assert [(w, d) for w, d, _ in path] == [(0, 1), (0, 5), (1, 6), (1, 2)], path
    times, loop = graveyard.timings(path)
    assert times == sorted(times) and loop > times[-1]

    # Streaks: today at zero is "not yet", yesterday at zero breaks it.
    assert candles.streaks([1, 1, 0, 2, 3, 0]) == (2, 2)
    assert candles.streaks([1, 1, 1, 0, 4]) == (1, 3)
    assert candles.streaks([0, 0, 0]) == (0, 0)
    assert candles.streaks([]) == (0, 0)

    # Relic tiers: thresholds are inclusive.
    assert [tier for *_, tier in reliquary.relics(sample("empty"))] == [0] * 6
    assert next(tier for *_, tier in reliquary.relics(sample("typical"))) == 3  # 1,316 stars is gold

    # Window colour follows the language, whatever its rank.
    langs = ["Python", "Swift", "TypeScript", "Go", "Other"]
    assert window.colours(langs, "ABCD", "G") == window.colours(langs[::-1], "ABCD", "G")
    assert window.colours(langs, "ABCD", "G")["Other"] == "G"

    # Belfry: Sunday first; the typical sample is non-zero, the empty one silent.
    assert len(belfry.averages(sample())) == 7 and max(belfry.averages(sample("empty"))) == 0

    # Epitaph: one passage per day, changing day to day.
    picks = {epitaph.pick(sample())}
    shifted = sample()
    shifted["contributionsCollection"]["contributionCalendar"]["weeks"][-1]["contributionDays"].pop()
    picks.add(epitaph.pick(shifted))
    assert len(picks) == 2 and all(len(q) == 4 for q in epitaph.QUOTES)

    # Text width estimate vs Georgia measured in a browser (266 px at 14 px). Too low and
    # labels overflow their space; too high and they shrink for nothing.
    assert 1.0 <= ems("A terminal log viewer that highlights errors") * 14 / 266 <= 1.12

    tokens.assert_contrast()
    try:  # the assert itself must catch a known failure: crimson on GitHub dark is 2.74:1
        tokens.assert_contrast([("#b3122e", "#0d1117", False)])
        raise SystemExit("contrast assert let #b3122e on #0d1117 through")
    except AssertionError:
        pass

    for kind in ("empty", "typical", "busy"):
        user = sample(kind)
        if kind == "busy":
            user.update(name="A & B <3", tagline="山" * 70)
            user["pinnedItems"]["nodes"][0].update(description="A & B <3 " * 30)
            user["pinnedItems"]["nodes"][1].update(description=None, primaryLanguage=None)
        for name, build in CARDS.items():
            for theme in tokens.THEMES.values():
                result = build(user, theme)
                docs = result if isinstance(result, dict) else {None: result}
                assert docs or (name == "plaques" and kind == "empty"), f"{name}/{kind} drew nothing"
                for part, doc in docs.items():
                    where = f"{name}/{part}/{theme.name}/{kind}"
                    tree = ET.fromstring(doc)
                    ids = [el.attrib["id"] for el in tree.iter() if "id" in el.attrib]
                    assert len(ids) == len(set(ids)), f"{where}: duplicate ids"
                    for el in tree.iter():
                        if "href" in el.attrib:
                            assert el.attrib["href"] in {"#" + key for key in ids}, where
                    assert len(doc.encode()) < BUDGET, f"{where} is {len(doc.encode())} bytes"
                    assert "<script" not in doc and "<foreignObject" not in doc, where
                    assert "textLength" not in doc, f"{where}: textLength stretches short lines"
                    style = doc.split("<style>", 1)[1].split("</style>", 1)[0]
                    assert "animation" not in style.split("@media", 1)[0], (
                        f"{where}: motion outside reduced-motion gate"
                    )
    print("ok")
