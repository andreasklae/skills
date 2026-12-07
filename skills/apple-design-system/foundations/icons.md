---
name: Icons
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/icons
updated: 2026-11-02
---

# Icons

An interface icon — a glyph — expresses one concept in a form people recognize instantly. It is
not an app icon: interface icons are streamlined, usually monochrome, and sized to sit beside text.
App icons carry the product's personality; interface icons carry meaning.

The default source is [SF Symbols](sf-symbols.md). Draw a custom icon only when the library has no
adequate concept.

## The rule

**One concept per icon.** Simplify until the metaphor is immediate. Detail that cannot be read at
the smallest size is noise.

**Use a consistent visual language.** All icons in an app share size, level of detail, stroke
weight (or weight), perspective, and optical density. A camera next to a heart next to an alarm
clock should look like they belong to the same set, even if their bounding boxes differ.

**Match the weight of adjacent text.** Unless you intentionally emphasize the icon, use the same
weight as the text. SF Symbols make this exact.

**Optically center, not geometrically center.** Asymmetric shapes carry more visual weight on one
side. Add padding or nudge the glyph so it looks centered, even if the bounding box is not.

**Use vector assets.** PDF or SVG scales cleanly; PNG needs multiple resolutions and is best left
for app icons and rich imagery. A custom SF Symbol is the better route for a glyph that must match
system symbols.

**Label every meaningful icon.** Icon-only controls need an accessibility label. Decorative icons
are hidden from assistive technology. If the icon can be misinterpreted, add visible text.

## Interface icons vs app icons

| Interface icon | App icon |
| --- | --- |
| One concept, simplified | Product identity |
| Monochrome or tinted by the system | Rich color, layers, depth |
| Sized to text or control | Sized by the platform mask |
| Vector preferred | Layered Icon Composer file or bitmap |
| Labeled for accessibility | Name appears elsewhere; text inside is rare |
| Drawn or SF Symbol | Designed as a brand asset |

Do not use the same artwork for both. An app icon shrunk into a toolbar loses detail; a toolbar
glyph blown up as an app icon looks empty.

## Standard icon meanings

People already know a set of metaphors. Use them unless your product has a strong reason not to:

| Concept | Symbol | Notes |
| --- | --- | --- |
| Share | `square.and.arrow.up` | The share "sharrow"; do not substitute a generic arrow |
| Search | `magnifyingglass` | |
| Settings | `gear` or `gearshape` | Gear for app settings; gearshape for preferences |
| Delete | `trash` | Destructive; pair with confirmation or undo |
| Add | `plus` | |
| Close / dismiss | `xmark` | Not a back button |
| More | `ellipsis` | Horizontal for inline, vertical for menus |
| Back | `chevron.backward` / `chevron.left` | Directional; mirrors in RTL |
| Forward / disclosure | `chevron.forward` / `chevron.right` | |
| Favorite | `heart` / `heart.fill` | Fill indicates selected |
| Edit | `pencil` | |
| Filter | `line.3.horizontal.decrease` | |
| Sort | `arrow.up.arrow.down` | |
| Information | `info.circle` | |
| Warning | `exclamationmark.triangle` | |
| Error | `xmark.circle` / `exclamationmark.circle` | |

Names are SF Symbols; verify availability with `scripts/sfsymbols.py`.

## State and selection

- Standard components (toolbars, tab bars, buttons) update selected appearance automatically. You
  usually do not need separate selected/unselected assets.
- Use fill to indicate selection where the platform expects it, especially tab bars.
- Use slash variants for unavailable or muted states, not as a generic "no".
- Do not rely on color alone for selected state; pair it with fill, a checkmark, or a background.

## Inclusive iconography

- Prefer gender-neutral human figures.
- Avoid gestures, symbols, and metaphors that mean different things across cultures.
- Avoid text inside icons unless the character is essential; localize it when you do.
- Provide right-to-left variants for directional icons when the platform does not flip them.
- Avoid replicas of Apple hardware; hardware changes and dates the interface.

## Anti-patterns

- A custom icon for a concept SF Symbols already has.
- Icons from three different families with different stroke weights.
- A 16 pt icon next to 17 pt text, optically too heavy or too light.
- An icon-only button with no label and no tooltip.
- A heart outline used for "like" and a heart fill used for "favorite" on the same screen with no
  explanation.
- A bitmap icon that blurs on a Retina display.
- A trash can used for "remove from list" when the action is reversible and non-destructive.
- An icon that needs a legend to be understood.

## Checklist

- [ ] Every icon expresses one concept and is recognizable at its smallest size.
- [ ] All icons share weight, detail, perspective, and optical density.
- [ ] Icon weight matches adjacent text.
- [ ] Asymmetric icons are optically centered.
- [ ] Vector or SF Symbol assets are used; no unnecessary bitmaps.
- [ ] Selected, disabled, and unavailable states are handled.
- [ ] Every meaningful icon has an accessibility label; decorative icons are hidden.
- [ ] Directional icons flip for right-to-left languages.
- [ ] No Apple hardware replicas; no text unless essential.
- [ ] Standard metaphors are used for standard actions.

## Sources

- [Apple HIG — Icons](https://developer.apple.com/design/human-interface-guidelines/icons)
- `https://developer.apple.com/design/human-interface-guidelines/icons` › Best practices, Standard icons
- [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
- [Apple HIG — App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons)

## Related

- [SF Symbols](sf-symbols.md)
- [App icons](app-icons.md)
- [Accessibility](accessibility.md)
- [Writing](writing.md)
