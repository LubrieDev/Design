# 1 · Principles

A **quiet** interface: content leads and the chrome steps back. Everything else in these guides follows from the rules below. When a case is not covered, decide with them.

## The rules

1. **Neutral grays, no tint.** Surfaces are pure grays with zero saturation, neither bluish nor warm.
2. **One color: the accent.** Terracotta `#ba5b3c` by default. It appears **only** where something is interactive and active or focused: links, focus, switches that are on, checked boxes, usage bars, tags, favorites and the icon of the chosen option. Never on large backgrounds, headers or main buttons.
3. **The primary action is not the accent.** It is a **high-contrast neutral** button: near white on dark (`#efefef`), near black on light (`#191919`). The accent tells state, not hierarchy.
4. **Hairlines instead of shadows.** A translucent 1 px line defines every card. Surfaces **rest flat**: only what floats (menus, modals, popovers) casts a shadow.
5. **Soft, consistent radii.** 8 px for controls, 12 px for cards, 14 px for large surfaces. Full circles for window controls, status dots and bars.
6. **Light weights.** 400 for text, 500 for controls and labels, 600 for titles. **Never 700 or more.**
7. **Three levels of text, no more:** primary, dim and faint. Hierarchy comes from opacity, size and weight, not from color.
8. **States are layers of opacity**, not new colors. They work on any surface.
9. **Motion responds, it does not decorate.** An icon moves once, when something happens; a page or a view enters once, when it arrives. Nothing moves on its own except work in progress. Reduced motion turns it all off.
10. **Headers melt into the surface.** No bottom border and no shadow: the header shares the color of the content under it.
11. **Context has one place.** When an app works on one object at a time (a project, an account), a quiet card where the sidebar begins says which.
12. **Light and dark share one structure.** Same measures, same rules, different values. No screen is designed for a single theme.

## What the system does not do

- Decorative gradients, glass effects or background blur.
- Shadows on resting cards.
- Colored main buttons.
- Borders of 2 px or more, except the focus ring and the edge of a quote.
- Text at 700 or 800, or section titles in capitals.
- Colored icons in navigation: icons are monochrome and inherit the text color.
- Looping animations that do not mean work in progress.
- Semantic colors as decoration: green, yellow and red only mean *success, warning, error*.
