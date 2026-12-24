# 8 · Accessibility

## Focus

- An outline of **2 px** with the accent at **65%**, offset by 2 px, on every element with `:focus-visible`.
- Text fields draw their own inner ring instead.
- Never remove focus without replacing it.

## Reduced motion

- **Web:** `prefers-reduced-motion: reduce` cuts every duration to `0.01ms` and a single iteration. Gestures are only defined when motion is welcome and the device can hover. Entrances are only defined when motion is welcome, so nothing stays hidden waiting for one.
- **GTK:** `gtk-enable-animations` turns off CSS animations.

## Contrast

WCAG ratios on the main surface (`#191919` / `#f9f9f9`):

| Pair | Dark | Light | |
|---|---|---|---|
| Main text | 15.3:1 | 16.7:1 | AAA |
| Dim text | 6.6:1 | 5.2:1 | AA |
| Accent text, terracotta | 5.9:1 | 5.3:1 | AA |
| White on the accent `#ba5b3c` | 4.5:1 | 4.5:1 | AA |
| Faint text | 3.8:1 | 3.0:1 | **Below AA** |

- Keep faint text for placeholders and captions, never for something people must read.
- These figures are for terracotta. If you change the accent, check them again.
- With `prefers-contrast: more`, the web stylesheet strengthens the lines and raises dim text to .72.

## Meaning beyond color

- State never depends on color **alone**: pills carry a word and bars sit next to their figure.
- The accent never signals an error.

## Targets

At least **24 × 24** for window controls. Buttons and fields are 32, sidebar rows 38 and list rows 44. The checkbox and the switch are smaller: wrap them in a `<label>`, as the specimen does.

## Text

- Sentence case in titles and buttons.
- Button labels are verbs: "Save", "Scan".
- Icon buttons need a `title` or an `aria-label`. The icons in `icons.js` are hidden from screen readers.
