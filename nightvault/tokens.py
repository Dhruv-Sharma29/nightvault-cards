"""One palette for every card, and the WCAG contrast assert that guards it.

Crimson and oxblood are fills, borders and seals only. Dark-mode text is bone,
numbers are candlelight; light-mode text is ink, numbers are deep red.
Every card draws its own opaque background, so contrast never depends on GitHub's page colour.
"""

from types import SimpleNamespace as NS

SERIF = "Georgia,'Times New Roman',serif"

DARK = NS(
    name="dark",
    card="#18131e",
    edge="#835968",
    text="#fff0d6",
    muted="#c9b7be",
    number="#ffda91",
    accent="#fa7785",
    gold="#dcb377",
    ash="#392937",
    well="#100f19",
)
LIGHT = NS(
    name="light",
    card="#f9efdc",
    edge="#ad8064",
    text="#321e2a",
    muted="#6c5154",
    number="#87233b",
    accent="#aa2947",
    gold="#825522",
    ash="#deccb0",
    well="#f0dfc2",
)
THEMES = {"dark": DARK, "light": LIGHT}

# Wax seal on the folio: same in both themes.
SEAL, SEAL_TEXT = "#86213c", "#fff0d6"


def luminance(hex_):
    def chan(v):
        v /= 255
        return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_.lstrip("#")[i : i + 2], 16) for i in (0, 2, 4))
    return 0.2126 * chan(r) + 0.7152 * chan(g) + 0.0722 * chan(b)


def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + 0.05) / (lo + 0.05)


def text_pairs():
    """(foreground, background, is_large_text) for every text role the cards use."""
    pairs = [(SEAL_TEXT, SEAL, False)]
    for t in THEMES.values():
        pairs += [
            (t.text, t.card, False),
            (t.muted, t.card, False),
            (t.number, t.card, False),
            (t.gold, t.card, False),
            (t.accent, t.card, False),
        ]
    from .cards.graveyard import SCENE  # graveyard text sits on its own ground colour

    pairs += [(s["text"], s["ground"], False) for s in SCENE.values()]
    return pairs


def assert_contrast(pairs=None):
    """Fail below 4.5:1, or 3:1 for large text (WCAG 1.4.3)."""
    for fg, bg, large in pairs or text_pairs():
        need, got = (3.0 if large else 4.5), contrast(fg, bg)
        assert got >= need, f"contrast {fg} on {bg} is {got:.2f}:1, needs {need}:1"
