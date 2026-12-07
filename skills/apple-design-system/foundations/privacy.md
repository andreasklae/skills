---
name: Privacy
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/privacy
updated: 2026-11-02
---

# Privacy

Privacy is a product behavior, not a policy page. It is the difference between asking for what a
feature needs, at the moment it needs it, with a reason people can understand — and asking for
everything at launch because it might be useful later.

Apple's system permission alerts, privacy indicators, and data protections do much of the work.
The design job is to ask well, collect little, and protect what you keep.

## The rule

**Request access only to data you actually need.** Ask for the minimum, and ask for it in the
context of the feature that uses it. A permission request before the person has shown interest is
a reason not to trust the app.

**Be transparent.** Say what you collect and why, in plain language, in the purpose string and
anywhere else the choice appears. Respect system features like Hide My Email and Mail Privacy
Protection.

**Process on device where possible.** Use the Neural Engine, CreateML, or on-device APIs instead
of sending personal data to a server when the task allows.

**Use system protections.** Keychain for secrets, passkeys and Sign in with Apple for
authentication, CloudKit encryption where appropriate, and the system's privacy indicators.

**Never store passwords or secrets in plain text.** Not in files, logs, analytics, or error
messages.

## Requesting permission

Ask when the person uses the feature, not at launch, unless the permission is required for the app
to function at all. Write a purpose string that is a brief, complete sentence: specific, active,
sentence case, ending with a period.

| Good | Bad |
| --- | --- |
| "The app records during the night to detect snoring sounds." | "Microphone access is needed for a better experience." |
| "Your location is used to show nearby stores." | "Turn on location access." |
| "Notifications tell you when a transfer completes." | "Allow notifications to continue." |

The purpose string appears in the system alert after the app name. It is not marketing copy; it is
the reason the system will show.

### Pre-alert screens

If you show a custom screen before the system alert, it must:

- Have **one button**, titled with something like "Continue" or "Next" — not "Allow". "Allow"
  competes with the system alert's allow button and manipulates the choice.
- Make clear that the button opens the system alert.
- Not offer a way to skip the system alert unless a legal consent flow requires it.

### Tracking

App tracking is sensitive. Never precede the system tracking alert with a custom screen that
confuses or misleads people. Prohibited patterns include incentives, imitation request screens,
showing an image of the alert, and annotating the screen behind the alert. These are App Review
rejections.

### Location button

On iOS, iPadOS, and watchOS, the system location button gives people a lightweight way to share
their location for a specific feature. You can customize its title, glyph, colors, and corner
radius, but not the rest of its appearance. Make sure the text fits at all accessibility sizes and
in every language.

## Protecting data

- Prefer passkeys to passwords. If passwords remain, require two-factor authentication and support
  password autofill.
- Use biometrics (Face ID, Touch ID, Optic ID) to protect access to logged-in accounts.
- Store sensitive information in the keychain, never in plain-text files.
- Do not invent a custom authentication scheme. Use passkeys, Sign in with Apple, or the system's
  password autofill.
- Do not log tokens, passwords, personal data, or full request bodies.
- Clear sensitive data from memory and screenshots where the platform allows it.
- Provide account deletion and data export where the law or platform expects it.

## Privacy in the interface

- Do not show sensitive content in notifications; you cannot predict who sees the lock screen.
- Consider privacy before showing search history or recent items on a shared device.
- Use secure text fields for secrets; never prepopulate a password.
- Explain why a feature needs access before the system prompt, not after denial.
- If someone declines, degrade gracefully; do not nag or block nonessential features.
- Respect the system's privacy indicators (camera, microphone, location) and do not try to hide
  them.

## Anti-patterns

- A permission prompt on launch with a generic purpose string.
- Asking for contacts, location, and notifications in one burst before any value.
- A custom pre-alert with an "Allow" button.
- A tracking screen that imitates the system alert or offers an incentive.
- Passwords in plain text, logs, or analytics.
- "We value your privacy" with no specific statement of what is collected.
- Requesting a permission the feature does not use.
- Blocking the whole app after a denied permission that is not essential.
- Sensitive content in notifications or on the lock screen.

## Checklist

- [ ] Every permission is requested in context, when the feature needs it.
- [ ] Purpose strings are specific, active, sentence case, and end with a period.
- [ ] Pre-alert screens have one button, labeled "Continue"/"Next", not "Allow".
- [ ] Tracking follows the system rules; no misleading pre-alert.
- [ ] Only necessary data is collected; on-device processing is used where possible.
- [ ] Secrets are in the keychain; no plain-text passwords or tokens.
- [ ] Passkeys, Sign in with Apple, or system password autofill are preferred.
- [ ] Sensitive content does not appear in notifications or logs.
- [ ] Declining a permission leaves the app usable.
- [ ] Account deletion and data controls are findable.
- [ ] Search history and recent items are privacy-safe.
- [ ] The app respects system privacy indicators and settings.

## Sources

- [Apple HIG — Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy)
- `https://developer.apple.com/design/human-interface-guidelines/privacy` › Best practices, Requesting permission, Pre-alert screens, Tracking requests, Location button, Protecting data
- [Apple HIG — Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts)
- [Apple HIG — Sign in with Apple](https://developer.apple.com/design/human-interface-guidelines/sign-in-with-apple)

## Related

- [Onboarding](../patterns/onboarding.md)
- [Notifications](../patterns/notifications.md)
- [Data entry](../patterns/data-entry.md)
- [Principles](principles.md) — Responsibility
- [Accessibility](accessibility.md)
