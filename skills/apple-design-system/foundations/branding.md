---
name: Branding
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/branding
updated: 2026-11-02
---

# Branding

Brand is how people recognize you; the platform is how they know what to do. The two are not in
conflict. Apple's answer is to let familiar components carry navigation and controls, and let
identity live in color, type, imagery, voice, and a few defining moments. Branding that fights the
platform feels foreign; branding that disappears feels like a template.

## The rule

**Brand defers to content.** Screen space used for a logo is space not used for the thing people
came for. People already know which app they opened.

**Use the accent color judiciously.** Brand color works best on primary actions, selection, and
status. Using it on every control overwhelms the interface and dilutes its meaning. To express
brand through color, move it into the content layer where it can scroll beneath glass controls.

**Use familiar components.** People trust what they recognize. Customize appearance if you must,
but preserve sizing, placement, and behavior. A restyled system component is safer than a new
interaction.

**Custom type is a commitment.** If the brand owns a typeface, use it for headlines and display,
and keep system fonts for body and captions. Verify legibility at all sizes, Dynamic Type, Bold
Text, and localization.

**Keep the voice consistent.** The brand's tone lives in every label, error, empty state, and
permission prompt — not only in marketing copy.

**Do not put the logo everywhere.** A logo in the navigation bar, the launch screen, the empty
state, and the footer is three too many. Use it where it provides context, not as wallpaper.

**Do not use the launch screen as a branding surface.** It disappears too quickly to communicate.
If you need a welcome moment, put it at the start of onboarding.

## Where brand can live

| Layer | Brand expression | Constraint |
| --- | --- | --- |
| App icon | Full identity, layers, color, depth | Platform mask, no UI replicas or hardware |
| Accent color | Primary actions, selection, status | One meaning; reserved, not sprayed |
| Typography | Display and headlines | Body remains legible and accessible |
| Imagery and illustration | Content, empty states, onboarding | Must work in both appearances |
| Voice and tone | Every word in the product | Plain, localized, consistent |
| Signature moment | One interaction or transition | Must serve the product, not delay it |
| Content layer | Color, texture, artwork | Must not fight control legibility |

## Anti-patterns

- The brand color on every button, bar, and link.
- A custom navigation bar because the standard one "doesn't feel like us".
- A logo in the navigation bar on every screen.
- A branded launch screen that flashes for half a second.
- A display font used for body copy, then shrunk to 13 pt.
- Brand voice that disappears in errors and settings, which sound like a different product.
- A signature animation on every screen, so nothing is signature.
- A brand palette with no dark or increased-contrast variants.

## Checklist

- [ ] The standard components carry navigation and controls; customization preserves behavior.
- [ ] The accent color is reserved for interaction and status, not decoration.
- [ ] Brand color in the content layer does not reduce control legibility.
- [ ] Custom type is limited to display; body uses a legible, accessible face.
- [ ] Voice is consistent across labels, errors, empty states, and permissions.
- [ ] The logo appears only where it provides context.
- [ ] The launch screen is not used for branding.
- [ ] There is one signature moment, not a signature on every screen.
- [ ] The identity survives dark mode, increased contrast, and localization.
- [ ] Apple trademarks are not used in the app name or images.

## Sources

- [Apple HIG — Branding](https://developer.apple.com/design/human-interface-guidelines/branding)
- `https://developer.apple.com/design/human-interface-guidelines/branding` › Best practices
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)

## Related

- [Anti-generic](../craft/anti-generic.md)
- [App icons](app-icons.md)
- [Color](color.md)
- [Typography](typography.md)
- [006 Content over chrome](../decisions/006-content-over-chrome.md)
