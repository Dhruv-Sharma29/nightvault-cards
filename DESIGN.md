# Nightvault Cards

A moonlit abbey, a graveyard of contributions and a rose window of code. The cards use your GitHub data and work as standalone SVGs in a profile README.

## Layout

Use the banner, calendar and daily reading at full width. The six statistic cards use a 420 × 262 viewBox so they line up in pairs. Pinned repositories use 420 × 182. Each image includes a title and description. In a README, supply concise alt text on the image itself.

## Colour and type

Plum and parchment share fine gold ornament, with rose accents, pale headings on dark and wine numerals on light. See [nightvault/tokens.py](nightvault/tokens.py) for colour values and contrast checks.

The code is distributed under the [MIT license](LICENSE). The Latin display outlines in [lettering.json](nightvault/type/lettering.json) are adapted from [Pirata One](https://github.com/google/fonts/tree/main/ofl/pirataone) by Rodrigo Fuenzalida and Nicolas Massi under the [SIL Open Font License 1.1](nightvault/type/OFL.txt).

Each outline stores its advance and SVG path in 256 units per em. The renderer can fall back to native text for longer names or unsupported characters. It never loads a remote font.

## Reading the charts

Calendar colours use GitHub's contribution levels. Language angles show the share of bytes. Sorted language names select stable palette slots with collision resolution. Bells hang from a common zero baseline. Today with zero contributions leaves yesterday's streak intact.

## Motion and testing

The static frames contain the complete data. Motion is gated by `prefers-reduced-motion: no-preference`. Run `python3 -m nightvault --check` to check both themes, including XML structure, internal references, motion gating, text contrast and a 60,000-byte budget per test SVG.
