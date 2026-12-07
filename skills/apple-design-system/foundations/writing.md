---
name: Writing
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/writing
updated: 2026-11-02
---

# Writing

The words are part of the interface. A clear label is a control; a vague one is a puzzle. Apple's
guidance is less about style than about respect: say what happens, say it once, and help people
recover when something goes wrong.

## Voice and tone

- **Voice** is who the product is: a bank sounds trustworthy and steady; a game sounds energetic.
  Write down the common terms and keep them consistent.
- **Tone** changes with the situation. A fall-detection message is direct; a personal record is
  celebratory. Match the emotional stakes of the moment.
- Write for everyone: plain language, no jargon, no gendered defaults, localization in mind.

## Labels

- **Start with a verb** for buttons and links: "Save changes", "Add to Cart", "Delete draft".
- **Say what happens**, not what the system does: "Publish" produces "Published"; "Submit" could
  mean anything.
- **Keep the name through the flow.** The action that starts a flow and the confirmation that ends
  it should use the same term.
- **Avoid cuteness** where clarity matters. "Send" beats "Let's do it!".
- **Use title-style capitalization** for buttons, menu items, and titles, applied consistently.
  Sentence case is fine for body text and some content styles; pick one per element type.
- **Use possessives sparingly.** "Favorites" is clearer than "Your Favorites". Avoid "we" in error
  messages; it is unclear who "we" is.
- **Write for the device.** "Tap" on touch, "click" with a pointer, "select" where either works.
  Small screens need brevity; TVs need larger, shorter text; shared screens need discretion.

## Errors

An error should say three things: what went wrong, why, and what to do next. Put it close to the
problem. Do not blame the person.

| Bad | Better |
| --- | --- |
| "Invalid name." | "Use only letters for your name." |
| "That password is too short." | "Choose a password with at least 8 characters." |
| "Oops! Something went wrong." | "Unable to load content. Check your connection and try again." |
| "We're having trouble loading this content." | "Unable to load content." |

- Avoid interjections like "Oops!" and "Uh-oh"; they can sound insincere.
- Do not use an alert for an error people can fix inline.
- If the same error affects many people, fix the interaction instead of writing a better message.

## Empty states

- Explain why the space is empty and offer the next action.
- Give a button or link to the action when possible.
- Remember the empty state is temporary; do not put crucial information there.
- Use the product's voice, but keep it useful.

## Settings

- Label settings by what they do, not by their internal name.
- Describe the on state; people can infer the off state.
- If you need to send someone to a setting, link to it rather than describing its location.
- Keep the number of settings small and the defaults good.

## Text fields

- Label every field clearly; use hint text for format, not as the only label.
- Show errors next to the field and say how to fix them.
- Validate when it helps: on blur for email addresses, before leaving the field for a username or
  password.
- Never prepopulate a password field.
- Match the keyboard to the content type.

## Delivery method

Choose the least interruptive channel that fits the urgency:

| Need | Channel |
| --- | --- |
| Something changed in the current view | Inline status, updated content |
| A background task finished | Subtle indicator, badge, or notification |
| A destructive action is about to happen | Alert or action sheet |
| Something needs attention now | Alert, then notification if the app is backgrounded |
| Routine information | In-app message, banner, or empty state |

Alerts interrupt. Use them for important, ideally actionable information. Notifications are for
timely updates outside the app; do not send one to tell someone to open the app.

## Anti-patterns

- "Submit", "OK", "Continue" as the only label on a consequential button.
- "Are you sure?" without saying what will happen.
- An error that says "Try again later" and gives no way to try again.
- A permission prompt on launch with no context.
- Different words for the same action on adjacent screens ("Delete", "Remove", "Clear").
- All-caps body text and exclamation marks in serious flows.
- Placeholder text used as the only field label.
- Marketese in system settings.

## Checklist

- [ ] Every button and link starts with a verb and says what happens.
- [ ] The same action keeps the same name through the flow.
- [ ] Capitalization is consistent per element type.
- [ ] Errors say what went wrong and how to fix it, next to the problem.
- [ ] Empty states explain why and offer a next step.
- [ ] Settings labels describe the on state; defaults are good.
- [ ] Text fields have labels and format hints; secure fields are used for secrets.
- [ ] Alerts are reserved for important, actionable information.
- [ ] The copy is plain, localized, and free of jargon and gendered defaults.
- [ ] Device-specific verbs are correct (tap, click, select).

## Sources

- [Apple HIG — Writing](https://developer.apple.com/design/human-interface-guidelines/writing)
- `https://developer.apple.com/design/human-interface-guidelines/writing` › Getting started, Best practices
- [Apple HIG — Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
- [Apple HIG — Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)

## Related

- [Data entry](../patterns/data-entry.md)
- [Feedback](../patterns/feedback.md)
- [Settings](../patterns/settings.md)
- [Principles](principles.md) — Simplicity, Responsibility
