---
name: Content over chrome
type: decision
date: 2026-11-02
status: accepted
source: https://developer.apple.com/design/human-interface-guidelines/branding
source_file: raw/apple-hig/branding.md
---

# 006 — Content over chrome

## Context

Every pixel spent on chrome is a pixel not spent on the thing people came for. Apple's branding
guidance is explicit: branding defers to content, logos do not repeat, and the interface should
recede so the content can carry the experience.

At the same time, an interface with no point of view feels generic. The answer is not more chrome;
it is better content, type, color, imagery, and a few defining moments.

## Decision

Let content lead. Remove decorative chrome, repeated logos, ornamental dividers, and interface
elements that exist only to signal brand. Spend the saved attention on the content, the type, and
one signature element.

Navigation and controls remain familiar and functional; they are not the place for brand
experiments.

## Consequences

- The app feels calmer and more confident.
- Brand identity has fewer places to live, so each one must be better chosen.
- Screens rely on hierarchy, typography, and imagery rather than decoration.
- The launch screen is not a branding surface; the app icon and the content carry identity.
- A design with weak content cannot be rescued by chrome; the content problem must be solved.

## Application

- Remove a logo from the navigation bar unless it provides context.
- Replace a decorative divider with space or grouping.
- Move brand color into the content layer or a single primary action.
- Use one signature element, not a branded treatment on every component.
- Let the app icon do the identity work at the system level.
- Ask: if this element disappeared, would the person lose anything? If not, remove it.

## Related

- [Branding](../foundations/branding.md)
- [Anti-generic](../craft/anti-generic.md)
- [Hierarchy and craft](../craft/hierarchy-and-craft.md)
- [Principles](../foundations/principles.md) › Simplicity
