---
name: System components first
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
source_file: raw/apple-hig/designing-for-ios.md
---

# 001 — System components first

## Context

Apple's system components ship with interaction states, accessibility behavior, appearance
adaptation, Dynamic Type, keyboard and pointer support, localization, right-to-left layout, and
platform conventions. A custom component inherits none of that for free, and the cost is paid every
time the platform changes.

At the same time, brand identity needs room. A product that uses stock components untouched can
feel like a template.

## Decision

Use the system component first. Customize its appearance only when the customization preserves
sizing, placement, behavior, and accessibility. Build a custom component only when no system
component can do the job, and then document which platform behaviors you have taken responsibility
for.

The default stack is: system component → system component with a custom style → custom component
that wraps the system behavior → fully custom control. Exhaust the earlier options before moving
down.

## Consequences

- The app inherits accessibility, appearance, localization, and future platform updates.
- The design may look more conventional; identity has to come from color, type, imagery, voice, and
  a few moments rather than from reinvented chrome.
- Custom components require an explicit accessibility and state audit.
- A restyled system component is usually safer than a new interaction, but it still needs testing
  at large text, in both appearances, and with Reduce Motion.

## Application

- A tab bar is a tab bar. Do not build a custom bottom bar that looks like one and behaves like a
  toolbar.
- A sheet is a sheet. Do not draw a card that slides up and calls itself a sheet.
- If you must customize, change the surface, not the contract: keep the hit size, placement,
  dismissal, and accessibility semantics.
- If you build custom, list the states and accessibility behaviors you now own.

## Related

- [Navigation](../patterns/navigation.md)
- [Bars](../components/bars.md)
- [005 Familiarity before novelty](005-familiarity-before-novelty.md)
- [Anti-generic](../craft/anti-generic.md)
