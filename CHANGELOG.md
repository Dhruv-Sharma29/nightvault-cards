# Changelog

## v1 (2026-12-17)

First release, published on the GitHub Marketplace.

- Eleven cards: `graveyard`, `arch`, `folio`, `window`, `candles`, `pulse`, `belfry`, `reliquary`, `plaques` (one per pinned repo), `epitaph` (a daily public-domain passage) and `ornaments` (four dividers).
- Dark and light SVG for every card, each with its own opaque background, a title and a description.
- Text contrast checked on every run (4.5:1); motion only when reduced motion is off; each SVG under 60 KB.
- Display lettering from Pirata One outlines (SIL OFL 1.1), with system serif fallback for long names and other scripts.
- Language colours validated for colour-blind separation in both themes; a language keeps its colour when ranks change.
- Inputs: `github_user`, `token`, `cards`, `tagline`, `theme`, `output_dir`, `publish_branch`. Output: `files`.
- One GraphQL query, Python standard library only, no third-party actions; publishes to an orphan branch with plain `git`.
- `--check` self-test, `--demo` sample account and a CI workflow that runs the action end to end.
