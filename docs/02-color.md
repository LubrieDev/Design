# 2 · Color

Source: [tokens/tokens.json](../tokens/tokens.json). On the web, `--ds-*` in [design.css](../tokens/web/design.css). In GTK, `@ui_*` and the libadwaita colors in [palette-dark.css](../tokens/gtk/palette-dark.css) and [palette-light.css](../tokens/gtk/palette-light.css).

## Surfaces

From the background to what floats. In dark, **what rises gets lighter**. In light, cards are **pure white** on a near-white background.

| Web token | GTK | Dark | Light | Use |
|---|---|---|---|---|
| `--ds-window` | `window_bg_color`, `view_bg_color`, `headerbar_bg_color` | `#191919` | `#f9f9f9` | Content area and header |
| `--ds-sidebar` | `sidebar_bg_color` | `#1f1f1f` | `#fafafa` | Sidebar |
| `--ds-card` | `ui_card`, `card_bg_color`, `dialog_bg_color` | `#1f1f1f` | `#ffffff` | Cards, boxed lists, hero, callouts, modals |
| `--ds-card-hover` | `ui_card_hover` | `#232323` | `#fcfcfc` | Interactive card under the pointer |
| `--ds-elevated` | | `#262626` | `#f3f3f3` | Alternate rows, pressed surface |
| `--ds-code` | | `#232323` | `#f0f0f0` | Code blocks |
| `--ds-popover` | `popover_bg_color` | `#303030` | `#ffffff` | Menus, popovers, tooltips |
| `--ds-overlay` | | `hsl(0 0% 8.8% / .5)` | `hsl(0 0% 15% / .35)` | Scrim behind a modal |

The 1 px vertical line separates the sidebar from the content, not the contrast between the two grays.

## Text

| Token | GTK | Dark | Light | Solid equivalent (dark / light) | Use |
|---|---|---|---|---|---|
| `--ds-text` | `window_fg_color` | white .93 | black .90 | `#efefef` / `#191919` | Main text, titles |
| `--ds-text-dim` | `ui_text_dim` | white .58 | black .58 | `#9e9e9e` / `#696969` | Subtitles, descriptions |
| `--ds-text-faint` | `ui_text_faint` | white .40 | black .42 | `#757575` / `#909090` | Placeholders, captions, hints |

## Lines

| Token | GTK | Dark | Light | Use |
|---|---|---|---|---|
| `--ds-border` | `ui_border` | white .09 | black .10 | Outline of every card, dividers |
| `--ds-border-strong` | `ui_border_strong` | white .15 | black .17 | The same line on hover |

## States

Layers over any surface.

| Token | GTK | Dark (white) | Light (black) | Use |
|---|---|---|---|---|
| `--ds-hover` | `ui_hover` | .06 | .045 | Row or flat button under the pointer |
| `--ds-selected` | `ui_selected` | .10 | .07 | Selected row, pressed option |
| `--ds-field` | `ui_field` | .06 | .055 | Resting fill of buttons, fields and chips |
| `--ds-field-hover` | `ui_field_hover` | .09 | .08 | The same control, hovered or focused |
| `--ds-selection` | | .14 | .14 | Text selection |
| `--ds-highlight` | | `rgba(194,176,113,.32)` | `rgba(214,168,61,.30)` | Search match, `<mark>` |

## Primary action

| | Dark | Light |
|---|---|---|
| Background, `--ds-primary` / `ui_primary_bg` | `#efefef` | `#191919` |
| Text, `--ds-primary-text` / `ui_primary_fg` | `#191919` | `#ffffff` |
| Hover, `--ds-primary-hover` / `ui_primary_hover` | `#ffffff` | `#303030` |

## Accent

Terracotta `#ba5b3c` by default. The presets:

| Name | Hex | Name | Hex | Name | Hex |
|---|---|---|---|---|---|
| terracotta | `#ba5b3c` | green | `#2ec27e` | red | `#e01b24` |
| orange | `#e66100` | purple | `#9141ac` | teal | `#2190a4` |
| blue | `#3584e4` | pink | `#d56199` | graphite | `#6f8396` |

Derived colors are computed, never picked:

| Derived | Formula | Terracotta | Use |
|---|---|---|---|
| Accent text, dark | accent mixed with 25% white | `#cb846d` | Links, tags and accent icons on dark |
| Accent text, light | accent mixed with 12% black, or 45% if its luminance is above 0.4 | `#a45035` | The same on light |
| Text on the accent | `#ffffff`, or `#1e1e1e` if white contrasts less than 2.2:1 | `#ffffff` | Checkbox glyph |
| Focus ring | accent at 65% | | Focus outline, border of a focused field |
| Tint | accent at 12% | | Accent pill and tag |
| Strong tint | accent at 18% | | Accent toggle that is on |
| Drop zone | dashed border at 55%, background at 5% | | Drag and drop |

The web stylesheet mixes 12% black for every accent and keeps white text on it. For a very light accent, set `--ds-accent-text` and `--ds-on-accent` yourself.

**Where the accent goes, a closed list:** links · focus · switch that is on · checked box · slider · usage bar and gauge · chart line · tag · accent pill · active favorite star · icon of the chosen option · icon of a note · accent toggle that is on.

## Brand pair

Two fixed colors, **the same in light and dark**, for what represents a product: covers, app icons, splash screens and illustration.

| Name | Web token | GTK | Hex | White text on it |
|---|---|---|---|---|
| taupe | `--ds-taupe` | `ui_taupe` | `#72645f` | 5.6:1 |
| ink | `--ds-ink` | `ui_ink` | `#1c1c1f` | 17.0:1 |

- Both carry white text. Taupe over ink reaches only 2.9:1: use it for shapes, not for text.
- They do not replace the surfaces, which stay pure gray, or the accent, which is still the only color that marks a state.

## Semantic colors

These come from the GNOME palette.

| | Dark text | Dark background | Light text | Light background | Text on background |
|---|---|---|---|---|---|
| success | `#8ff0a4` | `#26a269` | `#1b8553` | `#2ec27e` | `#ffffff` |
| warning | `#f8e45c` | `#cd9309` | `#9c6e03` | `#e5a50a` | `rgba(0,0,0,.80)` |
| error | `#ff7b63` | `#c01c28` | `#c01c28` | `#e01b24` | `#ffffff` |

- **Pills:** semantic text over its own color at 12%.
- **Usage bars:** accent, then warning when high, then error when critical.
- **Destructive button:** error background; on hover, mixed with 10% white.

## Content palette

Only for **syntax, charts and callout icons**. Never for interface chrome.

| | red | orange | yellow | green | cyan | blue | purple | pink |
|---|---|---|---|---|---|---|---|---|
| Dark | `#ff7b63` | `#ffa348` | `#f8e45c` | `#8ff0a4` | `#7bd5e0` | `#78aeed` | `#dc8add` | `#f2a0c4` |
| Light | `#c01c28` | `#b34700` | `#8a6103` | `#1b7a4d` | `#0f6f80` | `#1a65c0` | `#813d9c` | `#a8326c` |

- **Syntax:** keyword purple · function blue · string green · property cyan · value orange · tag red · comment faint.
- **Chart series, in order:** blue, red, yellow, green, orange, purple, cyan, pink. A single series uses the accent.
- **Callouts:** info blue · tip cyan · success green · question yellow · warning orange · danger red · abstract purple.
