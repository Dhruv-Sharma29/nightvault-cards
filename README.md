# Nightvault Cards

A moonlit abbey, a graveyard of contributions and a rose window of code. The cards use your GitHub data and work as standalone SVGs in a profile README.

Available on the [GitHub Marketplace](https://github.com/marketplace/actions/nightvault-cards). Each user runs it in their own workflow with their own token, so there is no shared server to go down.

The gallery uses the fictional account **Rowan Vale** and follows your system colour scheme. [Browse all light and dark SVGs](docs/).

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/arch-dark.svg"><img src="docs/arch-light.svg" width="100%" alt="Rowan Vale"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/graveyard-dark.svg"><img src="docs/graveyard-light.svg" width="100%" alt="1,458 contributions in the last year"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/folio-dark.svg"><img src="docs/folio-light.svg" width="49%" alt="GitHub stats for Rowan Vale"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/candles-dark.svg"><img src="docs/candles-light.svg" width="49%" alt="Contribution streak: 5 days"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/window-dark.svg"><img src="docs/window-light.svg" width="49%" alt="Most used languages"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/reliquary-dark.svg"><img src="docs/reliquary-light.svg" width="49%" alt="Trophies: 5 of 6 relics earned"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/pulse-dark.svg"><img src="docs/pulse-light.svg" width="49%" alt="Contributions in the last 30 days"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/belfry-dark.svg"><img src="docs/belfry-light.svg" width="49%" alt="Busiest weekday: Monday"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/plaques-lantern-cli-dark.svg"><img src="docs/plaques-lantern-cli-light.svg" width="49%" alt="Repository lantern-cli"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="docs/plaques-grimoire-dark.svg"><img src="docs/plaques-grimoire-light.svg" width="49%" alt="Repository grimoire"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/epitaph-dark.svg"><img src="docs/epitaph-light.svg" width="100%" alt="Edgar Allan Poe, A Dream Within a Dream"></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/ornaments-moon-dark.svg"><img src="docs/ornaments-moon-light.svg" width="100%" alt=""></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/ornaments-vine-dark.svg"><img src="docs/ornaments-vine-light.svg" width="100%" alt=""></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/ornaments-chain-dark.svg"><img src="docs/ornaments-chain-light.svg" width="100%" alt=""></picture>

<picture><source media="(prefers-color-scheme: dark)" srcset="docs/ornaments-arcade-dark.svg"><img src="docs/ornaments-arcade-light.svg" width="100%" alt=""></picture>

## Preview locally

Run these commands from this folder with Python 3.9 or newer. The demo uses the standard library and works offline.

```sh
python3 -m nightvault --check
python3 -m nightvault --demo --cards arch,graveyard,folio,candles,window,reliquary,pulse,belfry,plaques,epitaph,ornaments --tagline "Building tools for the small hours" --out docs
```

| Card | Shows | Motion |
|---|---|---|
| `graveyard` | Last year's contribution calendar. Each day with contributions is a grave, coloured by level. A reaper walks the graves. | Continuous |
| `folio` | Stars, commits, pull requests, issues and followers, with a wax seal for annual contributions. | None |
| `window` | Top 4 languages by bytes across your owned, non-fork repos, plus grey "Other". Each sector shows a share of bytes. | None |
| `candles` | Current streak, the last 7 days as lit or snuffed candles, and an altar candle for the longest streak. | Gentle flame sway |
| `reliquary` | Six trophies (stars, commits this year, PRs, issues, followers, repos), each unearned, iron, silver or gold. | None |
| `plaques` | One plaque per pinned repo: name, description, language, stars, forks. Files are `plaques-REPONAME-dark.svg` and so on. | None |
| `arch` | Your name and optional tagline above a moonlit valley. | Slow fog drift |
| `ornaments` | Four dividers: `moon`, `vine`, `arcade`, `chain`. Files are `ornaments-moon-dark.svg` and so on. | None |
| `pulse` | Contributions per day over the last 30 days, with the busiest day labelled. | Line draws once |
| `belfry` | Average contributions for each weekday over the last year. Rope length is the average; the busiest day's bell is gold. | None |
| `epitaph` | One public-domain passage (Poe, Shelley, Stoker, Brontë, Keats), changing daily. | None |

Relic thresholds (iron / silver / gold): stars 10 / 100 / 1,000; commits this year 100 / 500 / 1,000; PRs and issues 10 / 50 / 250; followers 10 / 100 / 1,000; repos 5 / 20 / 50.

## Quick start

Pin `@v1` to follow fixes, or a full commit SHA for maximum safety. The default output branch is overwritten on every run.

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
         - uses: Dhruv-Sharma29/nightvault-cards@v1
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

   Plaques are images, and links inside an SVG don't work in a README, so wrap each one in a link to its repo:

   ```html
   <a href="https://github.com/USER/REPO">
     <picture>
       <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/USER/USER/output/plaques-REPO-dark.svg">
       <img src="https://raw.githubusercontent.com/USER/USER/output/plaques-REPO-light.svg" width="49%" alt="REPO: one-line description">
     </picture>
   </a>
   ```

   Dividers are decoration, so give them empty alt text: `alt=""`.

   Replace `USER` with your username. Write alt text that says what matters: the images carry information, and screen readers only get the alt.

## Inputs

| Input | Default | Meaning |
|---|---|---|
| `github_user` | repo owner | GitHub login to draw. |
| `token` | `github.token` | Used for the one GraphQL read and the publish push. |
| `cards` | `graveyard` | Comma list of `graveyard`, `folio`, `window`, `candles`, `reliquary`, `plaques`, `arch`, `ornaments`, `pulse`, `belfry`, `epitaph`. |
| `tagline` | `""` | Line under your name on the `arch` header (first 70 characters). |
| `theme` | `both` | `dark`, `light`, or `both`. `both` writes `NAME-dark.svg` and `NAME-light.svg`; a single theme writes `NAME.svg`. |
| `output_dir` | `dist` | Folder the SVGs are written to. |
| `publish_branch` | `output` | Orphan branch that `output_dir` is force-pushed to. Set `""` to only write files (for example, to commit them yourself). |

**Output:** `files`, a newline-separated list of the written SVGs.

## Accessibility and design rules

- The text palette is checked against the card surface on each run. Normal text needs 4.5:1, large text 3:1 (WCAG 1.4.3). A failing pair stops the run.
- Rose accent text is held to the same 4.5:1 as body text, not the 3:1 allowed for large text.
- Each card has its own opaque background, so its contrast doesn't depend on GitHub's page colour.
- All motion sits inside `@media (prefers-reduced-motion: no-preference)`. With motion off, you get a complete still frame.
- Every SVG has a `<title>` and `<desc>` with the actual numbers, and stays under 60 KB.
- The rose window shows language shares by angle, with a percentage beside every language. See [DESIGN.md](DESIGN.md).

## FAQ

**My card didn't update.** GitHub serves README images through its camo image cache. A change can take hours to appear. Check the `output` branch to confirm the new file is there.

**Dark/light picks the wrong one.** `<picture>` with `prefers-color-scheme` follows your OS or browser colour scheme, which is not always the same as your GitHub theme setting.

**Are private contributions counted?** The default token reads public data. Whether private contributions appear when "Include private contributions on my profile" is on has not been tested yet. If yours are missing, open an issue.

**Only some of my languages appear.** Languages and stars are summed over your 100 most-starred owned, non-fork repos.

**A plaque disappeared.** Plaques follow your pinned repos. Unpin one and its file is gone on the next run, so remove it from your README too. Two pinned repos with the same name (from different owners) share a file name, and the second one wins.

**Long names on the header.** Short Latin names use blackletter outlines. Long names and other scripts use system fonts fitted to the available width.

**Windows or macOS runners?** Not supported in v1. Use `ubuntu-latest`.

**Typing banner?** Not part of this action (it needs a live third-party server). If you use [readme-typing-svg](https://github.com/DenverCoder1/readme-typing-svg), switch colours with `<picture>`: `color=FFF0D6` (parchment, 16.8:1 on GitHub dark) for dark, `color=AA2947` (rose, 6.7:1 on white) for light. A single URL that works on both is `color=D4213D`, which passes only because banner text is large.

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
python3 -m nightvault --demo --cards graveyard,folio,window,candles,reliquary,plaques,arch,ornaments,pulse,belfry,epitaph --tagline "Building tools for the small hours" --out docs
```

```bash
GH_TOKEN=$(gh auth token) python3 -m nightvault --user YOUR_LOGIN --cards folio --out dist
```

`--check` runs the self-test: reaper route and timing, streak rules, relic tiers, stable language colours, the daily passage, XML validity, the contrast assert, the motion gate and the 60 KB budget, for an empty, a typical and a maxed-out account in both themes. `--demo` draws the built-in sample account without a token. `--data saved.json` draws from a saved GraphQL response.

Layout:

```
action.yml              composite action: draw step, optional publish step
nightvault/__main__.py      CLI
nightvault/fetch.py         the single GraphQL query
nightvault/tokens.py        palette and contrast assert
nightvault/check.py         self-test and sample account
nightvault/cards/           one module per card
nightvault/cards/art.py     shared frame, rule, star and lettering
nightvault/type/            Pirata One outlines and their OFL licence
examples/               workflow to copy into a profile repo
docs/                   gallery images (sample account)
```

## Releasing updates

The first release is the `v1` tag, which users pin with `@v1`. For each later release:

1. Run `python3 -m nightvault --check` and confirm CI is green on `main`.
2. Check each changed card in Chrome, Firefox and Safari, in GitHub light and dark, with reduce-motion on and off, in the GitHub mobile app, and in a grayscale or colour-blindness simulation. Test a brand-new account and one with a full calendar.
3. Add the version to `CHANGELOG.md`.
4. Tag the release, then move `v1` to it so everyone on `@v1` gets the update:

   ```bash
   git tag -a v1.1.0 -m "v1.1.0"
   ```

   ```bash
   git tag -fa v1 -m "v1" v1.1.0
   ```

   ```bash
   git push origin v1.1.0 && git push -f origin v1
   ```

5. **Releases → Draft a new release** for `v1.1.0` with **Publish this Action to the GitHub Marketplace** ticked.

A change that breaks existing workflows (a renamed input or card) goes to `v2` instead, so `@v1` users are not affected.

## License

The code is distributed under the [MIT license](LICENSE). The Latin display outlines in [lettering.json](nightvault/type/lettering.json) are adapted from [Pirata One](https://github.com/google/fonts/tree/main/ofl/pirataone) by Rodrigo Fuenzalida and Nicolas Massi under the [SIL Open Font License 1.1](nightvault/type/OFL.txt).
