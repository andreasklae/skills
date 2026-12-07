---
name: Bars
type: component
source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
source_file: raw/apple-hig/tab-bars.md
updated: 2026-11-02
---

# Bars

Bars are the functional layer of the interface: they hold navigation, actions, titles, and status
while content scrolls beneath them. On Apple platforms they are Liquid Glass by default. The
design job is to put the right job in the right bar.

## The division of labor

| Bar | Job | Lives |
| --- | --- | --- |
| Tab bar | Switch between top-level sections | Bottom on iPhone; bottom or sidebar on iPad |
| Navigation bar | Title, back button, actions for the current screen | Top of a navigation stack |
| Toolbar | Actions on the current view | Bottom on iPhone, top on iPad/Mac |
| Sidebar | Navigate a hierarchy or many top-level areas | Leading edge on iPad/Mac |
| Status bar | System status (time, battery, connectivity) | Top edge; app content stays clear |
| Menu bar | Every command in the app | Top of the screen on Mac only |

**Tabs navigate; toolbars act.** A tab bar that performs actions, or a toolbar that changes
sections, breaks the model people carry from every other app.

## Tab bars

- Visible while people navigate; a modal may cover it temporarily.
- Few tabs. Prefer the smallest number that covers the top-level sections.
- Avoid overflow into a More tab; rethink the structure instead.
- Never disable or hide a tab because its content is empty; explain the empty state.
- Labels under or beside icons; single words where possible.
- SF Symbols, fill variant preferred.
- Badges only for critical information.
- Do not color tab labels like the content behind them.
- On iPadOS, let the system adapt the tab bar: at regular width it can appear at the top or become
  a sidebar (iPadOS 18+). Do not force a bottom tab bar on iPad when the system offers the adapted
  form, and keep the same destinations when the form changes.

## Navigation bars

- Show the current screen's title. Use a large title when the content benefits from it; collapse
  to an inline title on scroll if the platform supports it.
- Back button on the leading edge, labeled with the previous screen's title where practical.
- Primary actions on the trailing edge; secondary actions in a More menu.
- Avoid crowding. If there are too many actions, move them into the content or a menu.
- The navigation bar is not a toolbar. Do not put a row of unrelated actions in it.

## Toolbars

- Deliberate items only; every item competes for space.
- Define overflow behavior as the view narrows; the system provides the overflow menu on macOS and
  iPadOS.
- Use a More menu for less important actions, and only when needed.
- Standard components keep corner radii concentric with the bar.
- Reduce custom backgrounds and tinted controls; let content inform the bar's appearance.
- On iPadOS and macOS, consider toolbar customization for action-heavy apps.
- Temporarily hiding a toolbar is acceptable for immersive content, but provide a reliable way to
  restore it.

## Sidebars

- At most two levels of hierarchy.
- Succinct group labels; omit unnecessary words.
- Let people hide and show the sidebar with the platform's standard interaction.
- Use SF Symbols or custom symbols, not bitmaps.
- Accent-colored icons by default; fixed colors only for meaning.
- Extend rich content beneath the sidebar, with a background extension effect where needed.

## Status bars

- The status bar belongs to the system. Do not cover it, and do not draw your own.
- Keep content inside the safe area so the status bar and hardware cutouts do not obscure it.
- Prefer the system's light/dark status bar appearance over a fixed color.
- Hiding the status bar is rare; if you do, provide a way to restore it.

## Liquid Glass and bars

- Bars are the canonical Liquid Glass surface. Let system components carry it.
- Do not add a solid background behind a bar to "make it readable"; use a scroll edge effect or
  adjust the content's resting state.
- Over rich media, prefer a monochrome bar and let the glass pick up the content.
- Tint one primary control at most; do not tint every item in the bar.
- Respect Reduce Transparency: the bar should become more opaque or solid, not unreadable.

## Anti-patterns

- A custom bottom bar that combines navigation and actions.
- A navigation bar with five unrelated buttons.
- A toolbar item that overflows on a common window width.
- A sidebar with a deep hierarchy and no content list.
- A tab bar hidden on scroll, so people lose their location.
- A status bar covered by a custom header.
- A solid opaque bar with a fake blur.
- A glass bar over a bright image with unreadable labels and no dimming.
- Tinting every toolbar item with the accent color.

## Checklist

- [ ] Each bar has one job: navigation, actions, title, or status.
- [ ] Tab bars navigate; toolbars act.
- [ ] Tabs are few, visible, labeled, and never disabled for empty content.
- [ ] Navigation bar titles and back behavior are clear.
- [ ] Toolbar items are deliberate and have defined overflow.
- [ ] Sidebars have at most two levels and can be hidden.
- [ ] Status bar is respected; content stays inside the safe area.
- [ ] Bars use system Liquid Glass; custom backgrounds are avoided.
- [ ] One primary control is tinted at most.
- [ ] Reduce Transparency and Increase Contrast are handled.
- [ ] Bars remain legible over the content that scrolls beneath them.

## Sources

- [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- [Apple HIG — Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- [Apple HIG — Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)
- [Apple HIG — Status bars](https://developer.apple.com/design/human-interface-guidelines/status-bars)
- [Apple HIG — The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar)

## Related

- [Navigation](../patterns/navigation.md)
- [Materials](../foundations/materials.md)
- [Layout](../foundations/layout.md)
- [Platforms: iOS](../platforms/ios.md), [iPadOS](../platforms/ipados.md), [macOS](../platforms/macos.md)
