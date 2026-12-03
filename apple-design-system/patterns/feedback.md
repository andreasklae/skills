---
name: Feedback
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/feedback
source_file: raw/apple-hig/feedback.md
updated: 2026-11-02
---

# Feedback

Feedback is how the interface tells people what happened, what is happening, and what they can do
next. It belongs near the thing it describes, in the channel that matches its importance, and in
more than one modality when the message matters.

## The rule

**Make feedback accessible.** Use color, text, sound, and haptics together where appropriate, so
people can receive the message whether they are looking, listening, or using VoiceOver.

**Integrate status into the interface.** Show it near the item it describes: an unread count in
the toolbar, a sync state next to the account, a validation message under the field. Do not make
people leave the context to find out what happened.

**Match the interruption to the stakes.** Most feedback is inline. Alerts are for critical,
ideally actionable information. Notifications are for timely updates outside the app. Using an
alert for a routine success trains people to dismiss alerts without reading.

**Warn before unexpected, irreversible loss.** If deleting is the expected result of the action,
do not warn every time; offer undo instead. If the loss is unexpected or cannot be undone, warn
and offer a way out.

**Confirm significant completion.** A successful payment, a sent message, a finished export — a
brief confirmation is welcome. Routine actions do not need a celebration; people expect them to
work.

**Explain why a command cannot run.** "Cannot save: the file is read-only" is feedback.
A disabled button with no explanation is a dead end.

## Channels

| Need | Channel | Interruption |
| --- | --- | --- |
| Content changed in place | Updated content, inline animation | None |
| Action succeeded | Inline check, brief confirmation, haptic | Low |
| Validation problem | Inline message under the field | Low |
| Background task finished | Badge, subtle indicator, notification | Low to medium |
| Destructive action about to happen | Alert or action sheet | High |
| Critical problem needing a decision | Alert | High |
| Time-sensitive update outside the app | Notification | Medium to high |

## Success, failure, and recovery

- Success: brief, specific, and near the action. "Saved to Photos", not "Success!".
- Failure: what went wrong, why, and what to do. Put it where the problem is, and preserve the
  person's input.
- Recovery: undo for reversible actions; a retry or an alternative for failures; a way back for
  dead ends.
- Never use a toast as the only record of an error that requires action. Toasts disappear.

## Haptics and sound

- Pair audio cues with haptics and visual cues; never make sound the only carrier.
- Use haptics for confirmation, warning, and physical metaphors, not for every tap.
- Respect the system's sound and haptic settings.

## Anti-patterns

- An alert for every successful save.
- A spinner that disappears with no success or failure message.
- An error toast that vanishes before it can be read.
- A disabled control with no explanation.
- A destructive action with no warning and no undo.
- A warning for a loss the person explicitly intended.
- Feedback far from the action, in a global banner.
- Color-only validation.
- A success animation that blocks the next action.

## Checklist

- [ ] Every action has a visible response, near the action.
- [ ] Feedback uses more than one modality when the message matters.
- [ ] Alerts are reserved for critical, actionable information.
- [ ] Unexpected irreversible loss is warned; expected loss offers undo instead.
- [ ] Significant completion is confirmed; routine success is quiet.
- [ ] Unavailable commands explain why.
- [ ] Errors preserve input and offer a fix.
- [ ] Toasts are not the only record of an actionable error.
- [ ] Haptics and sound have visual equivalents.
- [ ] Feedback does not block the next action.

## Sources

- [Apple HIG — Feedback](https://developer.apple.com/design/human-interface-guidelines/feedback)
- [Apple HIG — Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
- [Apple HIG — Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)
- [Apple HIG — Playing haptics](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)

## Related

- [Loading](loading.md)
- [Modality](modality.md)
- [Writing](../foundations/writing.md)
- [Motion](../foundations/motion.md)
