---
name: Liquid Glass is functional
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/materials
source_file: raw/apple-hig/materials.md
---

# 004 — Liquid Glass is functional

## Context

Liquid Glass is a dynamic material that floats above content and carries controls, navigation, and
bars. It blurs and adapts to what is behind it, which is what lets content scroll beneath a toolbar
without losing legibility.

Used as a decorative surface in the content layer, it does the opposite: it collapses the
foreground/background hierarchy, makes text compete with what is behind it, and turns every card
into a translucent puzzle.

## Decision

Liquid Glass belongs to the functional layer only: tab bars, toolbars, sidebars, floating controls,
and other navigation or action surfaces. The content layer uses standard materials or solid
surfaces. The one exception is a transient interactive control in content, such as a slider thumb
or toggle, which may take on a glass appearance while active.

Use the regular variant for text-heavy surfaces; use clear only over rich media, with a dimming
layer when the content is bright.

## Consequences

- Content remains the star; controls remain legible.
- The app picks up appearance and accessibility behavior from the system.
- Glass cannot be used as a decorative effect; visual interest must come from content, type, color,
  or a single signature moment.
- Custom glass controls require explicit handling of Reduce Transparency and Increase Contrast.
- On non-Apple platforms, a CSS blur is not Liquid Glass; a solid surface with clear hierarchy is
  usually the better translation.

## Application

- Tab bar, toolbar, sidebar, floating action: system material.
- Cards, panels, content backgrounds: standard material or solid.
- Clear glass over a bright photo: add a dark dimming layer at about 35% opacity.
- Tint one primary control, on the background, not every control in the bar.
- Do not stack glass on glass.

## Related

- [Materials](../foundations/materials.md)
- [Color](../foundations/color.md) › Liquid Glass color
- [Bars](../components/bars.md)
- [Cross-platform](../platforms/cross-platform.md)
