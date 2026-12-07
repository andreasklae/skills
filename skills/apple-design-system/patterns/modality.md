---
name: Modality
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/modality
source_file: raw/apple-hig/modality.md
updated: 2026-11-02
---

# Modality

A modal view takes people out of their current context and requires an explicit action to dismiss.
That is a strong move. Use it when focus is the point — a short task, a critical choice, a
self-contained flow — and not as a shortcut for navigation.

## The rule

**Present content modally only when there is a clear benefit.** A modal should help people focus
or make a choice that affects their content or device. If the content can live in the normal
navigation, put it there.

**Keep the task simple, short, and streamlined.** If the modal is complicated, people lose track
of what they suspended to enter it.

**Never build an app inside the app.** A hierarchy of views inside a modal makes people forget how
to retrace their steps. If subviews are unavoidable, provide one path through and avoid buttons
that look like the dismiss button.

**Always provide an obvious way out.** Follow the platform's conventions: a Cancel or Done button
in the toolbar, a swipe down on a sheet, Escape on a keyboard, or a close button in the content.
If closing could lose work, confirm before dismissing.

**One modal at a time.** Do not stack sheets, popovers, or modals. If an action inside a sheet
needs another sheet, close the first before opening the second.

## Choosing the container

| Need | Use | Not |
| --- | --- | --- |
| A short, focused task | Sheet | A full-screen navigation push |
| A critical choice or confirmation | Alert | A custom overlay |
| Choices related to an intentional action | Action sheet / confirmation dialog | An alert with two buttons |
| A small amount of related content | Popover (iPadOS, macOS) | A sheet |
| In-depth content or a complex task | Full-screen modal or a new window | A cramped sheet |
| Supplementary, nonmodal content | Split view, panel, or nonmodal sheet | A modal that blocks the parent |

## Sheets

- Display one sheet at a time from the main interface.
- Include a Cancel button on the leading edge and a Done button on the trailing edge for a single
  view. In a multistep flow, use Back and Done after the first step.
- Do not show Cancel, Done, and Back together.
- Always pair Done with a Cancel or Back; Done alone implies completing is the only exit.
- Support swipe-to-dismiss. If there are unsaved changes, confirm with an action sheet.
- Use the medium detent for progressive disclosure when it helps; include a grabber when the sheet
  is resizable. Use only the large detent when the content needs the height.
- On iPadOS, prefer page or form sheet styles over a custom size.
- On macOS, consider a new window or full screen for a prolonged task instead of a sheet.

## Alerts

- Use alerts sparingly. They interrupt; make each one essential.
- Do not use an alert only to provide information. Put the information in context.
- Do not alert for common, undoable actions, even destructive ones. Use undo.
- Do not show an alert when the app starts.
- Title: what happened, in one or two lines. Avoid "Error" and error codes.
- Message: only if it adds value; keep it short.
- Buttons: one or two words, verbs that name the result. "Erase", "Delete", "Convert" — not "OK"
  unless the alert is purely informational.
- Put the most likely choice on the trailing side of a row or the top of a stack. Cancel goes on
  the leading side or the bottom.
- Use the destructive style for a destructive action the person did not deliberately choose. Always
  include Cancel. Do not make Cancel the default.
- Support Escape, Command-Period, or the platform's cancel gesture.

## Action sheets

- Use an action sheet — not an alert — to offer choices related to an intentional action.
- Keep the title to one line. Provide a message only if necessary.
- Put destructive choices at the top and style them destructively.
- Include a Cancel button when an action could destroy data.
- Use action sheets sparingly; they interrupt too.

## Popovers

- Use a popover for a small amount of information or a few related tasks.
- Point the arrow at the element that revealed it; do not cover that element or essential content.
- Show one popover at a time; never cascade popovers.
- Do not put another view on top of a popover, except an alert.
- Use a Close button only for confirmation or guidance; otherwise, dismiss on outside tap or
  selection.
- Save work when a nonmodal popover closes automatically. Discard only on an explicit Cancel.
- Do not use a popover for a warning; people can miss it or dismiss it accidentally.

## Anti-patterns

- A sheet for a task that belongs in the navigation.
- A sheet on top of a sheet.
- A modal with no visible exit.
- Done as the only button.
- An alert with "OK" as the default for a destructive action.
- An alert on launch.
- An alert for a routine success.
- A popover used for a warning.
- A modal that looks like a navigation destination, so people try to swipe back.
- A full-screen modal for a two-field form on iPad.

## Checklist

- [ ] Modality has a clear focus benefit; it is not hiding a navigation problem.
- [ ] The task is short, simple, and self-contained.
- [ ] There is one obvious way out; platform gestures work.
- [ ] Unsaved changes are protected before dismissal.
- [ ] Only one modal is visible at a time.
- [ ] The container matches the job: sheet, alert, action sheet, popover, full screen, or window.
- [ ] Sheets have Cancel/Back and Done, not all three.
- [ ] Alerts are rare, essential, and actionable; titles say what happened.
- [ ] Destructive actions are styled and always have Cancel.
- [ ] Popovers point at their source and do not cascade.
- [ ] The modal is visually distinct from a navigation destination.

## Sources

- [Apple HIG — Modality](https://developer.apple.com/design/human-interface-guidelines/modality)
- [Apple HIG — Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)
- [Apple HIG — Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
- [Apple HIG — Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets)
- [Apple HIG — Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers)

## Related

- [Sheets and alerts](../components/sheets-and-alerts.md)
- [Feedback](feedback.md)
- [Navigation](navigation.md)
- [Writing](../foundations/writing.md)
