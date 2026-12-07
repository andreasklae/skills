---
name: Notifications
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/notifications
updated: 2026-11-02
---

# Notifications

A notification is an interruption you are asking for. It should arrive because something timely
and useful happened, say it in one line, and let people act without opening the app when possible.
Most notification problems are not copy problems; they are frequency and relevance problems.

## The rule

**Be concise and informative.** People turn on notifications for quick updates. One clear sentence
beats a paragraph.

**Never send duplicates for the same thing.** If someone has not responded, sending again fills
Notification Center and trains them to turn notifications off.

**Do not tell people to perform tasks inside the app.** If a simple action is possible, offer a
notification action. Otherwise, do not use the notification as a to-do list.

**Use an alert, not a notification, for an error.** Notifications are for timely updates; alerts
are for problems in the current context.

**Handle foreground notifications gracefully.** When the app is in front, its notifications do not
appear. Present the information in the interface: increment a badge, insert the new row, show a
quiet status. Do not show a redundant banner.

**Protect privacy.** Do not include sensitive, personal, or confidential information. You cannot
predict who will see the lock screen.

## Content

- A short title and one line of body. The title says what happened; the body adds the detail.
- No marketing language in a transactional notification.
- No vague "You have an update" or "Open the app to see more".
- Use the app's voice, but keep it plain and specific.
- Localize and pluralize correctly.

## Actions and badging

- Offer actions for simple tasks that can be completed without opening the app.
- Keep actions short and unambiguous.
- Use badges for counts or status; reserve them for information that matters.
- Badge the tab or app icon when there is new content, not for every event.
- Clear badges when the relevant content has been seen.

## Interruption levels

- Represent urgency accurately. If everything is "Time Sensitive", nothing is.
- Use the Time Sensitive level only for events happening now or within the hour. The system will
  ask people to evaluate it, and repeated misuse erodes trust.
- Use passive delivery for informational updates that can wait.
- Respect Focus and scheduled delivery.

## Permissions and marketing

- Ask for notification permission in context, when the person enables a feature that needs it.
- If you send marketing notifications, separate them from transactional ones and make opt-out easy.
- Do not use notifications to ask for ratings, promote unrelated products, or re-engage people who
  have abandoned the app without a genuine reason.

## Anti-patterns

- A notification for every like, view, or sync.
- Repeating the same notification because it was not opened.
- "Open the app to continue" with no other content.
- Sensitive content on the lock screen.
- A marketing push disguised as a transactional update.
- Time Sensitive used for a weekly digest.
- A badge that never clears.
- An error delivered as a notification.
- A foreground banner duplicating content already on screen.

## Checklist

- [ ] Each notification is timely, specific, and worth the interruption.
- [ ] No duplicates for the same event.
- [ ] The notification does not instruct people to open the app.
- [ ] Errors use alerts, not notifications.
- [ ] Foreground updates appear in the interface, not as redundant banners.
- [ ] No sensitive or personal information is shown.
- [ ] Simple actions are available as notification actions.
- [ ] Badges are meaningful and clear when content is seen.
- [ ] Urgency levels are accurate; Time Sensitive is rare.
- [ ] Permission is requested in context.
- [ ] Marketing is separate and easy to opt out of.

## Sources

- [Apple HIG — Notifications](https://developer.apple.com/design/human-interface-guidelines/notifications)
- [Apple HIG — Managing notifications](https://developer.apple.com/design/human-interface-guidelines/managing-notifications)
- `https://developer.apple.com/design/human-interface-guidelines/notifications` › Best practices, Content, Notification actions, Badging
- `https://developer.apple.com/design/human-interface-guidelines/managing-notifications` › Best practices, Sending marketing notifications

## Related

- [Feedback](feedback.md)
- [Writing](../foundations/writing.md)
- [Onboarding](onboarding.md)
- [Principles](../foundations/principles.md) — Responsibility
