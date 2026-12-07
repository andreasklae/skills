---
name: Layout
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/layout
updated: 2026-11-02
---

# Layout

Layout is how the screen answers "where am I, what matters, and what can I do next" before anyone
reads a label. Good layout is not a grid applied evenly; it is hierarchy made visible through
position, alignment, grouping, and space.

## The rule

**Order content by importance.** People read top to bottom and leading to trailing. Put the most
important content near the top and leading edge. Use standard system components so the order
flips automatically for right-to-left languages.

**Align, then indent.** Aligned items read as related. Indented items read as subordinate to the
item above. Use both deliberately; accidental alignment creates false relationships.

**Group related things.** Use negative space, container shapes, or separators to show what belongs
together and what does not. A divider is a claim about relationship; make sure it is true.

**Use progressive disclosure.** Show what is needed now, reveal detail on demand. Disclosure
controls, menus, nested views, and scrollable sections reduce the initial load without removing
functionality.

**Separate controls from content.** On platforms with Liquid Glass, controls float in a functional
layer above content. Let content extend beneath bars and sidebars; use scroll edge effects rather
than painting solid backgrounds behind controls.

## Adaptability

- **Key layout off available space, not device type or orientation.** Size classes (compact or
  regular, horizontal and vertical) describe the actual space. A device idiom does not.
- **Consider every combination** of horizontal and vertical size classes, in portrait and
  landscape, full screen, Split View, Slide Over, and resized windows.
- **Keep functionality constant as space changes.** You can change how much is visible — a tab
  bar becoming a sidebar, an overflow menu appearing — but not what the app can do.
- **Keep layout changes recognizable.** A resized iPad app should still feel like the same app,
  with the same hierarchy and platform conventions.
- **Let rows grow with text.** At larger Dynamic Type sizes, horizontally adjacent items may need
  to stack; single-line rows may need to become multi-line.
- **Scale background artwork to fill, never distort it.** Crop or extend; do not change the aspect
  ratio.

## Guides and safe areas

- Respect safe areas. The safe area is the part of the window not covered by hardware (Dynamic
  Island, camera housing, rounded corners) or system UI (status bar, toolbar, tab bar).
- Use layout guides and standard margins rather than magic numbers.
- Keep text at a comfortable measure. Very wide lines are hard to read; constrain the content
  column even when the window is wide.
- On macOS, windows resize fluidly. Do not pin critical content to a bottom bar that disappears
  when the window is short.
- On iPadOS, content should adapt to multitasking widths, not assume full screen.

## Hierarchy patterns

| Pattern | Use when | Watch out for |
| --- | --- | --- |
| Top-to-bottom stack | A single reading order | Long screens with no landmarks; add section headers |
| Sidebar + detail | Many top-level areas, desktop or regular width | More than two levels in the sidebar; hiding it by default |
| Tab bar | A few top-level sections on iPhone | More than five tabs; tabs that act instead of navigate |
| Split view | Master-detail on iPad or Mac | Three columns crammed into compact width |
| Cards | Related, self-contained content | Cards inside cards; every card the same weight |
| Disclosure | Secondary detail that most people do not need | Hiding the primary action behind a disclosure |
| Sheets | A focused task | Sheets on sheets; no visible exit |

## Spacing and alignment

- Use a consistent spacing scale. Arbitrary values produce a screen that looks almost aligned.
- Prefer fewer, larger spacing steps over many small ones. Grouping is clearer with decisive gaps.
- Align edges that should read as related; break alignment only to create deliberate emphasis.
- Keep optical alignment in mind for icons and asymmetric shapes. Geometric centering can look
  off-center.
- Give content room to breathe. A dense screen can still be calm if the groups are clear.

## Anti-patterns

- Fixed widths and heights that break in Split View or at large text.
- A layout designed only for portrait, or only for full screen.
- Three columns on a compact width.
- Critical actions in a bottom bar that a short macOS window clips.
- Content hidden under a toolbar or tab bar because safe areas were ignored.
- Every element in a card, and every card with the same visual weight.
- A grid that aligns everything, so nothing is emphasized.
- A "desktop" layout that is just the mobile layout stretched.

## Checklist

- [ ] The most important content is first in reading order.
- [ ] Alignment and indentation reflect real relationships.
- [ ] Related items are grouped; unrelated items are separated.
- [ ] Progressive disclosure is used instead of cramming.
- [ ] Controls and content are visually distinct; content extends beneath bars.
- [ ] Layout keys off size classes and available space, not device or orientation.
- [ ] Every size-class combination is considered.
- [ ] Functionality is constant across sizes; only visible density changes.
- [ ] Safe areas, margins, and layout guides are respected.
- [ ] Rows and columns adapt at the largest Dynamic Type size.
- [ ] Text measure is comfortable on wide screens.
- [ ] RTL and localization are tested.

## Sources

- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- `https://developer.apple.com/design/human-interface-guidelines/layout` › Visual hierarchy, Adaptability, Size classes, Guides and safe areas
- [Apple HIG — Windows](https://developer.apple.com/design/human-interface-guidelines/windows)
- [Apple HIG — Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking)

## Related

- [Typography](typography.md)
- [Materials](materials.md)
- [Navigation](../patterns/navigation.md)
- [Platforms: iOS](../platforms/ios.md), [iPadOS](../platforms/ipados.md), [macOS](../platforms/macos.md)
