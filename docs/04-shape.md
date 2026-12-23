# 4 · Shape

## Spacing

| Token | px | Token | px | Token | px |
|---|---|---|---|---|---|
| `space-1` | 2 | `space-5` | 12 | `space-9` | 32 |
| `space-2` | 4 | `space-6` | 16 | `space-10` | 40 |
| `space-3` | 6 | `space-7` | 20 | `space-11` | 48 |
| `space-4` | 8 | `space-8` | 24 | `space-12` | 64 |

Some recurring measures fall outside the scale on purpose:

| Where | Value |
|---|---|
| Page margins (top / right / bottom / left) | `20 / 24 / 28 / 24` |
| Page width | up to `1000` |
| Card grid gap | `12` |
| Hero padding | `24` |
| Stat padding | `16`; compact `12 14` |
| Note padding | `14 16` |
| Callout and code block padding | `1rem 1.25rem` |
| Large choice padding | `18` |
| List row | padding `8 14`, at least `44` high |
| Sidebar row | margin `0 8`, padding `0 8`, at least `38` high |
| Context card | margin `10 10 6`, padding `12` |
| Gap between window controls | `12` |

## Radii

| Token | px | Use |
|---|---|---|
| `radius-xs` | 4 | Inline code, checkbox, log level badge |
| | 5 | `kbd` |
| `radius-chip` | 6 | Pill, tag, breadcrumb |
| `radius-s` | **8** | **Buttons, fields, sidebar rows, menu items, tooltips** |
| `radius-ctl` | 10 | Header chip, code block, console, compact stat |
| `radius-track` | 11 | Track of the segmented selector |
| `radius-m` | **12** | **Cards, lists, callouts, menus, context card** |
| `radius-l` | **14** | **Hero, modals** |
| `radius-xl` | 24 | Very large containers |
| `radius-full` | 9999 | Window controls, icon buttons, dots, bars |

**Nesting:** inner radius = outer radius − padding. A track of 11 with 3 of padding holds options of 8.

## Lines

- Always **1 px**. The exceptions are the focus ring and the edge of a quote, both 2 px.
- Draw a card's line with `box-shadow: 0 0 0 1px`, not `border`: the box keeps its size when the line gets stronger. Fields and choices use `inset 0 0 0 1px`.
- Buttons carry an inner line of `currentColor` at 5%, or 4% on the header chip.

## Elevation

| Level | What | Shadow, dark | Shadow, light |
|---|---|---|---|
| 0 · resting | window, sidebar, cards, callouts, code | none | none |
| 1 · small layer | suggestions | `0 2px 4px / .25, 0 4px 16px / .20` | `.08`, `.07` |
| 2 · floating | menu, modal, popover | `0 8px 32px / .36` | `.12` |

Every floating layer **also** carries its 1 px line. Tooltips have the line and no shadow. In dark, elevation is mostly color: `#191919`, then `#1f1f1f`, then `#303030`.

## Sizes

| | Value |
|---|---|
| Header | `48` |
| Control: button, field, search | `32` |
| Segmented option | `24`, padding `3 12` |
| Header icon button | circle of `32` |
| Header chip | `32 × 32`, radius 10 |
| Window control | circle of `24`, glyph of `16` |
| Icon height | `20`; navigation `22`; list row `24`; large choice `30` |
| Status page icon | `64`, at .35 |
| Switch | `40 × 22`, knob of `16` |
| Checkbox | `16` |
| Usage bar | `6` |
| Status dot | `7` |
| Gauge | `150` with a stroke of 13, an arc of 270° and round ends |
| Sparkline | `46` high, line of 2, grid of 1 |

Icon heights include the air around the drawing: see [Icons](10-icons.md).

## Stacking

`cover 5 · side dock 10 · status bar 15 · popover 30 · modal 50 · notice 60 · menu 65 · tooltip 70 · dragged 80`
