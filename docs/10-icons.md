# 10 · Icons

A family of **160 icons** drawn for this system. See them in the [specimen](../specimen/index.html#icons).

## Files

| Path | What it is |
|---|---|
| [icons/svg/](../icons/svg) | **The source.** SVG files that take the color of the text |
| [icons/android/](../icons/android) | Vector drawables, `ic_<name>.xml`, in white and ready to tint. Generated |
| [icons/icons.js](../icons/icons.js) | Every SVG in the `DESIGN_ICONS` object. Generated |
| [icons/window/](../icons/window) | Window control glyphs for GTK, 16 × 16 |
| [icons/build.py](../icons/build.py) | Rebuilds `android/` and `icons.js` from `svg/` |

## Drawing

- Canvas of **28 × 24** (`emoji` is 24 × 24), stroke of **1.65**, round caps and joins.
- No fill, except for active states (`shift_on`, `star_on`…) and dots.
- One color, that of the text.
- The canvas is not square and leaves air around the drawing: set the **height** and keep the width automatic. A height of 20 px looks like a regular 16 px icon.

## Catalog

| Group | Icons |
|---|---|
| Keyboard | `backspace` · `enter` · `shift` · `shift_on` · `caps_lock` · `space` · `emoji` · `keyboard` · `done` · `go` · `search` · `send` |
| Editing | `undo` · `redo` · `cut` · `copy` · `clipboard` · `select_all` · `cursor_left` · `cursor_right` · `trash` · `clear_all` |
| Navigation | `back` · `chevron` · `expand` · `close` · `close_small` · `more` · `settings` · `history` · `check` |
| Calculator | `basic` · `scientific` · `swap` · `zoom_in` · `zoom_out` · `graph_reset` · `unit_degrees` · `unit_radians` · `unit_gradians` |
| Device | `smartphone` · `devices` · `monitor` · `mirror` · `battery` · `battery_low` · `battery_charging` · `cpu` · `memory` · `storage` · `thermometer` · `performance` · `stability` · `vibrate` |
| Connectivity | `wifi` · `bluetooth` · `usb` · `link` · `network` · `globe` · `airplane` · `location` |
| Files and data | `folder` · `folder_open` · `file` · `file_text` · `image` · `package` · `archive` · `database` · `chart` · `log` · `terminal` · `bookmark` · `tag` · `calendar` · `book` |
| Actions | `home` · `dashboard` · `grid` · `list` · `panel_left` · `refresh` · `restore` · `save` · `download` · `upload` · `external` · `edit` · `eraser` · `wrench` · `sliders` · `filter` · `sort` · `arrow_up` · `arrow_down` · `chevron_down` · `chevron_up` · `fullscreen` · `star` · `star_on` · `palette` · `power` · `logout` |
| Security and status | `shield` · `shield_check` · `lock` · `unlock` · `key` · `eye` · `eye_off` · `info` · `help` · `success` · `error` · `warning` · `update` · `bug` · `bell` · `clock` · `alarm` |
| Media | `play` · `pause` · `stop` · `record` · `skip_next` · `skip_previous` · `camera` · `video` · `microphone` · `volume` · `volume_low` · `volume_off` · `call` · `call_end` · `sun` · `moon` |
| Mathematics | `plane` · `function` · `sine` · `system` · `derivative` · `integral` · `area` · `roots` · `asymptote` · `trace` · `unit_circle` · `angle` · `vector` · `polar` · `infinity` · `sum` · `root` · `exponent` · `fraction` · `pi` · `matrix` · `axes_3d` · `cube` |

A few that need a word:

| Icon | Use |
|---|---|
| `restore` · `refresh` | Go back to the previous state · load again |
| `trash` · `clear_all` · `eraser` | Delete · clear everything, as AC on a calculator · clean up |
| `expand` · `chevron` | Unfold tools · a row that opens another page |
| `close` · `close_small` | Close a dialog · cancel inside a bar |
| `mirror` | Show the screen of another device |
| `performance` · `stability` | Live performance · crashes |
| `external` | Open outside the app |
| `roots` · `asymptote` · `trace` | Key points · asymptotes · follow a curve |

To add something use `zoom_in`, and to paste use `clipboard`.

## Use on the web

```html
<script src="icons/icons.js"></script>

<button class="ds-icon-btn" title="Copy" id="copy"></button>
<script>
  document.getElementById('copy').innerHTML = DESIGN_ICONS.copy;
</script>
```

Each one carries the `ds-icon` class. Components already set its size; anywhere else, change `--ds-icon-size`.

## Use on Android

Copy the drawables you need to `res/drawable/` and tint them. `back` and `chevron` flip on their own in right-to-left languages.

## Add or change one

1. Edit or create `icons/svg/<name>.svg` using only `<path>`, with `currentColor` for strokes and fills.
2. Run `python3 icons/build.py`.
3. Add it to the table above and to `ICON_GROUPS` in `specimen/index.html`.
