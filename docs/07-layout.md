# 7 · Layout

## App

For an app with several sections. With a single one, leave the sidebar out and keep the content and its measures.

```
┌──────────────┬──────────────────────────────────────────────────┐
│     Name     │ Page title                     ◌ ⋮     (–)(▢)(×) │ ← header 48, no border
│              │                                                  │
│ [⌕ Search  ] │   Group title                                    │ ← outside the card
│              │   ┌──────────────────────────────────────────┐   │
│ ▣ Active row │   │ list row, 44                        pill │   │ ← radius 12
│ ▢ Row        │   ├──────────────────────────────────────────┤   │
│ ▢ Row        │   │ row                                      │   │
│              │   └──────────────────────────────────────────┘   │
│ Section    ⌄ │   ┌───────────────────┐ ┌────────────────────┐   │
│ ▢ Row        │   │ card              │ │ card               │   │ ← gap 12
│ ▢ Row        │   └───────────────────┘ └────────────────────┘   │
│              │                                 [Cancel] [Save]  │ ← primary on the right
└──────────────┴──────────────────────────────────────────────────┘
  240–300 (24%)    content: up to 1000, margins 20 / 24 / 28 / 24
```

- **Sidebar:** `clamp(240px, 24vw, 300px)`. In GTK, `AdwOverlaySplitView` with `min_sidebar_width` 240, `max_sidebar_width` 300 and `sidebar_width_fraction` 0.24.
- **Content:** scrolls and stays centered. In GTK, `AdwClamp` with `maximum_size` 1000 and `tightening_threshold` 800.
- **Header:** transparent, the color of the content. The app name sits in the header of the sidebar.

### Building a page

- **Groups:** the title outside, then a boxed list or a row of cards, 12 apart.
- **Hero:** only when the page is about one object. Title, subtitle, actions and, if there is one, its main figure.
- **Actions:** in the header as icons, or at the end of their group. The primary button goes on the right.

## Editor

```
┌──┬──────────────┬──────────────────────────────┬────────────┐
│▤ │ [▦][⌕][☆]    │ [ Document ✕ ] [+]           │ (–)(▢)(×)  │ ← tabs work as a selector
│  ├──────────────┼──────────────────────────────┼────────────┤
│▤ │ file         │                              │            │
│▤ │ ▣ active     │   Title                      │  outline   │
│  │ file         │   text 16 / 1.5, 700 wide    │            │
│  │              │   ┌ callout ─────────────┐   │            │
│  │              │   └──────────────────────┘   │            │
└──┴──────────────┴──────────────────────────────┴────────────┘
```

- Continuous 1 px dividers between the tool strip, the side panels and the document.
- Side panels use `sidebar`; the document uses `window`.
- The status bar, if there is one, is a small floating card at the bottom right.

## Adapting

| Width | Behavior |
|---|---|
| Above 820 | Fixed sidebar and content |
| 820 or less | The sidebar hides and opens on demand |
| Phone | Gap 8, cards with radius 10, title in Fluvent Serif, navigation in a floating pill |

`design.css` handles the first two. On a narrow screen, `data-sidebar="shown"` on `.ds-app` opens the sidebar and `"hidden"` closes it.

Content never goes past **1000 px** in app pages or **700 px** in reading text.
