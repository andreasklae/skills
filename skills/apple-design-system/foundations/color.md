---
name: Color
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/color
updated: 2026-11-02
---

# Color

Color is a communication system. It can carry brand, status, hierarchy, and feedback — but only
if a color means one thing and keeps meaning it in light, dark, increased contrast, and on every
display. Treat a palette as a set of roles, not a set of hex values.

## The rule

**One color means one thing.** If the accent color marks interactive elements, do not also use it
for decorative text. If red means destructive, do not use it for a neutral badge. Consistency is
what makes color readable as information.

**Use semantic colors.** Apple's system colors are named by role, not appearance: label,
secondary label, tertiary label, separator, background, secondary background, fill, tint. They
adapt automatically to light, dark, Increase Contrast, vibrancy, and Liquid Glass. Hard-coding a
system color's current value breaks all of that.

**Every custom color needs three variants.** Light, dark, and an increased-contrast version with
significantly more visual differentiation. If the app ships in one appearance, it still needs both
for Liquid Glass adaptivity.

**Nothing is conveyed by color alone.** Pair color with a shape, icon, label, or pattern. This is
an accessibility requirement, not a stylistic preference.

## System colors vs custom colors

| Use system colors when | Use custom colors when |
| --- | --- |
| You need labels, separators, backgrounds, fills, or standard status colors | The brand needs a specific hue that system colors cannot express |
| You want automatic light/dark/Increase Contrast behavior | You can supply and test every variant |
| You are building standard controls and bars | The color carries product meaning, not just decoration |

Do not redefine a semantic color's meaning. The separator color is not a text color; secondary
label is not a background.

## Accent color

- The accent color is the app's interactive identity: selection, links, primary actions, focused
  controls, and often sidebar icons.
- Use it sparingly. If everything is accented, nothing is.
- On colorful content, prefer a monochromatic treatment for bars and controls, or choose an
  accent with enough separation from the content behind it.
- On macOS, people can change the system accent color and expect sidebar icons to follow. Use
  fixed colors only when the color carries a specific meaning (for example, a VIP marker).

## Liquid Glass color

Liquid Glass has no inherent color; it takes color from the content behind it. When you tint it:

- Reserve tint for elements that truly need emphasis: a primary action, a status indicator.
- For a prominent action, tint the **background**, not the symbol or label.
- Do not tint the background of multiple controls in the same bar. One prominent control is the
  point.
- Over visually rich content, prefer a monochromatic appearance for toolbars and tab bars.
- Keep the resting state of content behind controls legible. A colorful image may scroll under a
  bar, but the default position must not destroy contrast.

Read [Materials](materials.md) for when glass belongs in the interface at all.

## Inclusive color

- Avoid red-green and blue-orange as the only distinction between states or series.
- Consider cultural meaning: red can signal danger in one culture and good fortune in another.
- Test with a color-blindness filter and in grayscale.
- Let people customize chart colors or game character colors where color is part of the content.

## Color management

- Apply a color profile to images. sRGB is the safe default; Display P3 gives richer color on
  wide-color displays.
- For wide color, use Display P3 at 16 bits per channel and export PNG.
- Provide color-space-specific variants only when a P3 color clips or becomes indistinguishable
  on sRGB. Most P3 colors are fine on sRGB displays.

## Applying a palette

A workable Apple-platform palette has four to six roles, not twenty swatches:

| Role | What it does | Example |
| --- | --- | --- |
| Surface | The base background | `systemBackground` / `background` |
| Elevated surface | Cards, grouped content, sheets | `secondarySystemBackground` / `underPageBackground` |
| Content | Primary text and icons | `label` |
| Secondary content | Supporting text, metadata | `secondaryLabel` |
| Accent | Interactive elements and selection | App accent / `tintColor` |
| Signal | Success, warning, destructive | `systemGreen`, `systemOrange`, `systemRed` |

Give each custom role a light value, a dark value, and an increased-contrast value. Name the role
in code (`color.surface`, `color.content.secondary`), never the hex.

## Anti-patterns

- A brand color used for body text because it looks nice.
- Gray text that measures 2.8:1 on white.
- Error red that is also the brand accent, so errors look like calls to action.
- Hard-coded `#007AFF` instead of the system accent.
- A custom color with only a light variant, inverted automatically for dark mode.
- Status conveyed only by a colored dot.
- Tinting every control in a toolbar with the accent color.
- Gradients behind text with no contrast check at the darkest and lightest points.

## Checklist

- [ ] Every color role has one meaning, used consistently.
- [ ] System colors are used for standard roles; custom colors have light, dark, and
      increased-contrast variants.
- [ ] All text meets 4.5:1 or 3:1 in both appearances and Increase Contrast.
- [ ] No state or category relies on color alone.
- [ ] The accent color is reserved for interaction and selection, not decoration.
- [ ] Liquid Glass tint is used on one primary control, on the background, not on every control.
- [ ] Images have the right color profile; wide-color assets are P3 where appropriate.
- [ ] The palette still reads in grayscale.

## Sources

- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- `https://developer.apple.com/design/human-interface-guidelines/color` › Best practices, Inclusive color, System colors, Liquid Glass color, Color management
- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

## Related

- [Dark Mode](dark-mode.md)
- [Materials](materials.md)
- [Accessibility](accessibility.md)
- [Typography](typography.md)
- [002 Semantic colors](../decisions/002-semantic-colors.md)
- [004 Liquid Glass is functional](../decisions/004-liquid-glass-is-functional.md)
