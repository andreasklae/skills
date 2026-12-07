---
name: Accessibility
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/accessibility
updated: 2026-11-02
---

# Accessibility

Accessibility is not a mode you add at the end. It is the set of decisions that determine whether
people can read, hear, reach, understand, and control the interface at all. On Apple platforms
most of it arrives with system components, Dynamic Type, semantic colors, and SF Symbols — if you
do not fight them.

Treat accessibility failures as **Critical** in any review. A beautiful screen that cannot be read
at the largest text size is not a finished screen.

## The numbers

| Requirement | iOS / iPadOS | macOS | tvOS | visionOS | watchOS |
| --- | --- | --- | --- | --- | --- |
| Default text size | 17 pt | 13 pt | 29 pt | 17 pt | 16 pt |
| Minimum text size | 11 pt | 10 pt | 23 pt | 12 pt | 12 pt |
| Default control size | 44×44 pt | 28×28 pt | 66×66 pt | 60×60 pt | 44×44 pt |
| Minimum control size | 28×28 pt | 20×20 pt | 56×56 pt | 28×28 pt | 28×28 pt |

Contrast, from WCAG AA as Apple uses it in Accessibility Inspector:

| Text | Minimum contrast |
| --- | --- |
| Up to 17 pt | 4.5:1 |
| 18 pt or larger | 3:1 |
| Bold, any size | 3:1 |

For custom small text, aim for 7:1. Check both light and dark appearances, and check again with
Increase Contrast on. Use `scripts/contrast.py` to compute a ratio from two hex values.

Spacing between controls matters as much as control size. Apple suggests about 12 pt of padding
around elements with a bezel and about 24 pt around the visible edges of bezel-less elements.

## Vision

- **Support larger text.** Adopt Dynamic Type; do not use fixed font sizes for body text. People
  should be able to enlarge text by at least 200 percent (140 percent on watchOS).
- **Use the recommended defaults for custom type.** If you use a custom font, follow the default
  and minimum sizes above, and support Dynamic Type and Bold Text yourself.
- **Meet contrast minimums.** Prefer system colors, which carry accessible variants. If you define
  custom colors, supply light, dark, and increased-contrast variants.
- **Never use color alone** to convey state, selection, error, or category. Add a shape, an icon,
  a label, or a pattern. Red-green and blue-orange pairings are common failure cases.
- **Describe the interface for VoiceOver.** Every meaningful image, icon-only button, chart, and
  custom control needs a label, a value, and a trait. Decorative images are hidden.
- **Respect Reduce Transparency and Increase Contrast.** Materials and custom colors should have
  an answer for both.

## Hearing

- Provide **captions** for synchronized dialogue, **subtitles** for translated dialogue,
  **audio descriptions** for visual information, and **transcripts** for long-form media.
- Pair audio cues with haptics and visual cues. Never make sound the only carrier of meaning.
- Let people control audio and video playback; do not autoplay without controls.

## Mobility

- Meet the control sizes above and leave padding between targets.
- Support simple gestures for frequent actions. Avoid custom multi-finger or multi-hand gestures.
- Offer a non-gesture alternative for every gesture that performs a core action. If swipe-to-delete
  exists, a Delete button must exist too.
- Support Full Keyboard Access, Switch Control, Voice Control, AssistiveTouch, and Pointer Control.
  Label elements so these technologies can find them.
- Support Siri and Shortcuts for important repetitive tasks where it makes sense.

## Speech

- Let people use the keyboard alone to navigate and operate the app. Do not override system
  keyboard shortcuts.
- Support Switch Control and Voice Control by labeling controls and keeping navigation order
  logical.
- Provide text-based ways to communicate and enter information where voice is the default.

## Cognitive

- Keep actions simple, consistent, and easy to remember. Prefer system gestures over invented ones.
- Minimize time-boxed elements that auto-dismiss. People process information at different speeds;
  prefer explicit dismissal.
- Do not autoplay media. Respect Dim Flashing Lights.
- Be cautious with fast-moving, blinking, and peripheral animation. Respect Reduce Motion:
  tighten springs, track gestures, avoid z-axis depth changes, replace movement with fades, and
  avoid animating into and out of blurs.
- Optimize for Assistive Access on iOS and iPadOS: identify core functionality, remove noncritical
  workflows, break multistep flows into one interaction per screen, and confirm twice before
  difficult-to-recover actions.

## Test matrix

| Test | What to do | What passes |
| --- | --- | --- |
| Largest text | Set the largest Accessibility text size; walk every screen | No clipped text, no overlapping controls, hierarchy intact, primary content still first |
| Smallest window | Resize to the narrowest supported width; use iPad multitasking | Content reflows, nothing hidden behind chrome, controls remain reachable |
| Contrast | Measure every text/background pair in light and dark; repeat with Increase Contrast | 4.5:1 / 3:1 minimum; 7:1 for small custom text |
| Color alone | Turn on a color-blindness filter or grayscale | Every state still readable: error, success, selection, chart series |
| VoiceOver | Navigate the whole flow with the screen reader | Logical order, useful labels, values and traits, no unlabeled buttons |
| Keyboard | Use Full Keyboard Access; tab through every control | Visible focus, logical order, no keyboard trap, standard shortcuts work |
| Gestures | Perform each gesture; then look for an equivalent control | Every core action has a non-gesture path |
| Reduce Motion | Turn it on; trigger transitions and animations | No essential meaning lost; motion reduced or replaced with fades |
| Reduce Transparency | Turn it on; inspect bars, sheets, and materials | Text remains legible; materials become more opaque or solid |
| Audio | Mute the device; use the app | No information is carried by sound alone; captions and haptics exist |

## Anti-patterns

- Fixed font sizes and fixed-height rows that clip at large text.
- Gray-on-gray secondary text below 4.5:1.
- Icon-only buttons with no accessibility label.
- A custom gesture as the only way to go back, delete, or dismiss.
- Placeholder text used as the only label; it disappears when typing starts.
- Error conveyed only by a red border.
- Animations that ignore Reduce Motion.
- A permission prompt on launch with no context.
- A modal with no visible way out.

## Checklist

- [ ] Dynamic Type works at the largest accessibility size.
- [ ] Every text/background pair meets 4.5:1 or 3:1, in light, dark, and Increase Contrast.
- [ ] Every control meets the minimum size and has spacing around it.
- [ ] No information is conveyed by color alone.
- [ ] Every meaningful image and icon has an accessibility label; decorative ones are hidden.
- [ ] Keyboard-only use works, with visible focus and logical order.
- [ ] Every gesture has a non-gesture alternative.
- [ ] Reduce Motion, Reduce Transparency, and Increase Contrast are handled.
- [ ] Audio and video have captions or transcripts; audio cues have visual or haptic doubles.
- [ ] The app works with VoiceOver, Voice Control, Switch Control, and Assistive Access.

## Sources

- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- `https://developer.apple.com/design/human-interface-guidelines/accessibility` › Vision, Hearing, Mobility, Speech, Cognitive
- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography) for Dynamic Type
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color) for system colors

## Related

- [Color](color.md)
- [Typography](typography.md)
- [Motion](motion.md)
- [Writing](writing.md)
- [Accessibility audit](../checklists/accessibility-audit.md)
- [Principles](principles.md) — Flexibility and Responsibility
