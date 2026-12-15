# Nightvault Cards

> Working name. Pick the final name and check it is free on GitHub Marketplace before creating the repo (see [Publishing](#publishing)).

A free, MIT-licensed GitHub Action that draws a matching set of README cards from **your own** GitHub data: a graveyard contribution graph, a manuscript stats folio, a stained-glass language window and vigil-candle streak.

It runs in your own workflow with your own token. There is no shared server, so nothing goes down when someone else's free tier runs out.

## Gallery

Rendered from the built-in sample account (`python3 -m nightvault --demo`).

| Dark | Light |
|---|---|
| <img src="docs/graveyard-dark.svg" alt="Graveyard contribution graph, dark"> | <img src="docs/graveyard-light.svg" alt="Graveyard contribution graph, light"> |
| <img src="docs/folio-dark.svg" alt="Stats folio, dark"> | <img src="docs/folio-light.svg" alt="Stats folio, light"> |
| <img src="docs/window-dark.svg" alt="Language window, dark"> | <img src="docs/window-light.svg" alt="Language window, light"> |
| <img src="docs/candles-dark.svg" alt="Streak candles, dark"> | <img src="docs/candles-light.svg" alt="Streak candles, light"> |

| Card | Shows | Motion |
|---|---|---|
| `graveyard` | Last year's contribution calendar. Each day with contributions is a grave, coloured by level. A reaper walks the graves. | Continuous |
| `folio` | Stars earned, commits this year, pull requests, issues, followers. A wax seal shows this year's contributions. | None |
| `window` | Top 5 languages by bytes across your owned, non-fork repos, plus "Other". | None |
| `candles` | Current streak, the last 7 days as lit or snuffed candles, and an altar candle for the longest streak. | Gentle flame sway |

## Quick start

1. In your profile repo (the one named after your username), add `.github/workflows/nightvault.yml`:

   ```yaml
   name: Nightvault cards
   on:
     schedule: [{ cron: "0 0 * * *" }]
     workflow_dispatch:
   permissions:
     contents: write
   jobs:
     draw:
       runs-on: ubuntu-latest
       steps:
         - uses: OWNER/REPO@v1
           with:
             cards: graveyard,folio,window,candles
   ```

2. Run it once from the **Actions** tab (Nightvault cards → Run workflow). It creates an `output` branch holding the SVGs.

3. Add the cards to your `README.md`. Each card is a dark/light pair:

   ```html
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/USER/USER/output/graveyard-dark.svg">
     <img src="https://raw.githubusercontent.com/USER/USER/output/graveyard-light.svg" width="100%" alt="Contribution graph drawn as a graveyard">
   </picture>
   ```

   Repeat for `folio`, `window` and `candles`. Two cards side by side:

   ```html
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/USER/USER/output/folio-dark.svg">
     <img src="https://raw.githubusercontent.com/USER/USER/output/folio-light.svg" width="49%" alt="GitHub stats">
   </picture>
   <picture>
     <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/USER/USER/output/candles-dark.svg">
     <img src="https://raw.githubusercontent.com/USER/USER/output/candles-light.svg" width="49%" alt="Contribution streak">
   </picture>
   ```

   Replace `USER` with your username. Write alt text that says what matters: the images carry information, and screen readers only get the alt.

## Inputs

| Input | Default | Meaning |
|---|---|---|
| `github_user` | repo owner | GitHub login to draw. |
| `token` | `github.token` | Used for the one GraphQL read and the publish push. |
| `cards` | `graveyard` | Comma list of `graveyard`, `folio`, `window`, `candles`. |
| `theme` | `both` | `dark`, `light`, or `both`. `both` writes `NAME-dark.svg` and `NAME-light.svg`; a single theme writes `NAME.svg`. |
| `output_dir` | `dist` | Folder the SVGs are written to. |
| `publish_branch` | `output` | Orphan branch that `output_dir` is force-pushed to. Set `""` to only write files (for example, to commit them yourself). |

**Output:** `files`, a newline-separated list of the written SVGs.

## Accessibility and design rules

- Every text colour is checked against its background on each run. Normal text needs 4.5:1, large text 3:1 (WCAG 1.4.3). A failing pair stops the run.
- Crimson is used for fills, borders and seals, never for text in dark mode (`#B3122E` is only 2.74:1 on GitHub dark).
- Each card has its own opaque background, so its contrast doesn't depend on GitHub's page colour.
- All motion sits inside `@media (prefers-reduced-motion: no-preference)`. With motion off, you get a complete still frame.
- Every SVG has a `<title>` and `<desc>` with the actual numbers, and stays under 60 KB.

## FAQ

**My card didn't update.** GitHub serves README images through its camo image cache. A change can take hours to appear. Check the `output` branch to confirm the new file is there.

**Dark/light picks the wrong one.** `<picture>` with `prefers-color-scheme` follows your OS or browser colour scheme, which is not always the same as your GitHub theme setting.

**Are private contributions counted?** The default token reads public data. Whether private contributions appear when "Include private contributions on my profile" is on has not been tested yet. If yours are missing, open an issue.

**Only some of my languages appear.** Languages and stars are summed over your 100 most-starred owned, non-fork repos.

**Windows or macOS runners?** Not supported in v1. Use `ubuntu-latest`.

**Typing banner?** Not part of this action (it needs a live third-party server). If you use [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg), switch colours with `<picture>`: `color=E8DCC4` (bone) for dark, `color=B3122E` (crimson) for light. A single URL that works on both is `color=D4213D`, which passes only because banner text is large.

## Security

- Inputs reach the scripts only through environment variables, never through `${{ }}` inside `run:`.
- The username is validated and sent as a GraphQL variable.
- The token is never printed. The publish push sends it as a masked header, not in the URL.
- The only network calls are the GitHub API and the push to your own repo.
- No third-party actions run inside this one. Python standard library only, no dependencies.
- `contents: write` is needed only for the publish step. With `publish_branch: ""`, `contents: read` is enough.

## Local development

Needs Python 3.9 or newer. No packages to install.

```bash
python3 -m nightvault --check
```

```bash
python3 -m nightvault --demo --cards graveyard,folio,window,candles --out docs
```

```bash
GH_TOKEN=$(gh auth token) python3 -m nightvault --user YOUR_LOGIN --cards folio --out dist
```

`--check` runs the self-test: reaper route and timing, streak rules, XML validity, the contrast assert, the motion gate and the 60 KB budget, for an empty, a typical and a maxed-out account in both themes. `--demo` draws the built-in sample account without a token. `--data saved.json` draws from a saved GraphQL response.

Layout:

```
action.yml              composite action: draw step, optional publish step
nightvault/__main__.py      CLI
nightvault/fetch.py         the single GraphQL query
nightvault/tokens.py        palette and contrast assert
nightvault/check.py         self-test and sample account
nightvault/cards/           graveyard, folio, window, candles
examples/               workflow to copy into a profile repo
docs/                   gallery images (sample account)
```

## Publishing

Maintainer steps. Each one is done by hand on your account.

1. Pick the name and confirm it is free: search the [Marketplace](https://github.com/marketplace?type=actions) and GitHub users/orgs. Update `name:` in `action.yml` and the title above.
2. Create a **public** repo and push this folder to it. Enable two-factor authentication on your account.
3. Confirm CI is green.
4. Update `CHANGELOG.md`, then tag and move the major tag:

   ```bash
   git tag -a v1.0.0 -m "v1.0.0"
   ```

   ```bash
   git tag -fa v1 -m "v1" v1.0.0
   ```

   ```bash
   git push origin v1.0.0 && git push -f origin v1
   ```

5. **Releases → Draft a new release** for `v1.0.0`, tick **Publish this Action to the GitHub Marketplace**, accept the Marketplace Developer Agreement if asked, pick a category, and publish.

Before each release: `--check` passes, and each card looks right in Chrome, Firefox and Safari, in GitHub light and dark, with reduce-motion on and off, in the GitHub mobile app, and in a grayscale or colour-blindness simulation. Test both a brand-new account and one with a full calendar.

## License

MIT. See [LICENSE](LICENSE).
