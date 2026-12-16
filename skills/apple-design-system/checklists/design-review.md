---
name: Design review
type: checklist
source: https://developer.apple.com/design/human-interface-guidelines/design-principles
updated: 2026-11-02
---

# Design review

Use this checklist when reviewing a screen, a flow, a mockup, or a codebase. Work the lenses in
order. Accessibility failures are Critical; platform breaks that confuse are Critical or High;
craft is High or Medium. Cite the page and section for every finding, or label it as judgment.

## Before you judge

- [ ] Platform and framework are known: iOS, iPadOS, macOS, or cross-platform.
- [ ] App category and audience are known.
- [ ] The artifact is identified: screenshot, mockup, code, or description. State what can and
      cannot be verified. Contrast and sizes need real values.
- [ ] The screen's job and thesis are stated in one sentence, or their absence is noted.
- [ ] The user's goal is known: full audit, a specific worry, or a direction for improvement.

## Lens 1 — Accessibility (Critical)

- [ ] Text scales to the largest accessibility size without clipping or overlap.
- [ ] Contrast: 4.5:1 for text up to 17 pt; 3:1 at 18 pt or bold; 7:1 target for small custom text.
- [ ] Hit targets: 44×44 pt default / 28×28 minimum on iOS/iPadOS; 28×28 / 20×20 on macOS.
- [ ] Controls have spacing around them, not just size.
- [ ] No state or category is conveyed by color alone.
- [ ] Every meaningful image and icon has an accessibility label; decorative ones are hidden.
- [ ] Keyboard-only use works, with visible focus and logical order.
- [ ] Every gesture has a non-gesture alternative.
- [ ] Reduce Motion, Reduce Transparency, Increase Contrast are handled.
- [ ] Audio has captions or a transcript; audio cues have visual or haptic doubles.
- [ ] VoiceOver, Voice Control, Switch Control, and Assistive Access work.

## Lens 2 — Platform conventions (Critical/High)

iOS/iPadOS:

- [ ] Tab bar for top-level navigation; visible; few tabs; labels; fill symbols; no overflow.
- [ ] Toolbar for actions on the current view.
- [ ] Sheets are used for focused tasks, with a visible exit and swipe-to-dismiss.
- [ ] Search has a primary position if it matters.
- [ ] Safe areas, Dynamic Island, home indicator, and keyboard avoidance are respected.
- [ ] Swipe-back and swipe actions work, with visible alternatives.
- [ ] iPadOS: size classes, multitasking, pointer, keyboard, Pencil.
- [ ] iPhone Duo: size classes, both displays, fold, Split View.

macOS:

- [ ] Every command is reachable from the menu bar, with shortcuts.
- [ ] Windows resize, move, hide, and support full screen.
- [ ] Toolbar items are shortcuts, not the only route.
- [ ] Sidebar can be hidden and resized.
- [ ] Settings use the Settings window and Command-Comma.
- [ ] Pointer hover, focus, context menus, and keyboard-only use work.
- [ ] Native window chrome and menu bar are preserved.

## Lens 3 — Visual craft (High/Medium)

- [ ] One primary thing per screen; hierarchy is obvious when squinting.
- [ ] Spacing comes from a small scale; related edges align; nested radii are concentric.
- [ ] Every shadow follows its shape: no square corner past a rounded one (light appearance, zoomed on the corners; `craft/system-rules.md`).
- [ ] Siblings sharing a place (stacked cards, rows) have one inset and one corner, set by their container (`craft/system-rules.md`).
- [ ] At the narrowest window, crowded, nothing overflows: rows drop words before icons; text ellipsizes; stacks scroll.
- [ ] States and choices are pictures (icon, figure, diagram) with the sentence in the tip; every action has an icon that means it, the same one everywhere.
- [ ] Few typefaces; documented hierarchy; body legible at large sizes.
- [ ] One color, one meaning; contrast checked in light, dark, and Increase Contrast.
- [ ] Icons share one family and weight; SF Symbols before custom glyphs.
- [ ] Motion is purposeful, brief, cancellable, and optional.
- [ ] One signature element; the boldness is concentrated.
- [ ] One accessory can be removed.

## Lens 4 — Interaction (Medium)

- [ ] Something appears immediately while loading; the app stays usable.
- [ ] Progress is determinate when possible and accurate.
- [ ] Feedback is in context; alerts are rare and actionable.
- [ ] Destructive, irreversible actions warn; undo covers the rest.
- [ ] Modals have an obvious exit and a short task.
- [ ] Data entry pulls from the system, offers choices, and validates early.
- [ ] Empty states explain why and offer a next step.
- [ ] Errors say what went wrong and how to fix it.

## Lens 5 — Content and writing (Medium)

- [ ] Labels start with a verb and say what happens.
- [ ] The same action keeps its name through the flow.
- [ ] Capitalization is consistent per element type.
- [ ] Errors are specific, neutral, and actionable.
- [ ] Empty states are useful and temporary.
- [ ] Settings labels describe the on state.
- [ ] Copy is plain, localized, and free of jargon and gendered defaults.
- [ ] Device-specific verbs are correct (tap, click, select).

## Severity

| Severity | Meaning |
| --- | --- |
| Critical | Accessibility failure; unusable on some devices, sizes, or inputs; convention break that confuses. |
| High | Real friction; poor contrast or readability; looks foreign on the platform; templated with no point of view. |
| Medium | Suboptimal pattern; missed system component; small inconsistency. |
| Low | Polish and edge cases. |

## Report format

```text
## Design review: <name>

### Summary
Two or three sentences. Rating: Excellent / Good / Needs work / Critical issues.
Name the design's thesis and its point of view, or that it lacks one.

### Critical
- **What** — the problem, with numbers.
- **Why** — `page.md › Section`: the rule.
- **Fix** — the concrete change.

### Improvements
Same format, tagged High / Medium / Low.

### Craft notes
Point of view, typography, signature element, restraint.

### What works
Specific patterns to keep.

### Platform notes
Mobile vs desktop, iPadOS multitasking, iPhone Duo, framework translation.
```

Include only sections with content; Summary always appears. A strong design gets a short review.
Do not over-critique; a design with no Critical or High findings gets Summary, What works, and a few
Improvements.

## Working rules

- Numbers, not adjectives. "12 px #AAAAAA on white, 2.3:1" beats "hard to read".
- Cite it or label it as judgment. Never invent a guideline.
- Speak the user's framework.
- Name the trade-off when a rule collides with a business need.
- Review the flow, not just the screen.
- Do not flatten the personality.

## Sources

- [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
- `https://developer.apple.com/design/human-interface-guidelines/accessibility`, `https://developer.apple.com/design/human-interface-guidelines/design-principles`, `https://developer.apple.com/design/human-interface-guidelines/layout`

## Related

- [Accessibility audit](accessibility-audit.md)
- [Platform conformance](platform-conformance.md)
- [Principles](../foundations/principles.md)
- [Anti-generic](../craft/anti-generic.md)
