---
name: Motion
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/motion
updated: 2026-11-02
---

# Motion

Motion brings the interface to life, but it is not the interface. On Apple platforms the system
already supplies motion for standard components: tab transitions, sheet presentations, button
presses, navigation pushes, and Liquid Glass response. Custom motion earns its place only when it
carries meaning the static interface cannot.

## The rule

**Add motion purposefully.** It should support orientation, feedback, or hierarchy — not decorate.
Gratuitous animation distracts and can make people physically uncomfortable.

**Make motion optional.** Never use motion as the only way to communicate important information.
Pair it with text, color, shape, haptics, or audio. Respect Reduce Motion.

**Keep feedback motion realistic.** Motion should follow the gesture and the physical expectation.
If a view slides down from the top, do not dismiss it by sliding sideways. If something expands,
it should collapse the same way.

**Be brief and precise.** Feedback animation should feel lightweight and immediate. A short,
well-timed transition conveys more than a long, showy one.

**Avoid motion on frequent interactions.** The hundredth time someone taps a row, the animation is
friction. Reserve orchestrated motion for moments that are rare or meaningful.

**Let people cancel.** Do not make someone wait for an animation before they can act, especially an
animation they will see repeatedly.

## What motion can do

| Job | Motion | Notes |
| --- | --- | --- |
| Confirm a press | Small scale or opacity change, system button behavior | Use the system's own feedback first |
| Show a state change | Replace or morph between symbols; crossfade content | Make the relationship between states clear |
| Orient during navigation | Push, sheet, or zoom transition | Match the direction of the hierarchy |
| Show progress | Determinate bar or variable-color symbol | Keep it moving; do not fake progress |
| Draw attention | One brief emphasis on a changed element | Rare; never on every update |
| Express brand | One signature moment in a meaningful place | Optional; see [Delight](principles.md) |

## Reduce Motion

When Reduce Motion is on, reduce automatic and repetitive animations, including zooming, scaling,
and peripheral motion. Apple's specific guidance:

- Tighten animation springs to reduce bounce.
- Track animations directly with people's gestures.
- Avoid animating depth changes in z-axis layers.
- Replace transitions in x, y, and z with fades.
- Avoid animating into and out of blurs.

Test with Reduce Motion on. If the screen loses meaning, the motion was carrying too much.

## SF Symbols

SF Symbols can animate: appear, disappear, bounce, scale, pulse, variable color, replace, Magic
Replace, wiggle, breathe, rotate, and draw on/off. Use them for feedback and status, not for
constant decoration.

- Choose an animation whose movement matches the meaning: bounce for an action, pulse for ongoing
  activity, rotate for work in progress, variable color for level or progress.
- Apply animations judiciously; too many animated symbols overwhelm the interface.
- Consider the app's tone. A playful bounce in a banking app may be wrong.
- Respect Reduce Motion and provide a static equivalent.

## Games

- Maintain a smooth frame rate — typically 30 to 60 fps — by default on each platform.
- Let people customize visual quality and power modes for performance or battery life.
- Do not make the default experience require a settings change before it is enjoyable.

## Anti-patterns

- A fade-and-slide on every list row as it scrolls into view.
- A loading animation that loops forever with no progress or explanation.
- Motion that ignores Reduce Motion.
- An animation that blocks input until it finishes.
- A different transition for every screen, so navigation feels arbitrary.
- A symbol that bounces on every value change.
- Parallax or depth effects that make people dizzy.
- Animation used to hide a slow response instead of fixing the response.

## Checklist

- [ ] Every animation has a job: orientation, feedback, hierarchy, or a deliberate brand moment.
- [ ] Frequent interactions have little or no custom motion.
- [ ] Motion is brief, precise, and follows the gesture.
- [ ] People can act before an animation finishes.
- [ ] Reduce Motion is handled, with a meaningful static equivalent.
- [ ] No important information is carried by motion alone.
- [ ] SF Symbol animations are rare, purposeful, and tonally appropriate.
- [ ] Transitions match the direction and structure of the navigation.
- [ ] The app does not animate into or out of blurs when Reduce Motion is on.
- [ ] Games hit a smooth default frame rate and offer performance options.

## Sources

- [Apple HIG — Motion](https://developer.apple.com/design/human-interface-guidelines/motion)
- `https://developer.apple.com/design/human-interface-guidelines/motion` › Best practices, Providing feedback, Leveraging platform capabilities
- [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols) › Animations
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) › Cognitive

## Related

- [SF Symbols](sf-symbols.md)
- [Accessibility](accessibility.md)
- [Materials](materials.md)
- [Principles](principles.md) — Delight
