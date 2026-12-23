# Design

A design system for quiet interfaces: neutral grays, hairlines, soft radii, light type and almost no color. A single accent, terracotta `#ba5b3c`, marks what is interactive and active.

It comes as ready-to-use CSS for the web and for GTK 4 + libadwaita, a family of 260 icons, the Fluvent typefaces and the documentation behind every value. Light and dark are equals.

## See it

Clone the repository and open [`specimen/index.html`](specimen/index.html) in a browser. It needs no build step and no network, only the rest of the folder next to it. Add `?theme=dark` or `?theme=light` to force a scheme, and pick another accent at the top of the page to watch everything follow.

## Use it

```html
<link rel="stylesheet" href="design/tokens/web/design.css">
<script src="design/icons/icons.js"></script>

<button class="ds-btn ds-btn--primary">Save</button>
<button class="ds-btn">Cancel</button>
```

Keep `tokens/` and `fonts/` side by side: the stylesheet loads the fonts by relative path. The full guide, with GTK and other platforms, is in [Implementation](docs/09-implementation.md).

## At a glance

| | Dark | Light |
|---|---|---|
| Content · sidebar · card · popover | `#191919` · `#1f1f1f` · `#1f1f1f` · `#303030` | `#f9f9f9` · `#fafafa` · `#fff` · `#fff` |
| Text · dim · faint | white .93 · .58 · .40 | black .90 · .58 · .42 |
| Line · strong line | white .09 · .15 | black .10 · .17 |
| Hover · selected · field | .06 · .10 · .06 | .045 · .07 · .055 |
| Primary action | `#191919` on `#efefef` | `#fff` on `#191919` |
| Accent | `#ba5b3c` (text `#cb846d`) | `#ba5b3c` (text `#a45035`) |

Radii **8 / 12 / 14** · controls **32** · header **48** · sidebar **240–300** · Fluvent Sans Serif **400 / 500 / 600** · transitions **150 ms**

## Contents

| File | What it is |
|---|---|
| [tokens/tokens.json](tokens/tokens.json) | The source of every value |
| [tokens/web/design.css](tokens/web/design.css) | Tokens and `ds-*` components for the web |
| [tokens/gtk/](tokens/gtk) | Dark and light palettes and components for GTK 4 + libadwaita |
| [icons/](icons) | 260 icons as SVG and Android vector drawables, plus window control glyphs |
| [fonts/](fonts) | Fluvent Sans Serif and Fluvent Serif, variable, as WOFF2 and TTF |
| [specimen/](specimen/index.html) | The whole system on one page: principles, color, type, shape, icons, components, motion and layout. |

| Guide | |
|---|---|
| [1 · Principles](docs/01-principles.md) | The twelve rules, and what the system does not do |
| [2 · Color](docs/02-color.md) | Surfaces, text, lines, states, accent, semantics |
| [3 · Typography](docs/03-typography.md) | Families, weights, scales and rhythm |
| [4 · Shape](docs/04-shape.md) | Spacing, radii, lines, elevation and sizes |
| [5 · Motion](docs/05-motion.md) | Durations, easing and icon gestures |
| [6 · Components](docs/06-components.md) | Every component with its measures and states |
| [7 · Layout](docs/07-layout.md) | App and editor structure, breakpoints |
| [8 · Accessibility](docs/08-accessibility.md) | Focus, reduced motion and contrast |
| [9 · Implementation](docs/09-implementation.md) | Web, GTK and other platforms, and the review list |
| [10 · Icons](docs/10-icons.md) | The catalog, the drawing rules and how to add one |

## License

[GPL-3.0-only](LICENSE). The Fluvent fonts are a separate work under the [SIL Open Font License 1.1](fonts/OFL.txt); their home is [LubrieDev/Fluvent](https://github.com/LubrieDev/Fluvent).
