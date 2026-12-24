# 6 · Components

Every component has a class on the **web** ([design.css](../tokens/web/design.css)) and, where it applies, in **GTK** ([components.css](../tokens/gtk/components.css)). See them live in the [specimen](../specimen/index.html).

`field` means `--ds-field` or `@ui_field`, and so on: see [Color](02-color.md).

## Buttons

| Variant | Web | GTK | Resting | Hover |
|---|---|---|---|---|
| Default | `.ds-btn` | `button` | `field`, inner line at 5% | `field-hover` |
| **Primary** | `.ds-btn--primary` | `.suggested-action` | `primary`, no line | `primary-hover` |
| Flat | `.ds-btn--flat` | `.flat` | transparent | `hover` |
| Link | `.ds-btn--link` | `.suggested-action.flat` | transparent, accent text | `hover` |
| Destructive | `.ds-btn--danger` | `.destructive-action` | error background, white | plus 10% white |
| Accent toggle, on | `.ds-btn--accent-toggle[aria-pressed="true"]` | `.accent-toggle:checked` | accent at 18%, accent text | |
| Busy | `.ds-busy` | `.busy` | the icon spins | |

Height 32, radius **8**, weight **500**; on the web, 12 px of side padding. Pressed uses `selected`; disabled drops to **.45**.

One primary button per view. The accent never fills a button.

## Header buttons

| | Web | GTK | Shape |
|---|---|---|---|
| **Icon** | `.ds-icon-btn` | `.icon-button` | Circle of 32, transparent; 7% on hover |
| **Chip** | `.ds-chip-btn` | `headerbar button` | `32 × 32`, radius 10, `field` |

## Window controls

Web `.ds-winctl` with `.min`, `.max`, `.restore` and `.close` · GTK `windowcontrols > button`

Circles of **24**, **12** apart, filled with `field`. Glyphs of **16** at **.68**, solid on hover. The close button has the same color as the others, never red. On macOS keep the native controls.

## Segmented selector

Web `.ds-segmented` · GTK `box.segmented > button.toggle`

- **Track:** padding 3, gap 3, radius **11**, `field` with a line.
- **Chosen option:** `selected` with a line, radius **8**.
- **Other options:** transparent, at **.5**; **.85** on hover.

The same pattern works for tabs.

## Fields

Web `.ds-input`, `.ds-search` · GTK `entry`, `spinbutton`, `.sidebar-search`

Height 32, radius **8**, `field` and no line at rest. **Focus** adds an inner line with the accent at **65%**, the only color of the field. Placeholders use faint text. Inside a list row, the row is the field: keep the input transparent.

`.ds-search` is a wrapper with a leading icon and an `<input>`.

## Switch, checkbox and slider

- **Switch**, `.ds-switch`: `40 × 22`; on = solid accent. The white knob of 16 travels 18 px.
- **Checkbox**, `.ds-check`: `16 × 16`, radius 4, strong line; checked = accent with a white check.
- **Slider**, `.ds-range`: 4 px track, filled with the accent up to a white 16 px thumb. It needs no script.

## Sidebar

| Part | Web | GTK | Measures |
|---|---|---|---|
| App title | `.ds-sidebar__title` | | Centered in the header height, 600 |
| **Context card** | `.ds-context` | `.sidebar-context` | Radius 12, `currentColor` at 3.5%, inner line |
| Search | `.ds-search` | `.sidebar-search` | Height 32 |
| **Section title** | `.ds-section` | `.sidebar-section`, `.sidebar-section-toggle` | `0.82em`, 500, dimmed; the chevron turns −90° when folded |
| **Row** | `.ds-nav a` | `.navigation-sidebar row` | Height 38, radius 8; icon at 75%, 100% when selected |
| Favorite star | | `.sidebar-star`, `.on` | Shows on hover; accent when on |
| "More below" | | `.sidebar-more` | A short fade to the sidebar color and an arrow |
| Preferences | `.ds-sidebar__footer` | `.sidebar-settings` | One more row at the bottom; the gear turns on hover |

Mark the current row with `aria-current="page"` on the web.

## Header

Web `.ds-header` · GTK `headerbar`

Height **48**, transparent, **no bottom border**. Title at `1em` 600, subtitle at `0.8em`. In order: sidebar chip, title, icon actions, menu, window controls.

## Cards

| Type | Web | GTK | Measures |
|---|---|---|---|
| **Card** | `.ds-card` | `.card`, `list.boxed-list` | Radius **12**, `card`, outer line |
| **Hero** | `.ds-hero`, `__title`, `__sub` | `.hero`, `.hero-title`, `.hero-sub` | Padding **24**, radius **14** |
| **Stat** | `.ds-stat`, `__head`, `__value`, `__sub` | `.stat-card`, `.stat-title`, `.stat-value`, `.stat-sub` | Padding **16**; hover: `card-hover` and strong line |
| Compact stat | `.ds-stat--compact` | `.stat-card.compact` | Padding `12 14`, radius 10 |
| **Large choice** | `.ds-choice[aria-pressed]` | `button.choice` | Padding 18; not chosen at .5; chosen: strong line and accent icon |
| **Note** | `.ds-note` | `.note` | Padding `14 16`; accent icon |
| Drop zone | `.ds-drop` | `.drop-target` | Dashed accent line at 55%, background at 5% |

Cards cast **no** shadow. A grid of stats is `.ds-grid`, with a gap of 12.

## Lists

Web `.ds-list`, `__title`, `__heading` · GTK `.rowlist-frame`, `.rowlist-row`, `.rowlist-heading`

One card with 1 px lines between rows. Rows are at least **44** high, with `8 14` of padding. Subtitles are dimmed, at `0.86em`. The title of a settings group (`.ds-group-title`) goes outside the box.

## Status

| | Web | GTK | Measures |
|---|---|---|---|
| **Pill** | `.ds-pill`, `--ok`, `--warn`, `--bad`, `--accent` | `.pill`, `.ok`, `.warn`, `.bad`, `.accent` | Radius 6, `0.76em` 500; color at 12% |
| **Dot** | `.ds-dot`, same variants | `.status-dot`, same variants | 7 px |
| **Usage bar** | `.ds-bar`, `--high`, `--critical` | `levelbar.usage`, `.high`, `.critical` | 6 px; on the web set `--value` on the inner `<span>` |
| Tag | `.ds-tag` | | Accent at 12%, accent text |
| Key | `.ds-kbd` | `.kbd` | Mono `0.82em`, radius 5 |

## Gauge and charts

- **Gauge:** an arc of 270° with round ends; `field-hover` track, accent fill, value in the center. The specimen has the SVG.
- **Sparkline:** a 2 px accent line over a 14% area, three grid lines and no axes.

## Floating layers

| | Web | Measures |
|---|---|---|
| **Menu** | `.ds-menu` | Padding 4, radius **12**, `popover`, line and shadow; items of 32 with radius 8 |
| **Modal** | `.ds-modal-scrim` > `.ds-modal`, `__body`, `__title`, `__actions` | Radius **14**, `card`, line and shadow; actions on the right, the primary one last |
| **Tooltip** | `.ds-tooltip` | Radius 8, `popover`, line, **no shadow or animation** |

In GTK, the palettes already color the native popovers and dialogs.

## Content

| | Web | GTK | Notes |
|---|---|---|---|
| Reading text | `.ds-prose` | | 16 px, 700 wide; styles links, quotes, rules and marks |
| Display title | `.ds-display` | | Fluvent Serif, 28 px, 500 |
| Callout | `.ds-callout`, `--info`, `--tip`, `--success`, `--question`, `--warning`, `--danger`, `--abstract` | | A quiet card: **only the icon carries the color** |
| Code block | `pre`, `.ds-code` | | Radius 10, no line; tokens use `.ds-tok-*` |
| Console, log | `.ds-console` | `.console`, `.log-row` | Mono, radius 10, `field` |
| Terminal | | `.term-frame`, `.term-header` | Radius 12, header of 36 |
| Table | `.ds-table` | | Dim header, 1 px lines, tabular numbers |

## Status page

GTK `statuspage`: icon of **64** at **.35**, title at 600, description at .62.
