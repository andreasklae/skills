---
name: SF Symbols audit
type: checklist
source: https://developer.apple.com/design/human-interface-guidelines/sf-symbols
updated: 2026-11-02
---

# SF Symbols audit

Use this when reviewing an icon set, a toolbar, a tab bar, or a symbol-heavy screen. Verify names
against the local library; do not trust memory.

## Names and availability

- [ ] Every symbol name is verified with `scripts/sfsymbols.py`.
- [ ] The introduction year is compatible with the deployment target.
- [ ] A fallback exists for symbols unavailable on older OS versions.
- [ ] No retired or renamed symbol names; aliases are not used in new code.
- [ ] The symbol is not restricted (Apple product/feature symbols cannot be customized).

## Variant and component fit

- [ ] Tab bars use the fill variant.
- [ ] Toolbars and lists use the outline variant.
- [ ] Enclosed variants are used where small sizes need legibility.
- [ ] Slash variants are used for unavailable or muted states, not as generic "no".
- [ ] The view is not forced into a variant that fights the component.
- [ ] Selected states use fill or a background, not color alone.

## Weight, scale, and rendering

- [ ] Symbol weight matches adjacent text.
- [ ] Scale (small/medium/large) is used for emphasis, not weight.
- [ ] The rendering mode is deliberate: monochrome, hierarchical, palette, or multicolor.
- [ ] The symbol is legible at its actual size and contrast.
- [ ] Multicolor is used only where the intrinsic colors carry meaning.
- [ ] Gradients (if used) are appropriate for the size.
- [ ] Variable color is used for change, not depth.

## Animation

- [ ] Animations are rare and purposeful.
- [ ] The animation matches the meaning: bounce for action, pulse for ongoing activity, rotate for
      progress, variable color for level.
- [ ] Animations do not run constantly or on every value change.
- [ ] Reduce Motion is handled; a static equivalent exists.
- [ ] Custom symbols are tested with every animation preset.

## Custom symbols

- [ ] The library has no adequate equivalent.
- [ ] Detail, optical weight, alignment, position, and perspective match system symbols.
- [ ] Layers are annotated for rendering modes.
- [ ] Negative side margins are used if a badge or appendix makes the symbol off-center.
- [ ] Common variants use the component library, not hand-drawn enclosures/badges.
- [ ] The symbol is not a replica of Apple hardware or a restricted symbol.

## Accessibility

- [ ] Every meaningful symbol has an accessibility label.
- [ ] Decorative symbols are hidden from assistive technology.
- [ ] Icon-only buttons use the symbol's action as the label, not the symbol name.
- [ ] The symbol's meaning is not conveyed by shape or color alone where it matters.

## Legal

- [ ] No SF Symbols in app icons, logos, or trademarked uses.
- [ ] No confusingly similar images in those contexts.
- [ ] No customization of restricted Apple product/feature symbols.
- [ ] No Apple hardware replicas.

## Sources

- [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
- [Apple HIG — Icons](https://developer.apple.com/design/human-interface-guidelines/icons)
- `https://developer.apple.com/design/human-interface-guidelines/sf-symbols` › Rendering modes, Weights and scales, Design variants, Animations, Custom symbols
- Local metadata: `/Applications/SF Symbols.app/Contents/Resources/Metadata/`

## Related

- [SF Symbols](../foundations/sf-symbols.md)
- [Icons](../foundations/icons.md)
- [Accessibility audit](accessibility-audit.md)
