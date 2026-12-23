# 5 · Motion

> Nothing moves on its own. Motion answers a change of state: a selection, an open section, a reload in progress. With reduced motion, everything jumps to its final state.

## Durations

| Token | ms | Use |
|---|---|---|
| `fast` | 80 | Panel dividers |
| `hover` | 120 | Sidebar row, window control glyph |
| `normal` | **150** | **Default transition** |
| `card` | 160 | Hover of a stat or a choice |
| `chevron` | 200 | Folding a section |
| `swap` | 220 | Change to the active variant of an icon |
| `slow` | 300 | Bars, status dots, gauges |
| `gear` | 400 | The gear that turns on hover |
| `gesture` | 320–700 | Icon gestures, below |

**Easing:** `ease-out` for entrances and gestures, `ease` for state changes, `ease-in-out` for swings. No elastic bounces.

On the web, `transition: var(--ds-transition)` covers background, border, shadow, color and opacity.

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
