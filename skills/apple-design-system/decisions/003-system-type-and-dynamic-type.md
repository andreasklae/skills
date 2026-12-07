---
name: System type and Dynamic Type
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/typography
source_file: raw/apple-hig/typography.md
---

# 003 — System type and Dynamic Type

## Context

The system fonts — San Francisco and New York — are designed for Apple displays, support Dynamic
Type and Bold Text, have optical sizes, and match SF Symbols in weight. A custom font can express a
brand, but it does not automatically inherit any of that.

Body text is the part of the interface people read most. A beautiful display face that is illegible
at 13 pt, or that ignores the person's text-size setting, is a net loss.

## Decision

Use the system font and system text styles for body, navigation, controls, and data. Use a custom
font for display, headlines, and brand moments when the brand genuinely needs it, and only after
verifying legibility, Dynamic Type, Bold Text, localization, and all required weights.

Hierarchy comes from size, weight, and color within one family — not from adding families.

## Consequences

- Text scales with the system setting; layouts must be built to survive it.
- The interface feels native and matches SF Symbols.
- Brand typography is concentrated in the places where it has the most impact.
- A custom face carries an ongoing accessibility obligation; it is not a one-time asset choice.
- Designers cannot rely on a fixed point size; specs must describe roles and relative sizes.

## Application

- Use text styles: Large Title, Title 1–3, Headline, Body, Callout, Subheadline, Footnote,
  Caption 1–2.
- Body 17 pt on iOS/iPadOS, 13 pt on macOS; minimum 11 pt and 10 pt respectively.
- Avoid Ultralight, Thin, and Light for small text.
- Custom fonts: implement Dynamic Type and Bold Text, provide real weights, and test the largest
  accessibility size.
- Do not embed system fonts; use the platform APIs.

## Related

- [Typography](../foundations/typography.md)
- [Accessibility](../foundations/accessibility.md)
- [Branding](../foundations/branding.md)
