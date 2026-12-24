# 3 · Typography

## Families

| Role | Stack | Notes |
|---|---|---|
| Interface and text | `"Fluvent Sans Serif", system-ui, sans-serif` | Everything, by default |
| Display | `"Fluvent Serif", Georgia, serif` | Only a large, calm title: 28 px, weight 500, `letter-spacing: -0.01em` (`.ds-display`) |
| Monospace | `"Fluvent Mono", ui-monospace, monospace` | Code, console, `kbd`. Every character has the same width, the zero has a dot and there are no ligatures |

[fonts/](../fonts) holds the three Fluvent families as variable fonts, with a weight axis from 400 to 700. The web stylesheet loads the WOFF2 files. For desktop apps, install the TTF files: the static Fluvent fonts have no 600, so use the variable ones.

## Weights

| Weight | Use |
|---|---|
| **400** | Text, sidebar rows, descriptions, subtitles |
| **500** | Buttons, pills, stat titles, sidebar section titles, tags, display titles |
| **600** | Headings, window title, stat value, hero title, bold text, callout title |

**700 or more: never**, even though the font has it.

## Scale

### Web

| Token | px | Use |
|---|---|---|
| `--ds-fs-xs` | 11 | Smallest notes |
| `--ds-fs-s` | 12 | Tooltips, metadata |
| `--ds-fs-m` | 13 | Compact interface |
| `--ds-fs-base` | **14** | **Default interface text** |
| `--ds-fs-l` | 15 | Group headings |
| `--ds-fs-prose` | **16** | Reading text |
| `--ds-fs-xl` | 20 | Secondary page heading |
| `--ds-fs-2xl` | 28 | Page title |

### Components, web and GTK

The GTK base is `11pt` (about 14.67 px). Component sizes are relative, so both platforms keep the same proportions.

| Element | Size | Weight | Extra |
|---|---|---|---|
| Hero title | `1.55em` | 600 | |
| Gauge value | `1.5em` | 600 | tabular numbers |
| Stat value | `1.45em` | 600 | tabular numbers |
| Compact stat value | `1.25em` | 600 | |
| Window title, group title | `1em` | 600 | |
| Hero subtitle, sidebar row | `0.95em` | 400 | |
| Segmented option | `0.92em` | 500 | |
| Console | `0.88em` | 400 | mono |
| Stat title, caption, sidebar section, `kbd` | `0.82em` | 500 | dimmed; sections add `letter-spacing: .01em` |
| Window subtitle | `0.8em` | 400 | dimmed |
| Pill | `0.76em` | 500 | |

## Rhythm

| | Value |
|---|---|
| Line height | `1.5`; titles `1.3`; code `1.6` |
| Space between paragraphs | `1rem` |
| Space before a heading | `2.5rem` |
| Reading width | `700px` |

## Details

- **Tabular numbers** in every value that changes: stats, gauges, tables, counters. `.ds-numeric` on the web, `.numeric` in GTK.
- **Links:** a permanent 1 px underline at 55%, offset `0.18em`. On hover the text takes the main color and the underline turns solid.
- **Quotes:** a 2 px strong line on the left, `1.1em` of padding, dimmed italic text.
- **Inline code:** `0.875em`, code background, 4 px radius.
- **Sentence case** everywhere: "Recent files", not "RECENT FILES".
- **Ellipsis** before wrapping in header titles, stat values and row names.
