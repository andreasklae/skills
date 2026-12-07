---
name: Semantic colors
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/color
source_file: raw/apple-hig/color.md
---

# 002 — Semantic colors

## Context

A color value is a fact about one appearance on one display. A color role is a fact about the
interface: "this is the primary label", "this is the surface behind grouped content", "this is the
destructive action". Apple's system colors are defined by role, and they adapt to light, dark,
Increase Contrast, vibrancy, and Liquid Glass.

Hard-coding a system color's current value freezes one adaptation and breaks the rest. Naming a
custom color by its value ("blue600") makes it impossible to change the role later without
searching for every use.

## Decision

Name colors by role, not by value. Use system semantic colors for standard roles. For custom roles,
define a token with light, dark, and increased-contrast variants, and use the token everywhere.

One role, one meaning. If a color is used for two different meanings, split it into two roles.

## Consequences

- The interface adapts to appearance and accessibility settings without per-screen work.
- Design and code share a vocabulary (`surface`, `content.secondary`, `accent`, `destructive`).
- A rebrand changes tokens, not every screen.
- Custom roles require contrast testing in every variant; a token is not an excuse to skip the
  numbers.
- Some colors will look less saturated or less "designed" than a hand-picked hex; that is the cost
  of legibility.

## Application

- `label`, `secondaryLabel`, `tertiaryLabel`, `separator`, `systemBackground`,
  `secondarySystemBackground`, `systemFill`, `tintColor`.
- Custom: `color.surface`, `color.surface.elevated`, `color.content`, `color.content.secondary`,
  `color.accent`, `color.signal.success`, `color.signal.warning`, `color.signal.destructive`.
- Never use a separator color as a text color, or a secondary label color as a background.

## Related

- [Color](../foundations/color.md)
- [Dark Mode](../foundations/dark-mode.md)
- [Accessibility](../foundations/accessibility.md)
