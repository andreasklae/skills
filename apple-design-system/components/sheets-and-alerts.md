---
name: Sheets and alerts
type: component
source: https://developer.apple.com/design/human-interface-guidelines/sheets
source_file: raw/apple-hig/sheets.md
updated: 2026-11-02
---

# Sheets and alerts

Sheets, alerts, action sheets, and popovers are the modal family. They differ in how much they
block, how they dismiss, and what they are good at. Choosing the wrong one makes a simple task feel
heavy or a serious decision feel casual.

## Which one

| Component | Blocks | Dismissal | Best for |
| --- | --- | --- | --- |
| Sheet | Parent view | Swipe down, Cancel/Done, outside tap on iPad | A short, focused task |
| Full-screen modal | Everything | Explicit button, platform gesture | In-depth content or a complex task |
| Alert | Everything | A button; no outside tap | A critical choice or problem |
| Action sheet / confirmation dialog | Everything | A choice or Cancel | Choices related to an intentional action |
| Popover | Nothing outside it | Outside tap, selection, Close | A small amount of related content or a few tasks |

If the content can live in the normal navigation, it should. Modality is for focus, not for
organization.

## Sheets

### Anatomy

- A sheet rises from the bottom on iPhone, appears centered on iPad, and attaches to the window on
  Mac.
- A **grabber** at the top indicates the sheet can be resized; it also works with VoiceOver.
- **Detents** are resting heights. The system defines a large detent (full height) and a medium
  detent (about half). Custom detents are possible.
- Toolbar: Cancel on the leading edge, Done on the trailing edge for a single view. In a multistep
  flow, Back replaces Cancel after the first step; do not show all three.

### Rules

- One sheet at a time from the main interface.
- For a complex or prolonged flow, consider a full-screen modal or a new window instead.
- Always provide a way out besides Done. Done alone implies completing is the only exit.
- Support swipe-to-dismiss. If there are unsaved changes, confirm with an action sheet.
- Use the medium detent for progressive disclosure when it helps; use only the large detent when
  the content needs the height.
- Include a grabber when the sheet is resizable.
- On iPadOS, prefer page or form sheet styles over a custom size.
- On macOS, a self-contained document-editing task often belongs in a separate window.

## Alerts

### Anatomy

- Title, optional message, and up to three buttons.
- iOS, iPadOS, macOS, and visionOS alerts can include a text field.
- macOS and visionOS alerts can include an icon and an accessory view; macOS can add a suppression
  checkbox and a Help button.

### Rules

- Use alerts sparingly; they interrupt.
- Do not use an alert only to provide information. Put it in context.
- Do not alert for common, undoable actions, even destructive ones. Use undo.
- Do not show an alert at launch.
- Title: what happened, specifically, in one or two lines. Avoid "Error" and error codes.
- Message: only if it adds value; keep it short.
- Buttons: one or two words, verbs that name the result. "Erase", "Delete", "Convert" — not "OK"
  unless the alert is purely informational.
- Most likely choice on the trailing side of a row or the top of a stack; Cancel on the leading
  side or bottom.
- Use the destructive style for a destructive action the person did not deliberately choose.
  Always include Cancel; do not make Cancel the default.
- Support Escape, Command-Period, or the platform's cancel gesture.

## Action sheets

- Use an action sheet, not an alert, to offer choices related to an intentional action.
- Title short enough for one line; message only if necessary.
- Destructive choices at the top, styled destructively.
- Include Cancel when an action could destroy data.
- Use sparingly; they interrupt too.

## Popovers

- A small amount of information or a few related tasks.
- The arrow points at the element that revealed it; do not cover that element or essential content.
- One popover at a time; never cascade.
- Nothing on top of a popover except an alert.
- Close button only for confirmation or guidance; otherwise dismiss on outside tap or selection.
- Save work when a nonmodal popover closes automatically; discard only on explicit Cancel.
- Do not use a popover for a warning.

## Anti-patterns

- A sheet for a task that belongs in the navigation.
- A sheet on a sheet.
- A modal with no visible exit.
- Done as the only button.
- An alert with "OK" as the default for a destructive action.
- An alert on launch, or an alert for a routine success.
- An action sheet with no Cancel when data can be lost.
- A popover used for a warning or a long form.
- A full-screen modal for a two-field form on iPad.
- A sheet that looks like a navigation destination, so people try to swipe back.

## Checklist

- [ ] The modal container matches the job: sheet, alert, action sheet, popover, or full screen.
- [ ] There is one obvious way out, including the platform's gesture.
- [ ] Unsaved changes are protected before dismissal.
- [ ] Only one modal is visible at a time.
- [ ] Sheets have Cancel/Back and Done, not all three.
- [ ] Alerts are rare, essential, and actionable; titles say what happened.
- [ ] Destructive actions are styled and always have Cancel.
- [ ] Popovers point at their source and do not cascade.
- [ ] The modal is visually distinct from a navigation destination.
- [ ] The modal's task is short enough for the container.

## Sources

- [Apple HIG — Sheets](https://developer.apple.com/design/human-interface-guidelines/sheets)
- [Apple HIG — Alerts](https://developer.apple.com/design/human-interface-guidelines/alerts)
- [Apple HIG — Action sheets](https://developer.apple.com/design/human-interface-guidelines/action-sheets)
- [Apple HIG — Popovers](https://developer.apple.com/design/human-interface-guidelines/popovers)

## Related

- [Modality](../patterns/modality.md)
- [Feedback](../patterns/feedback.md)
- [Buttons](buttons.md)
- [Writing](../foundations/writing.md)
