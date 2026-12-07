---
name: Accessibility audit
type: checklist
source: https://developer.apple.com/design/human-interface-guidelines/accessibility
updated: 2026-11-02
---

# Accessibility audit

A complete pass. Every unchecked item is a finding; accessibility failures are Critical.

## Numbers

- [ ] Text sizes: iOS/iPadOS 17 pt default, 11 pt minimum; macOS 13 pt default, 10 pt minimum.
- [ ] Contrast: 4.5:1 up to 17 pt; 3:1 at 18 pt or bold; 7:1 target for small custom text.
- [ ] Hit targets: iOS/iPadOS 44×44 default, 28×28 minimum; macOS 28×28 / 20×20.
- [ ] Spacing: ~12 pt around bezeled controls; ~24 pt around bezel-less visible edges.

## Vision

- [ ] Dynamic Type works at the largest accessibility size on every screen.
- [ ] Layout reflows; rows grow; columns reduce; nothing clips or overlaps.
- [ ] Hierarchy survives the largest size; primary content stays first.
- [ ] Contrast passes in light, dark, and Increase Contrast.
- [ ] System colors are used; custom colors have all variants.
- [ ] No information is conveyed by color alone.
- [ ] VoiceOver labels, values, traits, and order are correct.
- [ ] Decorative images are hidden; meaningful images are described.
- [ ] Charts and data visualizations have accessible summaries.
- [ ] Reduce Transparency and Increase Contrast are handled.

## Hearing

- [ ] Video has captions or subtitles.
- [ ] Audio-only content has a transcript.
- [ ] Visual information has audio descriptions where needed.
- [ ] Audio cues have haptic or visual equivalents.
- [ ] No information is carried by sound alone.
- [ ] Media does not autoplay without controls.

## Mobility

- [ ] Controls meet the minimum size and have spacing.
- [ ] Common interactions use simple gestures.
- [ ] Every gesture has a non-gesture alternative.
- [ ] Full Keyboard Access works: focus visible, order logical, no traps.
- [ ] Switch Control can reach and activate every control.
- [ ] Voice Control can identify every control by its label.
- [ ] AssistiveTouch and Pointer Control work.
- [ ] Siri and Shortcuts expose important tasks where relevant.

## Speech

- [ ] The keyboard alone can operate the app.
- [ ] System keyboard shortcuts are not overridden.
- [ ] Text-based alternatives exist where voice is the default.
- [ ] Navigation order is logical for Switch Control.

## Cognitive

- [ ] Actions are simple, consistent, and easy to remember.
- [ ] Time-boxed elements are minimized or avoidable.
- [ ] Media does not autoplay; Dim Flashing Lights is respected.
- [ ] Fast, blinking, and peripheral animation is limited.
- [ ] Reduce Motion is handled: springs tightened, gestures tracked, depth changes avoided,
      movement replaced with fades, blur transitions avoided.
- [ ] Assistive Access works on iOS/iPadOS: core functionality, one interaction per screen,
      double confirmation for hard-to-recover actions.

## Test matrix

- [ ] Largest text size
- [ ] Smallest window / Split View
- [ ] Light mode
- [ ] Dark mode
- [ ] Increase Contrast
- [ ] Reduce Transparency
- [ ] Reduce Motion
- [ ] Grayscale / color-blindness filter
- [ ] VoiceOver
- [ ] Keyboard only
- [ ] Switch Control
- [ ] Voice Control
- [ ] Assistive Access
- [ ] Muted audio
- [ ] RTL localization

## Sources

- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- `https://developer.apple.com/design/human-interface-guidelines/accessibility` › Vision, Hearing, Mobility, Speech, Cognitive
- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)

## Related

- [Accessibility](../foundations/accessibility.md)
- [Design review](design-review.md)
- [Platform conformance](platform-conformance.md)
