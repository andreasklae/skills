---
name: Text fields
type: component
source: https://developer.apple.com/design/human-interface-guidelines/text-fields
updated: 2026-11-02
---

# Text fields

A text field asks for a small amount of information: a name, an email address, a search query, a
password. It is the most common data-entry control, and the one most often made harder than it
needs to be.

## The rule

**Use a text field for a small amount of text.** For longer content, use a text view. For a choice,
use a picker, menu, or segmented control. For a number, use a number field or formatter.

**Label every field.** A placeholder is a hint, not a label; it disappears when typing starts. Keep
a visible label or a section header so people remember what the field is for.

**Show a hint when the format matters.** "name@example.com" or "Your name" tells people what to
enter. Use the placeholder for format examples, and the label for the purpose.

**Match the field to the expected input.** A field for a four-digit code should be short; a field
for an address should be wide. Size is a signal about how much to type.

**Use a secure field for secrets.** Passwords, tokens, and personal identifiers are obscured. Never
prepopulate a password field.

**Validate at the right moment.** Validate an email when the field loses focus; validate a username
or password before the person leaves the field. Show the error next to the field and say how to fix
it.

## Anatomy and states

| Part | What to do |
| --- | --- |
| Label | Visible, concise, describes the purpose |
| Field | Sized to the expected input |
| Hint / placeholder | Format example or short instruction; not the only label |
| Leading/trailing accessory | Clear button, reveal-password button, unit, icon |
| Error | Next to the field, specific, with a fix |
| Helper text | Format rules or context, persistent (unlike placeholder) |

States: default, focused, filled, disabled, read-only, error, success (if useful), secure.

## Layout

- Stack fields vertically. Use consistent widths for related fields.
- Leave enough space between fields that labels and errors are clearly attached.
- Keep the primary action visible; enable it when required data is present.
- Make the tab order follow reading order. The system usually handles it if the layout does.
- On iPadOS and macOS, support keyboard focus and the standard shortcuts.

## Keyboard types

| Content | Keyboard |
| --- | --- |
| Email | Email address |
| URL | URL |
| Phone | Phone pad |
| Number | Number pad or decimal pad |
| Search | Search |
| Password | Secure text entry |
| Name, address | Default |

Use a number formatter for numeric values; respect locale-specific decimal and grouping separators.

## Line breaks and overflow

- By default, a text field clips text beyond its bounds.
- You can wrap at a character or word boundary, or truncate at the beginning, middle, or end.
- Middle truncation preserves both ends of a long identifier; use it when the end matters.
- For clipped or truncated text, consider an expansion tooltip on hover (macOS/visionOS) or a detail
  view on touch platforms.

## Anti-patterns

- Placeholder-only labels.
- A full-width field for a four-digit code.
- A password field prepopulated with a temporary password.
- A generic keyboard for a numeric field.
- Validation only on submit, with a generic message at the top.
- An error that clears or replaces the person's input.
- Fields crammed together with no spacing, so labels attach to the wrong field.
- A secure field with no reveal option when people need to check what they typed.
- A text field used for a choice with five known options.

## Checklist

- [ ] The control matches the input: field, text view, picker, or number field.
- [ ] Every field has a visible label; hints describe format.
- [ ] Field size signals the expected amount of input.
- [ ] Secure fields are used for secrets; passwords are never prepopulated.
- [ ] The keyboard type matches the content.
- [ ] Validation happens at the right moment and explains the fix.
- [ ] Errors appear next to the field and preserve input.
- [ ] Spacing clearly associates labels, fields, and errors.
- [ ] Tab order is logical; keyboard focus is visible on iPadOS/macOS.
- [ ] Long text has a wrap, truncation, or detail strategy.
- [ ] Fields remain usable at the largest Dynamic Type size.

## Sources

- [Apple HIG — Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields)
- `https://developer.apple.com/design/human-interface-guidelines/text-fields` › Best practices, Platform considerations
- [Apple HIG — Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data)
- [Apple HIG — Virtual keyboards](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards)

## Related

- [Data entry](../patterns/data-entry.md)
- [Controls](controls.md)
- [Writing](../foundations/writing.md)
- [Accessibility](../foundations/accessibility.md)
