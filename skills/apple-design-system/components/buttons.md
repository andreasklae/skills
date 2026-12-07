---
name: Buttons
type: component
source: https://developer.apple.com/design/human-interface-guidelines/buttons
updated: 2026-11-02
---

# Buttons

A button initiates an action. Its appearance should tell people how important the action is, what
it does, and whether it is available — before they tap it.

## The rule

**One prominent button per view, at most two.** A prominent style draws the eye to the most likely
action. If everything is prominent, nothing is. Use style, not size, to distinguish the preferred
choice among options; two buttons of different sizes look like a mistake.

**Every button needs a press state.** A custom button without one feels broken. System buttons
provide it; custom buttons must too.

**A button's hit region is at least 44×44 pt** on iOS and iPadOS (60×60 on visionOS), with enough
space around it to distinguish it from neighbors. The visible control can be smaller if the
tappable area is padded.

**Labels say what happens.** Start with a verb and name the result: "Save changes", "Add to Cart",
"Delete draft". Keep the action's name through the flow.

**Icons need labels or accessible names.** An icon-only button is fine when the symbol is
unambiguous, but it still needs an accessibility label and, on desktop, a tooltip.

## Styles and roles

| Style | Use | Notes |
| --- | --- | --- |
| Prominent / filled | The most likely action in a view | Accent background; one or two per screen |
| Tinted | A secondary action that still needs emphasis | Tint, not full fill |
| Gray / bordered | Neutral secondary actions | Common in toolbars and forms |
| Plain / borderless | Low-emphasis actions, links, inline controls | Must still have a hit region |
| Destructive | An action that deletes or destroys | Red; always paired with Cancel in a confirmation |
| Cancel | Dismissing without committing | Always titled "Cancel" |
| Help | Opening app-specific help | One per window; standard question-mark button |

On macOS, the standard is the push button. Use a flexible-height push button only for tall or
multi-line content. Add a trailing ellipsis when the button opens another window, view, or app.

## Content

- Prefer a short verb label. "Send" beats "Let's do it!".
- Use title-style capitalization for button labels, applied consistently.
- Use a symbol when the action is universally recognized (`square.and.arrow.up` for share), but
  keep the label when the symbol could be ambiguous.
- When a button contains both symbol and text, keep the symbol's weight matched to the text.
- Do not use the same label for different actions across the app.

## States

A button needs every state that applies:

| State | What changes |
| --- | --- |
| Default | Normal appearance |
| Pressed | Visible press feedback, immediate |
| Disabled | Visibly unavailable; explain why nearby if not obvious |
| Loading | Activity indicator, label change ("Checking out…"), action blocked |
| Selected | Persistent selected appearance for toggle-like buttons |
| Destructive | Destructive styling, confirmation if irreversible |
| Focused (desktop/iPad) | Visible focus ring for keyboard and pointer |

The loading state is not a spinner elsewhere on the screen. Put it in the button, keep the button's
width stable, and change the label to say what is happening.

## Anti-patterns

- Three prominent buttons in one view.
- A custom button with no pressed state.
- A 24×24 icon button with no padding and no label.
- "Submit" or "OK" on a consequential action.
- A destructive action styled like a normal button.
- A disabled button with no explanation.
- A loading spinner that replaces the whole screen instead of the button.
- A button that changes size when its label changes to a loading state.
- An icon-only button with no accessibility label.
- A button that looks like a link but behaves like a button (or vice versa).

## Checklist

- [ ] At most one or two prominent buttons per view.
- [ ] Style, not size, distinguishes the preferred action.
- [ ] Every button has a pressed state.
- [ ] Hit region is at least 44×44 pt (iOS/iPadOS) or the platform minimum.
- [ ] Label starts with a verb and names the result.
- [ ] The action keeps its name through the flow.
- [ ] Icon-only buttons have accessibility labels and, on desktop, tooltips.
- [ ] Disabled, loading, selected, destructive, and focused states are designed.
- [ ] Destructive actions are styled and confirmed when irreversible.
- [ ] Loading feedback appears in the button, with a stable size.
- [ ] Buttons and links are visually distinct.

## Sources

- [Apple HIG — Buttons](https://developer.apple.com/design/human-interface-guidelines/buttons)
- `https://developer.apple.com/design/human-interface-guidelines/buttons` › Best practices, Style, Content, Role, Platform considerations
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

## Related

- [Bars](bars.md)
- [Sheets and alerts](sheets-and-alerts.md)
- [Writing](../foundations/writing.md)
- [Accessibility](../foundations/accessibility.md)
