# 9 · Implementation

Pick your platform, copy what it says and go through the [review list](#review-list).

## Web

Works with plain HTML, React, Vue, Svelte, Electron or Tauri. It needs Chromium 123, Firefox 120 or Safari 17.5, because of `light-dark()`.

1. Copy `tokens/web/design.css` and `fonts/`, keeping their relative paths, or edit the three `@font-face` URLs. Load the stylesheet **before** your own.
2. Build with the `ds-*` classes, or use the `--ds-*` variables in your components.
3. **Theme:** it follows the system. To force one, use `<html data-theme="dark">` or `"light"`. If JavaScript decides, do it in the `<head>`, before the first paint, or every control will fade from the other theme.
4. **Accent:** `document.documentElement.style.setProperty('--ds-accent', '#3584e4')`. Text, tints and focus follow.

The content decides the structure. A page, a document or a small tool needs no shell:

```html
<main class="ds-page"><div class="ds-page__inner">
  <h1 class="ds-display">Notes</h1>
  <h2 class="ds-group-title">Recent</h2>
  <ul class="ds-list">
    <li><div class="ds-list__title">Annual report<small>Edited today</small></div></li>
    <li><div class="ds-list__title">Cover art<small>Edited on Monday</small></div></li>
  </ul>
</div></main>
```

An app with several sections can add a sidebar and a header around the same content:

```html
<div class="ds-app">
  <aside class="ds-sidebar">
    <div class="ds-sidebar__title">App</div>
    <div class="ds-sidebar__scroll">
      <ul class="ds-nav">
        <li><a href="#" aria-current="page">Notes</a></li>
        <li><a href="#">Archive</a></li>
      </ul>
    </div>
  </aside>
  <main class="ds-main">
    <header class="ds-header"><h1 class="ds-header__title">Notes</h1></header>
    <div class="ds-page"><div class="ds-page__inner">…</div></div>
  </main>
</div>
```

The context card, the hero, the stat cards and the gauge are optional pieces, not part of the shell: see [Components](06-components.md).

The [specimen](../specimen/index.html) shows every piece working: take the gauge, the sparkline, the menu and the modal from there. For icons, see [Icons](10-icons.md).

**Tailwind:** map the variables in your theme (`window: 'var(--ds-window)'`, `card: 'var(--ds-card)'`…) and leave its default shadows and colors aside.

## GTK 4 + libadwaita

1. **Font:** install or bundle `FluventSansSerif-Variable.ttf`, and `FluventMono-Variable.ttf` if the app shows code or logs.
2. **Palette:** load `palette-dark.css` or `palette-light.css`, depending on `AdwStyleManager:dark`, with priority `STYLE_PROVIDER_PRIORITY_APPLICATION + 1`. Load the other one when the property changes.
3. **Components:** load [components.css](../tokens/gtk/components.css) with priority `STYLE_PROVIDER_PRIORITY_APPLICATION`.
4. **Window controls:** add the four SVG files of [icons/window/](../icons/window) to your icon resources, under `scalable/actions/`.
5. **Layout:** `AdwOverlaySplitView`, a breakpoint at `max-width: 820sp` and `AdwClamp`, with the values in [Layout](07-layout.md).

To change the accent while the app runs, build the last three lines of the palette yourself:

```rust
fn accent_css(accent: &str, dark: bool) -> String {
    // White, unless it contrasts less than 2.2:1 with the accent.
    let on_accent = text_on(accent);
    let text = if dark {
        mix(accent, WHITE, 0.25)
    } else if luminance(accent) > 0.4 {
        mix(accent, BLACK, 0.45)
    } else {
        mix(accent, BLACK, 0.12)
    };
    format!(
        "@define-color accent_bg_color {accent};\n\
         @define-color accent_fg_color {on_accent};\n\
         @define-color accent_color {text};\n"
    )
}
```

`text_on`, `mix` and `luminance` are yours to write: the formulas are in [Color](02-color.md#accent).

## Android

[icons/android/](../icons/android) has the icons as vector drawables. For colors, map the roles below to your Compose or XML theme.

## Other platforms

Map by **role**, not by name:

| Role | Qt / QML | Flutter | SwiftUI |
|---|---|---|---|
| window | `palette.window` | `scaffoldBackgroundColor` | A color set for the window |
| card with its line | `Rectangle` with `radius: 12`, `border.width: 1` | `Card` with `elevation: 0` and a bordered shape | A stroked `RoundedRectangle` |
| text, three levels | `palette.text` with `opacity` | `onSurface` with opacity | `.primary`, `.secondary`, `.tertiary`, adjusted |
| primary action | Inverted default button | `FilledButton` with neutral colors | `.borderedProminent` with a neutral tint |

## Review list

**Color**
- [ ] Surfaces are neutral grays. No framework defaults are left.
- [ ] The accent only appears in its closed list.
- [ ] The primary button is neutral.
- [ ] Green, yellow and red keep their meaning.
- [ ] Three levels of text at most.

**Shape**
- [ ] Cards have a 1 px line and **no shadow**.
- [ ] Radii: 8 for controls, 12 for cards, 14 for hero and modals.
- [ ] Controls are 32 high. The header is 48, transparent and borderless.

**Type**
- [ ] Fluvent Sans Serif at 400, 500 and 600; nothing at 700.
- [ ] Tabular numbers wherever a value changes.
- [ ] Sentence case.

**Structure**
- [ ] The content decides the structure. No sidebar, hero or gauge without a reason.
- [ ] If there is a sidebar, it is 240–300 wide, with Preferences at the bottom.
- [ ] A context card only when the app works on one object at a time.
- [ ] Content up to 1000 wide, with a grid gap of 12.

**Motion and access**
- [ ] 150 ms transitions, one gesture per icon, nothing moving on its own.
- [ ] Entrances only where something arrives, once, and never in the way of an answer to a click.
- [ ] Reduced motion respected and focus visible.
- [ ] Checked in **light and dark**.
