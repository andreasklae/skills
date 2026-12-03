---
name: Loading
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/loading
source_file: raw/apple-hig/loading.md
updated: 2026-11-02
---

# Loading

The best loading experience finishes before people notice it. When it cannot, the interface owes
people three things: something to look at, something else to do, and an honest sense of how long
the wait will be.

## The rule

**Show something as soon as possible.** Placeholder text, a skeleton, cached content, or a
progress indicator. An empty screen reads as a broken app, not a loading one.

**Keep the app usable.** Load in the background. Let people navigate to other areas, read cached
content, or continue a task while the rest arrives. Do not block the whole interface for one
request.

**Prefer determinate progress.** People can decide whether to wait, do something else, or come
back. When a process starts indeterminate and later becomes measurable, switch to a determinate
indicator.

**Be accurate.** A bar that jumps to 90% in five seconds and then sits for five minutes feels
deceptive. Even out the pace.

**Keep it moving.** A stationary indicator reads as a stall or a frozen app. If a process stalls,
say so and offer a next step.

**Let people cancel or pause when it is safe.** If canceling loses progress, warn before
canceling and offer to resume.

## Choosing the indicator

| Situation | Use |
| --- | --- |
| Short, unknown duration | Activity indicator (spinner), but only if the wait is brief |
| Known duration or measurable progress | Determinate progress bar |
| Content with a known shape | Skeleton or placeholder rows |
| Background refresh with existing content | Keep the content; show a subtle updating state |
| Long download with a lot to show | Progress plus useful content, tips, or previews |
| Operation that can be paused | Progress plus Pause and Cancel |

Do not switch from a circular indicator to a bar mid-process. The shape change disrupts the
interface; pick one and keep it.

## Descriptions

- A short description can add context: "Downloading 3 of 12 photos" beats "Loading".
- Avoid vague labels like "Loading" or "Authenticating" when they add nothing.
- Keep the indicator in a consistent location so people can find it across screens.

## Cancellation

- If interrupting is safe, offer Cancel.
- If interrupting loses downloaded data or work, offer Pause as well, and explain the consequence.
- If canceling causes significant loss, ask for confirmation with a clear option to resume.

## Background work

- Download large assets in the background, after install or during updates, when the platform
  supports it.
- Do not make people watch an installation. Show content as it becomes available.
- If loading takes an unavoidably long time, give people something interesting to do or read;
  estimate the wait so you neither rush them nor repeat the content.

## Anti-patterns

- A blank screen with a spinner and no context for ten seconds.
- A full-screen modal that blocks everything while one list loads.
- A progress bar that is really an indeterminate animation.
- Progress that jumps backward.
- A spinner that stops without an error.
- "Loading..." as the only explanation for a long wait.
- A Cancel button that does not cancel, or cancels without warning about lost work.
- Switching from a spinner to a bar halfway through.

## Checklist

- [ ] Something appears immediately: skeleton, cached content, or progress.
- [ ] The rest of the app remains usable while content loads.
- [ ] Progress is determinate when the duration is measurable.
- [ ] Progress is accurate and moves at a believable pace.
- [ ] The indicator does not stall without an explanation.
- [ ] Long waits offer context, content, or a useful activity.
- [ ] Cancel and Pause are offered when safe; consequences are explained.
- [ ] The indicator style does not change mid-process.
- [ ] The indicator has a consistent location.
- [ ] Stalls and failures show a clear next step.

## Sources

- [Apple HIG — Loading](https://developer.apple.com/design/human-interface-guidelines/loading)
- [Apple HIG — Progress indicators](https://developer.apple.com/design/human-interface-guidelines/progress-indicators)
- [Apple HIG — Launching](https://developer.apple.com/design/human-interface-guidelines/launching)

## Related

- [Feedback](feedback.md)
- [Motion](../foundations/motion.md)
- [Writing](../foundations/writing.md)
- [Principles](../foundations/principles.md) — Agency, Craft
