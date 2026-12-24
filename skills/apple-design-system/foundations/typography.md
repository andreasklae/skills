---
name: Typography
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/typography
updated: 2026-11-02
---

# Typography

Type carries the hierarchy before people read a word. On Apple platforms the default is the
system font — San Francisco on iOS, iPadOS, macOS, tvOS, and visionOS; New York for serif voices
— because it is designed for these screens, supports Dynamic Type, and matches SF Symbols in
weight and scale. A custom typeface is a deliberate brand choice, not a shortcut to "better"
design.

## The rule

**Use system fonts and text styles by default.** They give you a legible hierarchy, Dynamic Type,
Bold Text support, optical sizes, and weight matching with SF Symbols. Do not embed system fonts;
use the platform APIs.

**Minimize the number of typefaces.** One family with several weights and sizes beats three
families fighting for attention. A display face can live in headlines and moments; body text stays
in the system face unless the brand can carry the accessibility cost.

**Hierarchy comes from size, weight, and color — not from more fonts.** Apple's text styles are
already a hierarchy. Use them before inventing a scale.

**Type must survive the largest accessibility size.** A layout that looks perfect at the default
size and clips at AX5 is not finished.

## The type families

| Family | Use |
| --- | --- |
| SF Pro | Default sans serif for iOS, iPadOS, macOS, tvOS, visionOS |
| SF Compact | Narrower variant for space-constrained layouts (watchOS, some controls) |
| SF Mono | Code, technical data, fixed-width contexts |
| SF Rounded | Soft, rounded voice for friendly interfaces |
| New York | Serif for editorial content, reading, and brand display |
| SF Arabic, Armenian, Georgian, Hebrew, and Indic variants | Script-specific text; use the localized variant rather than forcing Latin forms |

SF Symbols use the same nine weights as San Francisco, which is why a symbol and adjacent text can
match exactly.

## iOS and iPadOS text styles (default Large size)

| Style | Weight | Size | Leading | Emphasized |
| --- | --- | --- | --- | --- |
| Large Title | Regular | 34 pt | 41 pt | Bold |
| Title 1 | Regular | 28 pt | 34 pt | Bold |
| Title 2 | Regular | 22 pt | 28 pt | Bold |
| Title 3 | Regular | 20 pt | 25 pt | Semibold |
| Headline | Semibold | 17 pt | 22 pt | Semibold |
| Body | Regular | 17 pt | 22 pt | Semibold |
| Callout | Regular | 16 pt | 21 pt | Semibold |
| Subheadline | Regular | 15 pt | 20 pt | Semibold |
| Footnote | Regular | 13 pt | 18 pt | Semibold |
| Caption 1 | Regular | 12 pt | 16 pt | Semibold |
| Caption 2 | Regular | 11 pt | 13 pt | Semibold |

## macOS text styles

| Style | Weight | Size | Line height | Emphasized |
| --- | --- | --- | --- | --- |
| Large Title | Regular | 26 pt | 32 pt | Bold |
| Title 1 | Regular | 22 pt | 26 pt | Bold |
| Title 2 | Regular | 17 pt | 22 pt | Bold |
| Title 3 | Regular | 15 pt | 20 pt | Semibold |
| Headline | Bold | 13 pt | 16 pt | Heavy |
| Body | Regular | 13 pt | 16 pt | Semibold |
| Callout | Regular | 12 pt | 15 pt | Semibold |
| Subheadline | Regular | 11 pt | 14 pt | Semibold |
| Footnote, Caption 1 | Regular | 10 pt | 13 pt | Semibold, Medium |
| Caption 2 | Medium | 10 pt | 13 pt | Semibold |

The full tables for every Dynamic Type size are in `https://developer.apple.com/design/human-interface-guidelines/typography` › Specifications.

**macOS does not support Dynamic Type.** On the Mac, use system text styles and dynamic system
font variants, and test with the accessibility display and text-size settings. Do not promise an
in-app text-size setting or iOS-style text scaling in a Mac spec.

## Sizes and weights

- iOS/iPadOS default 17 pt, minimum 11 pt. macOS default 13 pt, minimum 10 pt.
- Avoid Ultralight, Thin, and Light for small text. Prefer Regular, Medium, Semibold, or Bold.
- If you use a thin custom weight, increase the size beyond the minimum to compensate.
- Use emphasized weights (bold trait) for hierarchy rather than adding a new font.

## Dynamic Type

- Dynamic Type is an iOS, iPadOS, tvOS, visionOS, and watchOS feature. macOS uses standard font
  APIs instead; do not claim Dynamic Type support in a Mac app.
- Use text styles and let them scale. Do not set fixed point sizes for body content.
- Verify the largest accessibility size: no clipping, no overlap, no lost hierarchy.
- Increase the size of meaningful icons as text grows. SF Symbols scale automatically.
- Keep truncation to a minimum. Let labels use as many lines as they need.
- At large sizes, stack horizontally adjacent items; reduce columns; let rows grow.
- Keep the most important content first, even when everything grows.

## Hierarchy

- Use size for level, weight for emphasis, and color for secondary information. Do not use all
  three at once on every element.
- Keep relative hierarchy intact at every text size. If the title and body become the same size,
  the screen loses its order.
- Prefer left alignment for body text. Center alignment is for short, display-like text.
- Keep line length comfortable. Wide columns need more leading; constrained rows can use tighter
  leading, but not for three or more lines.
- Use tracking adjustments only for mockups; the system font adjusts tracking dynamically at
  runtime.

## Custom fonts

Custom fonts are allowed, but they inherit obligations:

- Meet the minimum sizes and legibility bar.
- Implement Dynamic Type and Bold Text behavior; do not rely on the system to do it for a custom
  face.
- Provide all weights and styles you use; avoid synthetic bold and oblique.
- Test at the largest accessibility size and in every language you ship.
- Keep the custom face for display, brand, or content moments; navigation and controls usually
  belong to the system face.

## Anti-patterns

- A 10 pt caption in Light weight on a light background.
- Five typefaces because each section has a "vibe".
- Fixed 14 pt body text that ignores Dynamic Type.
- A headline that scales but a button label that does not, so the button clips.
- All-caps body text with wide tracking; it is harder to read and rarely earns the space.
- Custom fonts with no bold or italic variants, synthesized by the renderer.
- Centered paragraphs longer than two lines.
- Using color alone to distinguish a heading from body text.

## Checklist

- [ ] System text styles or a documented custom scale are used consistently.
- [ ] Body text meets the platform default and minimum sizes.
- [ ] No Light/Thin weights for small text.
- [ ] Dynamic Type works at the largest accessibility size; no clipping or overlap.
- [ ] Hierarchy survives the largest text size.
- [ ] Custom fonts support Dynamic Type, Bold Text, and all needed weights.
- [ ] SF Symbols match adjacent text weight.
- [ ] Line length and leading are comfortable for the content.
- [ ] Localized and right-to-left text is tested.

## Sources

- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- `https://developer.apple.com/design/human-interface-guidelines/typography` › Ensuring legibility, Conveying hierarchy, Using system fonts, Using custom fonts, Supporting Dynamic Type, Specifications
- [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)

## Related

- [Accessibility](accessibility.md)
- [SF Symbols](sf-symbols.md)
- [Color](color.md)
- [003 System type and Dynamic Type](../decisions/003-system-type-and-dynamic-type.md)
