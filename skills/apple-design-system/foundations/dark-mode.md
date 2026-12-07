---
name: Dark Mode
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/dark-mode
updated: 2026-11-02
---

# Dark Mode

Dark Mode is a systemwide appearance preference, not a theme toggle. People expect every app to
respect it, and many choose Auto so the appearance changes with the time of day while the app is
running. The design job is not "make a dark version"; it is "make one interface that works in both
appearances."

## The rule

**Do not offer an app-specific appearance setting.** An extra switch makes people adjust two
settings and can make the app look broken when it ignores the system choice. The rare exception is
a deliberately dark-only experience, such as immersive media viewing, where darkness serves the
content.

**Use semantic, adaptive colors.** System label, background, separator, and fill colors already
adapt. For custom colors, add a Color Set with light and dark variants; never hard-code a value or
invert one mechanically.

**Test both appearances, plus accessibility settings.** Check light, dark, Increase Contrast, and
Reduce Transparency, separately and together. A combination can reveal dark-on-dark text that
looked fine in either mode alone.

**Aim for at least 4.5:1 contrast** between foreground and background. For custom foreground and
background pairs, strive for 7:1, especially for small text.

## Color

- Dark Mode is not a straight inversion. Backgrounds are dimmer, foregrounds are brighter, but the
  relationship is tuned per color.
- Prefer system colors; they carry accessible variants.
- Soften large white areas in content images; pure white can glow against a dark surround.
- Keep the accent color's meaning. A brand color may need a lighter variant to stay legible on a
  dark surface.
- Do not use pure black as a default background unless the content calls for it; system backgrounds
  are designed for comfort and hierarchy.

## Icons and images

- Use SF Symbols wherever possible; they adapt to both appearances and to vibrancy.
- If a custom icon needs different treatment per appearance (for example, a dark outline on a dark
  background), provide both versions through an asset catalog.
- Test full-color images in both appearances. If an illustration's dark areas merge with a dark
  background, create a dark variant or adjust its palette.
- Use asset catalogs to keep light and dark assets under one name.

## Text

- Use system label colors: primary, secondary, tertiary, quaternary. They adapt automatically.
- Use system views for text fields and text views; they handle vibrancy and background changes.
- Avoid gray text chosen for light mode and reused unchanged in dark mode. A gray that reads as
  secondary on white can disappear on black.

## Anti-patterns

- A "Dark Mode" switch inside the app's settings.
- Pure black backgrounds with pure white body text everywhere.
- A custom gray that passes in light mode and fails in dark mode.
- Icons that vanish into the background because they have no outline or variant.
- Full-color illustrations with dark regions that merge into the dark background.
- Materials that become transparent enough to lose contrast when Reduce Transparency is on.
- Testing only the system default; never testing Auto or Increase Contrast.

## Checklist

- [ ] No app-specific appearance setting, unless the experience is intentionally dark-only.
- [ ] Semantic colors are used for labels, backgrounds, separators, and fills.
- [ ] Every custom color has light and dark variants.
- [ ] Text meets 4.5:1; custom small text aims for 7:1.
- [ ] Both appearances are tested with Increase Contrast and Reduce Transparency.
- [ ] SF Symbols are used for interface icons; custom icons have dark variants if needed.
- [ ] Full-color images and illustrations are checked in both appearances.
- [ ] Large white image backgrounds are softened.
- [ ] The app responds to Auto appearance changes while running.

## Sources

- [Apple HIG — Dark Mode](https://developer.apple.com/design/human-interface-guidelines/dark-mode)
- `https://developer.apple.com/design/human-interface-guidelines/dark-mode` › Best practices, Dark Mode colors, Icons and images, Text
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

## Related

- [Color](color.md)
- [Materials](materials.md)
- [SF Symbols](sf-symbols.md)
- [Accessibility](accessibility.md)
