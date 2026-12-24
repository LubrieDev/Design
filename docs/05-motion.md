# 5 · Motion

> Nothing moves on its own. Motion answers something: a change of state, or something that arrives. It happens once and then rests. With reduced motion, everything is already in its final state.

## Durations

| Token | ms | Use |
|---|---|---|
| `fast` | 80 | Panel dividers |
| `hover` | 120 | Sidebar row, window control glyph |
| `normal` | **150** | **Default transition** |
| `card` | 160 | Hover of a stat or a choice |
| `chevron` | 200 | Folding a section |
| `swap` | 220 | Change to the active variant of an icon |
| `float` | 240 | A menu or a modal that opens |
| `slow` | 300 | Bars, status dots, gauges |
| `gear` | 400 | The gear that turns on hover |
| `gesture` | 320–700 | Icon gestures, below |
| `enter` | 800 | Entrance of a small piece |
| `enter-large` | 1000 | Entrance of a window or a large block |

## Curves

| Token | Curve | Use |
|---|---|---|
| `land` | `cubic-bezier(0.2, 0.7, 0.1, 1)` | Small pieces, switches, bars. Quick start, long landing |
| `soft` | `cubic-bezier(0.45, 0, 0.1, 1)` | Large pieces. Slow start, long landing |
| `default` | `ease` | Changes of color, border or opacity |
| `out` · `in-out` | `ease-out` · `ease-in-out` | Icon gestures · their swings |

No elastic bounces.

On the web, `transition: var(--ds-transition)` covers background, border, shadow, color and opacity.

## Entrances

For something that arrives: a page that loads, a view that opens, a section reached for the first time. Each piece has its own moment, from the largest to the smallest, and it enters **once**.

| Entrance | From | Curve and duration | Good for |
|---|---|---|---|
| **rise** | `shift` (28 px) below, transparent | land, 800 ms | Text, cards, rows |
| **slide** | `shift` to the left, transparent | land, 800 ms | Lists, navigation |
| **pop** | 70% of its size, transparent | land, 800 ms | Buttons, tiles, swatches |
| **window** | `shift-large` (72 px) below, at 96% | soft, 1000 ms | Windows, large blocks |
| **wipe** | uncovered from the left | soft, 1000 ms | Charts, lines of code |
| **draw** | the stroke draws itself | soft, 800 ms | Icons |
| **fill** | from zero to its value | soft, 1000 ms | Bars |
| **float** | 8 px below, at 97% | land, 240 ms | Menus, modals |
| **fade** | transparent | land, 240 ms | The scrim of a modal |

Siblings follow each other every `stagger` (80 ms), up to twelve steps; the rest arrive with the last one.

On the web:

```html
<head>
  <link rel="stylesheet" href="design/tokens/web/design.css">
  <script src="design/tokens/web/motion.js"></script>
</head>

<!-- The children enter one after another, when the list is first seen -->
<ul class="ds-list" data-scene data-stagger="rise">…</ul>

<!-- The window first, the phone right after -->
<div data-scene>
  <div data-enter="window">…</div>
  <div data-enter="window" style="--ds-wait: 450ms">…</div>
</div>
```

- `data-enter` moves the element, `data-stagger` moves its children, and `--ds-wait` starts later. A piece inside another inherits its wait.
- `data-scene` waits until it is seen. It needs `motion.js`, loaded in `<head>` without `defer`; without the script, everything enters when the page loads. After adding content, call `dsMotion.watch(node)`.
- For an entrance of your own, use the tokens: `animation: my-entrance var(--ds-dur-enter) var(--ds-ease-land) backwards`.

**When not to.** Not in what the person sees all day: a list that refreshes, results while typing, a change of theme, going back to a view already seen. What answers a click uses `float` or a plain transition, because nobody should wait for it.

## Icon gestures

Every icon has **one** gesture that says what it is. It plays **once**: on hover on the web, or when its section opens in GTK (class `play`).

| Gesture | Movement | Duration | Good for |
|---|---|---|---|
| **pop** | shrinks, grows, settles | 420 ms | Overview, info |
| **buzz** | quick swings of ±12° | 450 ms | Phone, alert, help |
| **beat** | two heartbeats | 700 ms | Performance |
| **hop** | jumps 4 px | 480 ms | Folder, calendar, book |
| **flicker** | blinks as it turns on | 520 ms | Screen, lightning |
| **scroll-in** | rises 5 px and fades in | 380 ms | Lists, logs |
| **slide** | slides from side to side | 480 ms | Sliders, terminal |
| **plug** | comes in from a corner | 420 ms | Connection, USB, link |
| **press** | sinks and returns | 320 ms | Camera, lock |
| **stamp** | lands from above | 460 ms | Shield, done |
| **rewind** | one turn backwards | 650 ms | History |
| **turn** | −35°, 12°, rest | 560 ms | Wrench, search, edit |
| **gear** | turns 60° | 400 ms | Preferences |
| **quarter** | turns 90° | 400 ms | Add, close |

On the web, put `data-gesture="pop"` on the `<svg>`, directly inside the button or link.

**The only loops allowed** are *spin*, one turn every 900 ms while a reload lasts (`.ds-busy`, `button.busy`), and the blinking cursor of the terminal icon while its section is open (GTK).

## Selection

Where the platform allows it, use a single background that **slides** between tabs or rows in 225 ms instead of fading one out and another in. Keep the hover surface separate from the selected one, so the pointer can cross the options without moving the active mark.

Tooltips appear without animation.
