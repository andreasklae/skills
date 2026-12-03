---
name: Data entry
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/entering-data
source_file: raw/apple-hig/entering-data.md
updated: 2026-11-02
---

# Data entry

Every field is a question. The best form asks fewer questions, fills in what it can, offers choices
instead of typing, and catches mistakes while the person can still fix them. Data entry is where
patience is thinnest and where good design is most visible.

## The rule

**Get information from the system whenever possible.** Ask for permission and use location,
contacts, calendar, or account details instead of making people type them. Detect a controller, a
locale, a time zone, an appearance.

**Be clear about what you need.** Label every field. Use hint text for format, not as the only
label. Prefill reasonable defaults to reduce decisions.

**Prefer choices over typing.** A picker, menu, segmented control, or toggle is easier than a text
field, even when a keyboard is available. Use a text field only when the value is genuinely open.

**Validate as people go.** Catch a malformed email when the field loses focus; catch a taken
username or weak password before people leave the field. Show the error next to the field and say
how to fix it.

**Never prepopulate a password field.** Use a secure field, biometrics, or the keychain.

**Match the keyboard to the content.** Email keyboard for email, number pad for numbers, URL
keyboard for URLs, a secure field for secrets.

**Support paste and drag-and-drop.** People should be able to bring data in from the rest of the
system.

## Choosing the control

| Input | Control | Notes |
| --- | --- | --- |
| Short free text | Text field | Label + hint; appropriate keyboard |
| Password or secret | Secure text field | Never prepopulate |
| A few mutually exclusive choices | Segmented control, picker, or menu | Pickers for medium/long lists; segmented for 2–7 |
| On/off | Toggle | Label the thing it controls |
| A range | Slider + text field/stepper | Show the exact value |
| A number with increments | Stepper or number field | Use a number formatter |
| A date or time | Date picker | Consider coarser minute intervals |
| A long list of options | List or table | Searchable, indexed |
| A large amount of text | Text view | Not a single-line field |

## Form layout

- Stack fields vertically. Use consistent widths for related fields.
- Keep labels close to their fields and errors closer.
- Make the tab order logical; the system usually handles it if the layout is in reading order.
- Keep the primary action visible and make it available only when required data is present.
- Break long forms into steps only when the steps have meaning; do not paginate a five-field form.
- Preserve input after a validation failure. Never make people re-enter the whole form.

## Validation

- Validate at the right moment: on blur for email, before leaving the field for username/password.
- Say what is wrong and how to fix it: "Choose a password with at least 8 characters", not
  "Invalid password".
- Do not validate on every keystroke in a way that scolds people while they are still typing.
- Use a number formatter for numeric input; respect locale formatting.
- If a field is optional, say so. If it is required, make that clear before the person submits.

## Secure entry

- Use a secure field for passwords, tokens, and personal identifiers.
- Do not show the password by default; offer a deliberate reveal if helpful.
- Support password managers and biometric authentication.
- Do not log or include secrets in error messages.

## Anti-patterns

- Asking for a name, email, and address the system could fill.
- A free-text field for a country, currency, or time zone.
- A password field prepopulated with a temporary password.
- Validation only after pressing Submit, with a general error at the top.
- An "Invalid input" message with no explanation.
- A form that clears after a failed submission.
- A numeric field with a full alphabetic keyboard.
- A required field with no indication until submission.
- A multi-step form that could be one screen.

## Checklist

- [ ] The form asks only for data it cannot get from the system.
- [ ] Every field has a visible label; hints describe format.
- [ ] Choices are offered instead of free text where possible.
- [ ] The keyboard type matches the content.
- [ ] Secure fields are used for secrets; passwords are never prepopulated.
- [ ] Validation happens at the right moment and explains the fix.
- [ ] Errors appear next to the field and preserve input.
- [ ] Required vs optional is clear before submission.
- [ ] Paste and drag-and-drop work.
- [ ] The primary action is visible and enabled only when appropriate.
- [ ] Long forms are broken into meaningful steps, not arbitrary pages.
- [ ] Locale-specific formatting is handled.

## Sources

- [Apple HIG — Entering data](https://developer.apple.com/design/human-interface-guidelines/entering-data)
- [Apple HIG — Text fields](https://developer.apple.com/design/human-interface-guidelines/text-fields)
- [Apple HIG — Virtual keyboards](https://developer.apple.com/design/human-interface-guidelines/virtual-keyboards)
- [Apple HIG — Pickers](https://developer.apple.com/design/human-interface-guidelines/pickers)

## Related

- [Text fields](../components/text-fields.md)
- [Controls](../components/controls.md)
- [Writing](../foundations/writing.md)
- [Accessibility](../foundations/accessibility.md)
