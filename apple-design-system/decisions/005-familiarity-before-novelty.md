---
name: Familiarity before novelty
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/design-principles
source_file: raw/apple-hig/design-principles.md
---

# 005 — Familiarity before novelty

## Context

People bring a lifetime of knowledge about the physical world and other software to every new
interface. A tab bar, a sheet, a back gesture, a menu, and a toggle are learned once and reused
everywhere. An invented interaction has to be learned from scratch, and the novelty is rarely worth
the cost to the person who just wants to finish a task.

Apple's Familiarity principle says to build on what people know and apply it consistently. The
design principles also warn against inconsistency: once a behavior is established, applying it
everywhere is what gives people confidence.

## Decision

Use the platform's established pattern unless there is a specific, product-driven reason not to.
When you deviate, keep the familiar sizing, placement, and behavior, and change only the surface.
Document the deviation and the reason.

Novelty is a budget. Spend it on one signature element, not on the navigation model.

## Consequences

- People can use the app without a tutorial for the basics.
- The app inherits platform expectations, including accessibility and input behavior.
- The product may look more conventional; identity must come from content, type, color, voice, and
  one moment.
- A deliberate deviation needs testing with real people, not just a designer's confidence.
- Cross-platform apps must decide per platform; one shared pattern everywhere will feel foreign
  somewhere.

## Application

- Tab bar for top-level navigation; toolbar for actions; sheet for a focused task; alert for a
  critical choice.
- Swipe-back works; a visible Back button also exists.
- Standard symbols for standard actions; custom symbols only for concepts the library lacks.
- If you replace a system control, preserve its hit size, states, placement, and accessibility
  semantics.
- Write down the reason for any deviation; "it looks better" is not enough.

## Related

- [Principles](../foundations/principles.md) › Familiarity
- [001 System components first](001-system-components-first.md)
- [Navigation](../patterns/navigation.md)
- [Anti-generic](../craft/anti-generic.md)
