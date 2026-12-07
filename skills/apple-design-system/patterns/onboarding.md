---
name: Onboarding
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/onboarding
source_file: raw/apple-hig/onboarding.md
updated: 2026-11-02
---

# Onboarding

Onboarding is not a tour of the interface. It is the shortest path from "I just opened this" to
"I did something useful." Apple's guidance is consistent: launch instantly, teach through the
product, and ask for things only when they are needed.

## The rule

**Launch instantly.** People want to start. A launch screen exists to make startup feel fast, not
to advertise. Do not show an alert or a marketing screen on launch.

**Teach through interactivity.** People learn by doing. Let them try the action safely, discover
the feature, or play the mechanic. A context-specific tip near the thing it describes beats a
seven-page carousel.

**Keep a prerequisite flow brief and skippable.** If onboarding is genuinely required, make it
short, enjoyable, and easy to leave. If someone skips the tutorial, do not show it again on the
next launch; make it findable later in help, account, or settings.

**Focus on your app, not the system.** People know how to use their iPhone or Mac. Teach what is
specific to your product.

**Ask for permissions in context.** A permission prompt appears when the person does the thing
that needs it, with a purpose string that explains the benefit. A prompt on launch is a failure of
both onboarding and responsibility.

**Delay sign-in.** Let people experience the product before creating an account, unless the account
is genuinely required. If it is required, explain why.

## A workable sequence

1. **First launch:** the real interface, with the primary content or action visible. No carousel.
2. **First meaningful action:** a contextual tip or a small inline hint near the control.
3. **First success:** confirm what happened, briefly. Do not over-celebrate a routine action.
4. **First need for data or permission:** explain why, then ask. If the person declines, keep the
   app usable and show how to enable it later.
5. **First return:** restore the previous state so they continue where they left off.

## Launch and state restoration

- Provide a launch screen on platforms that require one; it should match the first screen closely
  enough that the transition is invisible.
- Restore the previous state on relaunch: scroll position, selected tab, open document, window
  placement on macOS.
- If startup detects a problem (no network, signed out), show cached or placeholder content with a
  nonintrusive explanation. Do not block the app behind an alert.

## Permissions

| Permission | Ask when | Purpose string should say |
| --- | --- | --- |
| Notifications | The person enables a feature that needs them | What will arrive, and why it is useful |
| Location | The person uses a location feature | The specific feature and the benefit |
| Camera / microphone | The person starts capturing | What is captured and what happens to it |
| Contacts / photos | The person shares or invites | What is accessed and why |
| Tracking | Only if required, and after explaining | What is tracked and the choice |

If someone declines, degrade gracefully. Do not nag, and do not make the core experience
unusable unless the permission is truly essential.

## Anti-patterns

- A multi-page carousel that teaches the interface before showing it.
- A sign-up wall before any value.
- A permission prompt on launch with a generic purpose string.
- A "skip" button that is hidden or styled as secondary when the flow is optional.
- An alert on launch announcing news, a sale, or a rating request.
- A tutorial that reappears on every launch.
- Onboarding that teaches how to use iOS instead of how to use the app.
- Restoring nothing, so every launch starts at the root.

## Checklist

- [ ] The app launches into the real interface, not a tour.
- [ ] The launch screen matches the first screen and does not advertise.
- [ ] Previous state is restored on relaunch.
- [ ] Teaching happens in context, through interaction.
- [ ] Any required onboarding is brief, skippable, and never repeated after a skip.
- [ ] The tutorial remains findable later.
- [ ] Sign-in is delayed until it is needed, with a reason.
- [ ] Permissions are requested in context with specific purpose strings.
- [ ] Declining a permission leaves the app usable.
- [ ] No launch alert, marketing screen, or rating request.
- [ ] Startup problems show cached content and a quiet explanation.

## Sources

- [Apple HIG — Onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding)
- [Apple HIG — Launching](https://developer.apple.com/design/human-interface-guidelines/launching)
- [Apple HIG — Managing accounts](https://developer.apple.com/design/human-interface-guidelines/managing-accounts)
- [Apple HIG — Privacy](https://developer.apple.com/design/human-interface-guidelines/privacy)

## Related

- [Privacy](../foundations/privacy.md)
- [Inclusion](../foundations/inclusion.md)
- [Writing](../foundations/writing.md)
- [Feedback](feedback.md)
- [Principles](../foundations/principles.md) — Agency, Responsibility
