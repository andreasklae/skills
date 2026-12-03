---
name: Platform conformance
type: checklist
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
source_file: raw/apple-hig/designing-for-ios.md
updated: 2026-11-02
---

# Platform conformance

Use this when the question is "does this feel like it belongs on the platform?" It is narrower than
the full design review: it checks conventions, not craft or brand.

## iOS

- [ ] Tab bar for top-level navigation, visible, few tabs, labels, fill SF Symbols.
- [ ] Toolbar for actions on the current view, with defined overflow.
- [ ] Navigation bar for title and back; large title only where it helps.
- [ ] Sheets for focused tasks; one at a time; visible exit; swipe-to-dismiss.
- [ ] Search in a primary position if it matters.
- [ ] Safe areas respected: Dynamic Island, home indicator, status bar, tab bar.
- [ ] Important controls in the middle or bottom, within thumb reach.
- [ ] Dynamic Type works at the largest size.
- [ ] Dark Mode, Increase Contrast, Reduce Transparency tested.
- [ ] Swipe-back and swipe actions have visible alternatives.
- [ ] Permissions requested in context.
- [ ] Previous state restored on relaunch.
- [ ] iPhone Duo: size classes, both displays, fold, Split View.

## iPadOS

- [ ] Layout keys off size classes, not device or orientation.
- [ ] Full screen, Split View, Slide Over, Stage Manager tested.
- [ ] Content elevated; modality minimized.
- [ ] Sidebar or split view for complex structure; sidebar can be hidden.
- [ ] Touch, keyboard, trackpad, Pencil, voice supported where relevant.
- [ ] Pointer hover, focus, and keyboard shortcuts work.
- [ ] Drag-and-drop within and between apps where relevant.
- [ ] Dynamic Type, Dark Mode, Increase Contrast tested.
- [ ] App runs in a resized window without breaking.
- [ ] Pencil actions have a non-Pencil alternative.

## macOS

- [ ] Every command is in the menu bar, with its shortcut.
- [ ] Standard menus and shortcuts are respected.
- [ ] Toolbar items are shortcuts, not the only route.
- [ ] Windows resize, move, hide, and support full screen.
- [ ] Native window chrome and traffic lights are preserved.
- [ ] Sidebar can be hidden and resized.
- [ ] Settings use the Settings window and Command-Comma.
- [ ] Pointer hover, focus, context menus, and keyboard-only use work.
- [ ] Critical content is not in a bottom bar that a short window clips.
- [ ] Personalization is available where it helps.
- [ ] Touch-capable Macs get comfortable targets without losing desktop density.

## Cross-platform

- [ ] Each platform's navigation convention is followed, or the deviation is deliberate and stated.
- [ ] Safe areas and text scaling use platform APIs.
- [ ] Semantic color tokens replace hard-coded Apple colors.
- [ ] The icon set is consistent and weight-matched.
- [ ] Keyboard, focus, and screen-reader support work.
- [ ] `prefers-reduced-motion` and `prefers-color-scheme` respected on web.
- [ ] Native window chrome and menus used on desktop where possible.
- [ ] Materials are native or a deliberate solid fallback, not a fake blur.
- [ ] Touch targets meet 44×44 pt / 48 dp.
- [ ] Large text and narrow widths tested.

## Sources

- [Apple HIG — Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios)
- [Apple HIG — Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados)
- [Apple HIG — Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos)
- [Apple HIG — Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)

## Related

- [iOS](../platforms/ios.md)
- [iPadOS](../platforms/ipados.md)
- [macOS](../platforms/macos.md)
- [Cross-platform](../platforms/cross-platform.md)
- [Design review](design-review.md)
