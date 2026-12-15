"""Self-test: `python3 -m nightvault --check`. Covers the reaper route, streak rules,
XML validity, contrast, the motion gate and the 60 KB size budget, for an empty,
a typical and a maxed-out account, in both themes."""
import datetime as dt
import xml.etree.ElementTree as ET
from . import tokens
from .cards import graveyard, candles

BUDGET = 60_000
LEVEL = ["NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE"]


def sample(kind="typical"):
    """A synthetic account: 'empty', 'typical' or 'busy' (every day at the top level)."""
    end = dt.date(2026, 12, 14)
    start = end - dt.timedelta(days=(end - dt.date(2025, 12, 14)).days + (end.weekday() + 1) % 7)
    weeks, day = [], start
    while day <= end:
        i = (day - start).days
        n = {"empty": 0, "busy": 20}.get(kind, (i * 37 % 11) if i % 5 else 0)
        level = 0 if not n else 4 if kind == "busy" else min(4, 1 + n // 3)
        if i % 7 == 0:
            weeks.append({"contributionDays": []})
        weeks[-1]["contributionDays"].append({"date": day.isoformat(), "weekday": i % 7,
                                              "contributionCount": n, "contributionLevel": LEVEL[level]})
        day += dt.timedelta(days=1)
    total = sum(d["contributionCount"] for w in weeks for d in w["contributionDays"])
    langs = [] if kind == "empty" else [("Python", 520_000), ("TypeScript", 210_000), ("Swift", 96_000),
                                        ("Shell", 30_000), ("C", 22_000), ("HTML", 9_000), ("Dockerfile", 2_000)]
    return {
        "login": "sexton", "name": None if kind == "empty" else "Sample Sexton & Co <3",
        "followers": {"totalCount": 0 if kind == "empty" else 128},
        "pullRequests": {"totalCount": 0 if kind == "empty" else 342},
        "issues": {"totalCount": 0 if kind == "empty" else 57},
        "repositories": {"totalCount": 1, "nodes": [{"stargazerCount": 0 if kind == "empty" else 1234, "languages": {
            "edges": [{"size": s, "node": {"name": n}} for n, s in langs]}}]},
        "contributionsCollection": {"totalCommitContributions": total, "restrictedContributionsCount": 0,
                                    "contributionCalendar": {"totalContributions": total, "weeks": weeks}},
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

    tokens.assert_contrast()
    try:  # the assert itself must catch a known failure: crimson on GitHub dark is 2.74:1
        tokens.assert_contrast([("#b3122e", "#0d1117", False)])
        raise SystemExit("contrast assert let #b3122e on #0d1117 through")
    except AssertionError:
        pass

    for kind in ("empty", "typical", "busy"):
        user = sample(kind)
        for name, build in CARDS.items():
            for theme in tokens.THEMES.values():
                doc = build(user, theme)
                where = f"{name}/{theme.name}/{kind}"
                ET.fromstring(doc)  # well-formed XML, user strings escaped
                assert len(doc.encode()) < BUDGET, f"{where} is {len(doc.encode())} bytes"
                assert "<script" not in doc and "<foreignObject" not in doc, where
                style = doc.split("<style>", 1)[1].split("</style>", 1)[0]
                assert "animation" not in style.split("@media", 1)[0], f"{where}: motion outside reduced-motion gate"
    print("ok")
