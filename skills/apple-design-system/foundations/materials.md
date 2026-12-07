---
name: Materials
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/materials
updated: 2026-11-02
---

# Materials

A material is a visual effect that creates depth, layering, and hierarchy between foreground and
background. Apple platforms have two kinds, and they do different jobs:

- **Liquid Glass** is the functional layer. It floats above content and carries controls,
  navigation, and bars. It blurs and adapts to what is behind it so content can pass underneath
  without losing legibility.
- **Standard materials** (blur, vibrancy, blending modes) create separation *within* the content
  layer — app backgrounds, panels, and grouped surfaces.

The most common mistake is using Liquid Glass as decoration in the content layer. That collapses
the hierarchy the material exists to create.

## The rule

**Do not use Liquid Glass in the content layer.** Use it for controls and navigation: tab bars,
toolbars, sidebars, floating buttons. Content-layer surfaces use standard materials or solid
colors. The exception is a transient interactive control in content, such as a slider thumb or a
toggle, which may take on a glass appearance while active.

**Use glass sparingly.** System components already adopt it automatically. If you apply it to a
custom control, limit it to the most important functional elements. Glass over everything is noise.

**Choose the variant by the background:**

| Variant | Use | Behavior |
| --- | --- | --- |
| Regular | Most system components; text-heavy surfaces like alerts, sidebars, popovers | Blurs and adjusts luminosity to keep text legible |
| Clear | Components floating over rich media — photos, video | Highly translucent; prioritizes the content behind it |

**Clear glass needs a legibility plan.** If the underlying content is bright, add a dark dimming
layer at about 35% opacity. If the content is sufficiently dark, or you use AVKit's media controls
which dim themselves, you may not need one. Never put dark text on clear glass over a bright photo
and hope.

**Let standard materials carry meaning.** Choose blur and vibrancy by semantic purpose, not by the
color they happen to produce. System settings can change their appearance. Use vibrant colors on
top of materials so text stays legible across contexts.

**Thickness is a contrast decision.** Thicker, more opaque materials give fine text better
contrast. Thinner, more translucent materials preserve more of the background context. Choose
based on what the surface must do, not on which looks lighter.

## Applying Liquid Glass

- Let system components do it. A standard tab bar, toolbar, sidebar, sheet, or button already has
  the right material, behavior, and accessibility response.
- If you build a custom glass control, keep it to one or two per screen and give it a clear
  functional job.
- Put color on the glass only for emphasis. For a primary action, tint the background, not the
  symbol or label. Do not tint every control in a bar.
- Over colorful content, prefer monochrome bars and controls, or an accent with enough separation.
- Make sure the resting state of content behind a bar is legible. Scrolling content may pass under
  controls; the default position must still read.
- Respect Reduce Transparency and Increase Contrast. Glass should become more opaque or solid
  rather than unreadable.

## Standard materials

- Use them to separate content groups: a panel, a popover body, a floating inspector, a sheet
  background.
- Pair them with vibrant label colors, not fixed grays. Vibrancy is designed to survive the
  material's changing background.
- Avoid stacking materials on materials. Two translucent layers produce muddy color and uncertain
  hierarchy.
- Do not use a material to hide a layout problem. If content needs separation, try space,
  alignment, or a divider first.

## Anti-patterns

- Glass cards in a scrolling feed.
- A translucent sidebar with a translucent panel inside it.
- Clear glass over a bright image with dark text and no dimming layer.
- A toolbar where every button has a tinted glass background.
- Blur applied to a background just because it looks "Apple-like".
- A custom material that ignores Reduce Transparency and becomes unreadable.
- Using vibrancy colors on a solid background, where they lose their contrast calibration.
- Stacking a sheet on a popover on a glass bar.

## Checklist

- [ ] Liquid Glass appears only in the functional layer, not in content.
- [ ] System components carry the material by default; custom glass is rare and purposeful.
- [ ] The regular variant is used for text-heavy surfaces; clear is used only over rich media.
- [ ] Clear glass has a dimming layer or sufficiently dark background.
- [ ] Color on glass is reserved for one primary control, on the background.
- [ ] Content behind bars is legible in its resting state.
- [ ] Standard materials are chosen by semantic role, not by color.
- [ ] Vibrancy colors are used on top of materials.
- [ ] Reduce Transparency and Increase Contrast are handled.
- [ ] Materials are not stacked or used to mask a layout problem.

## Sources

- [Apple HIG — Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
- `https://developer.apple.com/design/human-interface-guidelines/materials` › Liquid Glass, Standard materials
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color) › Liquid Glass color

## Related

- [Color](color.md)
- [Layout](layout.md)
- [Dark Mode](dark-mode.md)
- [004 Liquid Glass is functional](../decisions/004-liquid-glass-is-functional.md)
