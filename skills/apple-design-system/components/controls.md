---
name: Controls
type: component
source: https://developer.apple.com/design/human-interface-guidelines/toggles
source_file: raw/apple-hig/toggles.md
updated: 2026-11-02
---

# Controls

Controls let people choose, adjust, and toggle. The hard part is not drawing them; it is choosing
the one that matches the shape of the decision. A toggle is not a checkbox, a picker is not a menu,
and a segmented control is not a tab bar.

## Choosing the control

| Decision | Control | Notes |
| --- | --- | --- |
| On / off for one thing | Toggle | Label the thing it controls |
| One choice from 2–7 visible options | Segmented control | Keeps options visible; good for view modes |
| One choice from a medium/long list | Picker or menu | Picker for scanning; menu for compactness |
| One choice from a very long list | List or table with search | Faster to target |
| A value in a range | Slider (+ text field/stepper) | Show the exact value |
| A number in increments | Stepper | Pair with a text field for direct entry |
| Multiple independent choices | Checkboxes (macOS) or toggles | Do not use a segmented control for multi-select |
| A destructive or secondary action set | Menu or action sheet | Not a picker |

## Toggles

- Use a toggle for two opposing values that affect the state of content or a view.
- Clearly identify what the toggle affects. In settings, a label is usually enough; in a dense
  view, add context.
- Make the on/off difference obvious by more than color: fill, shape, checkmark, or position.
- Do not use a toggle for an action that happens once ("Submit", "Delete"). That is a button.
- Do not use a toggle when the choice is really a multi-option setting.

## Sliders

- Minimum on the leading side, maximum on the trailing side for horizontal sliders; minimum at the
  bottom for vertical sliders.
- Show the current value when precision matters, and pair the slider with a text field or stepper
  for exact entry.
- Use icons at the ends when the range is abstract (small image / large image).
- Avoid sliders for values that need exact input; use a stepper or field.
- Provide haptic or visual feedback at detents if the slider snaps.

## Steppers

- Use a stepper for small incremental adjustments.
- Pair with a text field when people may want to type an exact value.
- Disable the stepper at the minimum or maximum rather than letting it wrap.
- Label the value, not just the plus and minus.

## Pickers

- Use a picker for a medium-to-long list of items.
- Order values predictably (alphabetical, chronological, logical).
- Keep the picker in context, near the field it edits; do not switch to a separate screen.
- For dates and times, consider coarser minute intervals (5, 15, 30) when exact minutes are not
  needed.
- For a very large set, use a searchable list or table instead.

## Segmented controls

- Use for closely related choices that affect an object, state, or view.
- Keep the control type consistent: all segments select, or all segments act — not a mix.
- Limit segments: about five to seven in a wide interface, about five on iPhone.
- Keep segment widths consistent; icon and title widths should be balanced.
- Do not use a segmented control as a tab bar. It changes a view's mode, not the app's section.

## Checkboxes and radio buttons (macOS)

- Checkboxes for independent options; radio buttons for mutually exclusive options.
- Group and label them clearly; the label is the click target.
- Do not use a checkbox for an immediate action; use a button.
- Respect the system's control sizes and spacing.

## States

Every control needs default, hover (pointer platforms), pressed, focused, disabled, selected/on, and
where relevant, mixed or indeterminate. State must not be conveyed by color alone.

## Anti-patterns

- A toggle that triggers an immediate destructive action.
- A segmented control with eight segments on iPhone.
- A slider as the only way to enter an exact number.
- A picker that opens a separate screen for four options.
- A checkbox used as a button.
- A radio group with no default selection when one is required.
- A stepper that wraps from maximum to minimum.
- A control with no disabled state, so it looks available when it is not.
- A custom control with no focus state on iPadOS or macOS.

## Checklist

- [ ] The control matches the shape of the decision.
- [ ] Toggles are used for state, not actions.
- [ ] Sliders show the value and offer exact entry when precision matters.
- [ ] Steppers have clear limits and a labeled value.
- [ ] Pickers are ordered predictably and stay in context.
- [ ] Segmented controls have 5–7 segments at most and a consistent type.
- [ ] Checkboxes and radio buttons follow platform conventions.
- [ ] Every control has default, pressed, focused, disabled, and selected states.
- [ ] State is not conveyed by color alone.
- [ ] Controls meet the minimum hit size and spacing.
- [ ] Labels describe the thing controlled, not the control itself.

## Sources

- [Apple HIG — Toggles](https://developer.apple.com/design/human-interface-guidelines/toggles)
- [Apple HIG — Sliders](https://developer.apple.com/design/human-interface-guidelines/sliders)
- [Apple HIG — Steppers](https://developer.apple.com/design/human-interface-guidelines/steppers)
- [Apple HIG — Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)
- [Apple HIG — Segmented controls](https://developer.apple.com/design/human-interface-guidelines/segmented-controls)

## Related

- [Text fields](text-fields.md)
- [Data entry](../patterns/data-entry.md)
- [Settings](../patterns/settings.md)
- [Accessibility](../foundations/accessibility.md)
