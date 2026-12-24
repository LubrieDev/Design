# 10 · Icons

A family of **386 icons** drawn for this system. See them in the [specimen](../specimen/index.html#icons).

## Files

| Path | What it is |
|---|---|
| [icons/svg/](../icons/svg) | **The source.** SVG files that take the color of the text |
| [icons/android/](../icons/android) | Vector drawables, `ic_<name>.xml`, in white and ready to tint. Generated |
| [icons/icons.js](../icons/icons.js) | Every SVG in the `DESIGN_ICONS` object, and the names by group in `DESIGN_ICON_GROUPS`. Generated |
| [icons/window/](../icons/window) | Window control glyphs for GTK, 16 × 16 |
| [icons/build.py](../icons/build.py) | Rebuilds `android/` and `icons.js` from `svg/`, and updates the catalog and the icon counts |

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
| Calculator | `basic` · `scientific` · `swap` · `zoom_in` · `zoom_out` · `graph_reset` · `unit_degrees` · `unit_radians` · `unit_gradians` · `latex` · `full_precision` · `decimal_places` · `equals` · `approximate` · `result_format` |
| Device | `smartphone` · `devices` · `monitor` · `mirror` · `battery` · `battery_low` · `battery_charging` · `cpu` · `memory` · `storage` · `thermometer` · `performance` · `stability` · `vibrate` · `laptop` · `mouse` · `server` · `watch` · `screen_on` · `gpu` · `frequency` · `frame_rate` · `gauge` · `processes` · `sensors` · `remote_control` · `fastboot` · `recovery` · `flash_image` |
| Connectivity | `wifi` · `bluetooth` · `usb` · `link` · `network` · `globe` · `airplane` · `location` · `wifi_off` · `link_off` · `send_to_device` · `diagnosis` |
| Quick settings | `hotspot` · `nfc` · `mobile_data` · `data_saver` · `battery_saver` · `do_not_disturb` · `auto_rotate` · `brightness_auto` · `night_light` · `flashlight` · `screen_wake` · `screen_off` · `screen_timeout` · `text_size` · `touch_hold` |
| Apps | `package_install` · `package_extract` · `package_remove` · `clear_cache` · `clear_data` · `block` · `close_all` · `recents` · `default_apps` · `overlay` · `accessibility` |
| Files and data | `folder` · `folder_open` · `file` · `file_text` · `image` · `package` · `archive` · `database` · `chart` · `log` · `terminal` · `bookmark` · `tag` · `calendar` · `book` · `file_add` · `folder_add` · `attachment` · `print` · `qr_code` · `cloud_upload` · `cloud_download` · `branch` · `merge` · `commit` · `layers` · `diff` |
| Actions | `home` · `dashboard` · `grid` · `list` · `panel_left` · `refresh` · `restore` · `save` · `download` · `upload` · `external` · `edit` · `eraser` · `wrench` · `sliders` · `filter` · `sort` · `arrow_up` · `arrow_down` · `chevron_down` · `chevron_up` · `fullscreen` · `star` · `star_on` · `palette` · `power` · `logout` · `autoscroll` · `automation` |
| Security and status | `shield` · `shield_check` · `lock` · `unlock` · `key` · `eye` · `eye_off` · `info` · `help` · `success` · `error` · `warning` · `update` · `bug` · `bell` · `clock` · `alarm` · `timer` · `hourglass` · `bell_off` · `critical` · `device_unauthorized` · `superuser` |
| Media | `play` · `pause` · `stop` · `record` · `skip_next` · `skip_previous` · `camera` · `video` · `microphone` · `volume` · `volume_low` · `volume_off` · `call` · `call_end` · `sun` · `moon` · `headphones` · `music` · `shuffle` · `repeat` · `playlist` · `tv` · `subtitles` · `cast` · `crop` · `microphone_off` |
| People and messages | `user` · `users` · `user_add` · `user_check` · `contact` · `chat` · `chat_text` · `mail` · `mail_open` · `inbox` · `at` · `share` · `reply` · `forward` · `heart` · `heart_on` · `thumb_up` · `thumb_down` |
| Text | `text` · `heading` · `bold` · `italic` · `underline` · `strikethrough` · `align_left` · `align_center` · `align_right` · `align_justify` · `quote` · `code` · `checklist` · `list_numbered` · `table` |
| Weather and nature | `cloud` · `partly_cloudy` · `rain` · `snow` · `storm` · `wind` · `snowflake` · `drop` · `flame` · `leaf` · `umbrella` · `bolt` |
| Shopping and work | `cart` · `bag` · `store` · `credit_card` · `wallet` · `receipt` · `percent` · `gift` · `briefcase` · `graduation` · `target` · `trophy` · `flag` · `pin` · `puzzle` · `lightbulb` · `sparkles` · `rocket` |
| Places and leisure | `map` · `compass` · `building` · `car` · `bus` · `train` · `bike` · `coffee` · `gamepad` |
| Mathematics | `plane` · `function` · `sine` · `system` · `derivative` · `integral` · `area` · `roots` · `asymptote` · `trace` · `unit_circle` · `angle` · `vector` · `polar` · `infinity` · `sum` · `root` · `exponent` · `fraction` · `pi` · `matrix` · `axes_3d` · `cube` · `normal_line` · `secant` · `extrema` · `mean_value` · `taylor` · `inverse_function` · `transform_curve` · `reflect` · `solid_revolution` · `limit` · `derivative_prime` · `antiderivative` · `curve_add` · `curve_draw` · `riemann` · `intersection` · `domain` · `slope_field` · `regression` · `distribution` · `surface_3d` · `tangent_plane` · `graph` · `equation` · `inequality` · `solve` · `simplify` · `expand_terms` · `factorize` · `factor_tree` · `product` · `series` · `absolute_value` · `indexed_root` · `factorial` · `floor` · `verify` · `curves` · `implicit_curve` · `inequality_region` · `plane_grid` · `complex_plane` · `determinant` · `transpose` · `gamma_function` · `assign` · `steps` · `precondition` |
| Geometry | `point` · `segment` · `line` · `ray` · `midpoint` · `parallel` · `perpendicular` · `triangle` · `right_triangle` · `quadrilateral` · `polygon` · `circle` · `arc` · `sector` · `chord` · `circle_tangent` · `angle_bisector` · `perpendicular_bisector` · `altitude` · `centroid` · `circumcenter` · `incenter` · `orthocenter` · `apothem` · `measure` |

A few that need a word:

| Icon | Use |
|---|---|
| `restore` · `refresh` | Go back to the previous state · load again |
| `trash` · `clear_all` · `eraser` | Delete · clear everything, as AC on a calculator · clean up |
| `expand` · `chevron` | Unfold tools · a row that opens another page |
| `close` · `close_small` | Close a dialog · cancel inside a bar |
| `mirror` | Show the screen of another device |
| `performance` · `stability` | Live performance · crashes |
| `external` · `share` | Open outside the app · send to another app or person |
| `heart` · `star` | Like · add to favorites |
| `pin` · `location` | Keep at the top · a place on the map |
| `forward` · `go` | Forward a message · confirm on the keyboard |
| `roots` · `asymptote` · `trace` | Key points · asymptotes · follow a curve |
| `derivative` · `normal_line` · `secant` | Line that touches a curve · line at a right angle to it · line that cuts it at two points |
| `derivative_prime` · `antiderivative` | Graph of the derivative · graph of the antiderivative |
| `integral` · `area` · `riemann` | Integrate · area under a curve · the same area as a sum of rectangles |
| `mean_value` · `extrema` | Average height over an interval · highest and lowest points |
| `taylor` · `regression` | Polynomial that imitates a function near a point · line that fits scattered data |
| `inverse_function` · `reflect` · `transform_curve` | Swap x and y · mirror over an axis · move and scale |
| `curve_add` · `curve_draw` | Add another curve · sketch one by hand |
| `limit` · `domain` | Value a function approaches · interval where it is drawn |
| `segment` · `line` · `ray` · `vector` | Two ends · no ends · one end · magnitude and direction |
| `point` · `trace` · `target` | A point in a figure · follow a curve · a goal |
| `circle` · `unit_circle` · `polygon` | Circle with its radius · trigonometry · regular polygon |
| `arc` · `sector` · `chord` | Part of the circumference · slice of the disk · segment between two points of the circle |
| `right_triangle` · `altitude` | Triangle with a right angle · height of any triangle |
| `centroid` · `circumcenter` · `incenter` · `orthocenter` | Where the medians meet · center of the circle around the triangle · center of the circle inside it · where the altitudes meet |
| `measure` | Length of something, as a dimension line |
| `equals` · `approximate` · `result_format` | Exact result · decimal result · choose between the two |
| `full_precision` · `decimal_places` | Every digit of a result · how many digits to show |
| `verify` · `precondition` | Check that an equality is true · what must not happen for a result to hold |
| `equation` · `inequality` · `solve` | Equality with an unknown · less than or equal · find the value of *x* on the number line |
| `simplify` · `expand_terms` · `expand` | Many terms into one · one term into many · unfold tools |
| `factorize` · `factor_tree` | Write as a product · break a number into primes |
| `product` · `pi` · `gamma_function` | Product of a sequence · the number · the gamma function |
| `series` · `limit` | Infinite sum that approaches a value · value a function approaches |
| `absolute_value` · `floor` · `determinant` · `matrix` | Bars around *x* · bars with feet · bars around four entries · brackets around them |
| `transpose` | Turn the rows of a matrix into columns |
| `graph` · `plane` · `chart` · `function` | Graph of an expression · coordinate plane · data over time · a function as an object |
| `curves` · `intersection` · `implicit_curve` | List of curves · where two of them meet · curve given by an equation in x and y |
| `plane_grid` · `grid` · `table` | Grid lines of the plane · view as tiles · rows and columns |
| `complex_plane` · `vector` | Complex number on its axes · magnitude and direction |
| `latex` · `code` | Formula as LaTeX · source code |
| `assign` · `download` | Store a value in a variable · save a file |
| `steps` · `list` · `log` | Worked solution, step by step · plain list · record of events |
| `screen_on` · `vibrate` | Keep the screen awake · vibration |
| `screen_wake` · `screen_off` · `screen_on` · `screen_timeout` | Turn the screen on · turn it off · keep it awake · time until it turns off |
| `hotspot` · `wifi` · `mobile_data` | Share the connection · Wi-Fi · cellular signal |
| `nfc` · `vibrate` | Contactless, waves on one side · vibration, on both |
| `data_saver` · `battery_saver` | Use less data · use less battery |
| `do_not_disturb` · `bell_off` · `block` | Silence everything for a while · notifications off · disable or forbid |
| `brightness_auto` · `sun` | Brightness that adjusts itself · brightness or light theme |
| `night_light` · `moon` | Warm screen at night · dark theme |
| `auto_rotate` · `recovery` · `restore` | Screen turns with the device · recovery mode · go back to the previous state |
| `fastboot` · `automation` · `bolt` | Bootloader mode · actions that run on their own · power |
| `package_install` · `package_extract` · `package_remove` | Put an app on the device · save its installer · take it off |
| `clear_cache` · `clear_data` · `eraser` | Temporary files, nothing is lost · all the data, destructive · clean up |
| `close_all` · `recents` · `overlay` · `copy` | Close every open app · recent apps · window over other apps · copy |
| `default_apps` · `grid` | Apps chosen for each task · view as tiles |
| `gauge` · `performance` · `processes` | Speed test · live performance · what is running |
| `frequency` · `frame_rate` | Clock speed · frames per second |
| `flash_image` · `cpu` · `gpu` | Write an image to the device · processor · graphics processor |
| `diagnosis` · `stability` | Find what is wrong with a connection · crashes |
| `critical` · `warning` · `error` | Serious, act now · be careful · it failed |
| `autoscroll` · `sort` · `download` | Follow the end of a log · order a list · save a file |
| `send_to_device` · `send` · `upload` | To the phone · a message · to a server |
| `device_unauthorized` · `link_off` | Permission still to be accepted on the phone · disconnected |
| `superuser` · `root` | Root access, the prompt of a root shell · square root |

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
   The icon joins the catalog under **New**, and the specimen and the counts update themselves.
3. Move its name in the catalog to the group it belongs to, and run the script again. That table decides the groups and their order.
4. Run `python3 specimen/render.py icons family` to refresh the pictures of the README.
