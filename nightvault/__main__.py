"""Draw profile README cards from one GitHub GraphQL call.

    GH_TOKEN=... python3 -m nightvault --user NAME --cards graveyard,folio --out dist
    python3 -m nightvault --demo --cards graveyard,folio,window,candles   # sample account, no token
    python3 -m nightvault --data saved.json                               # offline, from a saved response
    python3 -m nightvault --check                                         # self-test
"""
import argparse, json, os, re, secrets, sys
from . import check, fetch, tokens
from .cards import arch, belfry, candles, epitaph, folio, graveyard, ornaments, plaques, pulse, reliquary, window

CARDS = {"graveyard": graveyard.build, "folio": folio.build, "window": window.build, "candles": candles.build,
         "reliquary": reliquary.build, "plaques": plaques.build, "arch": arch.build, "ornaments": ornaments.build,
         "pulse": pulse.build, "belfry": belfry.build, "epitaph": epitaph.build}
LOGIN = re.compile(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?")


def main():
    ap = argparse.ArgumentParser(prog="nightvault", description="Decorative cards for a GitHub profile README.")
    ap.add_argument("--user", help="GitHub login to draw")
    ap.add_argument("--cards", default="graveyard", help=f"comma list of: {','.join(CARDS)}")
    ap.add_argument("--theme", default="both", choices=["dark", "light", "both"])
    ap.add_argument("--out", default="dist", help="output folder")
    ap.add_argument("--tagline", default="", help="line under your name on the arch header")
    ap.add_argument("--data", help="saved GraphQL response (JSON) instead of calling the API")
    ap.add_argument("--demo", action="store_true", help="draw the built-in sample account")
    ap.add_argument("--check", action="store_true", help="run the self-test")
    a = ap.parse_args()
    if a.check:
        return check.run()

    cards = [c.strip() for c in a.cards.split(",") if c.strip()]
    if not cards or any(c not in CARDS for c in cards):
        sys.exit(f"cards must be a comma list of: {', '.join(CARDS)} (got {a.cards!r})")
    tokens.assert_contrast()

    if a.demo:
        user = check.sample()
    elif a.data:
        with open(a.data, encoding="utf-8") as f:
            user = fetch.unwrap(json.load(f))
    else:
        if not a.user or not LOGIN.fullmatch(a.user):
            sys.exit("--user must be a GitHub login")
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or sys.exit("GH_TOKEN is not set")
        user = fetch.user(a.user, token)

    user["tagline"] = a.tagline
    themes = ["dark", "light"] if a.theme == "both" else [a.theme]
    os.makedirs(a.out, exist_ok=True)
    written = []
    for card in cards:
        for theme in themes:
            # A card returns one SVG, or {part: svg} for several files (plaques, ornaments).
            result = CARDS[card](user, tokens.THEMES[theme])
            if not result:
                print(f"{card}: nothing to draw", file=sys.stderr)
            for part, doc in (result.items() if isinstance(result, dict) else [(None, result)]):
                stem = "-".join(p for p in (card, part, theme if a.theme == "both" else None) if p)
                path = os.path.join(a.out, f"{stem}.svg")
                with open(path, "w", encoding="utf-8") as f:
                    f.write(doc)
                written.append(path)
                print(path)

    if out := os.environ.get("GITHUB_OUTPUT"):
        eof = f"EOF_{secrets.token_hex(8)}"
        with open(out, "a", encoding="utf-8") as f:
            f.write(f"files<<{eof}\n" + "\n".join(written) + f"\n{eof}\n")


if __name__ == "__main__":
    main()
