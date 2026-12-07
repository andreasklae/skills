---
name: Hierarchy and craft
type: craft
source: https://developer.apple.com/design/human-interface-guidelines/design-principles
updated: 2026-11-02
---

# Hierarchy and craft

Craft is what makes a screen feel finished: the alignment you cannot see, the spacing that makes
groups read as groups, the state that appears before anyone asks, the transition that does not make
people wait. It is also the first thing to go when a screen is assembled from components without a
point of view.

This page is a working checklist for the details.

## Hierarchy

- **One primary thing per screen.** A title, a primary action, a main content area. If two things
  compete, one of them is secondary and should look it.
- **Order by importance**, top to bottom and leading to trailing. Put the most important content
  first; do not make people scan to find it.
- **Use size, weight, and color in that order.** Size is the strongest signal, weight next, color
  last. Do not use all three on every element.
- **Group with space before lines.** A gap is quieter than a divider. Use a divider only when the
  grouping needs to survive scrolling or dense content.
- **Indent to show subordination**, not to fill space. An indented item claims a parent.
- **Progressive disclosure.** Show the minimum, reveal detail on demand. A screen that shows
  everything at once has no hierarchy; it has a list.

## Spacing and alignment

- Use a consistent spacing scale. Pick four to six steps and use them everywhere.
- Align related edges. Break alignment only for deliberate emphasis.
- Keep consistent internal padding. A card with 16 pt padding next to one with 12 pt reads as a
  mistake, not a choice.
- Nested corners: `child radius = parent radius − gap` when a child is anchored to a parent corner.
  Concentric radii look intentional; mismatched radii look almost right.
- Optically center icons and asymmetric shapes. Geometric centering often looks off.
- Leave room around touch targets. A 44 pt target with no spacing is still hard to hit.

## Type

- Fewer typefaces, more hierarchy. One family with weights beats three families.
- Use the system text styles or a documented scale. Ad hoc sizes produce a screen that is almost
  consistent.
- Keep body text at a comfortable measure; constrain wide columns.
- Use color for secondary information, not for decoration.
- Check the largest Dynamic Type size. Craft that breaks at large text is not craft.

## Color

- One color, one meaning. If the accent marks interaction, it does not also decorate headings.
- Use contrast deliberately: primary content strongest, secondary quieter, tertiary quietest.
- Do not use pure black on pure white as a default; system labels are tuned for comfort.
- Check every pair in light, dark, and Increase Contrast.
- Let one color be the signature. If every color is a statement, none is.

## Icons and imagery

- One icon family, one weight, one perspective.
- Match icon weight to adjacent text.
- Use SF Symbols before drawing a custom glyph.
- Give images a purpose and a crop that works at every size.
- Do not use an image as the only carrier of meaning without a description.

## States

A screen is not finished when the happy path works. Design:

- default
- loading
- empty
- error
- success
- disabled
- selected
- focused (keyboard/pointer)
- offline
- largest text
- light and dark
- reduced motion / reduced transparency

The empty, error, and disabled states are where craft is most visible because they are the ones
most often left to the framework's defaults.

## Motion

- Motion should be brief and purposeful. If it delays the next action, it is too long.
- Match the direction of the gesture and the hierarchy.
- Use system transitions before inventing one.
- Respect Reduce Motion.
- One orchestrated moment is enough; do not animate every element.

## Copy

- Labels say what happens.
- Errors say what went wrong and how to fix it.
- Empty states offer a next step.
- One name per action, everywhere.
- Read the screen aloud. If it sounds like a robot or a billboard, rewrite it.

## The final pass

1. **Squint.** Does the hierarchy survive? Can you tell what matters from across the room?
2. **Remove one thing.** A divider, a badge, a label, a color, an animation. Does the screen
   improve?
3. **Check the edges.** The last row, the longest title, the smallest screen, the largest text, the
   empty state, the error, the disabled control.
4. **Check the transitions.** Does the screen enter and leave the way the platform expects?
5. **Check the focus.** On desktop and iPad, can you see where the keyboard is?
6. **Check the numbers.** Contrast, hit sizes, font sizes, spacing. Craft is measurable.

## Anti-patterns

- Every element in a card, every card with the same weight.
- A divider between every row, so nothing is grouped.
- Three font families and five weights.
- A custom radius on every component, each slightly different.
- A hover state on some controls and not others.
- An empty state that says "No data".
- An error that says "Something went wrong".
- A disabled button with no explanation.
- An animation on every interaction.
- A design that looks fine in a screenshot but breaks at large text.

## Checklist

- [ ] One primary thing per screen; the hierarchy is obvious when squinting.
- [ ] Spacing comes from a small, consistent scale.
- [ ] Related edges align; nested radii are concentric.
- [ ] Type uses a documented hierarchy; body text is legible at large sizes.
- [ ] One color means one thing; contrast is checked in all appearances.
- [ ] Icons share one family and weight.
- [ ] Default, loading, empty, error, success, disabled, selected, and focus states exist.
- [ ] Light, dark, largest text, reduced motion, and reduced transparency are tested.
- [ ] Motion is brief, purposeful, and optional.
- [ ] Copy says what happens and how to recover.
- [ ] One accessory has been removed.
- [ ] The edges and transitions have been checked, not just the happy path.

## Sources

- [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) › Craft, Delight
- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Apple HIG — Typography](https://developer.apple.com/design/human-interface-guidelines/typography)
- [Apple HIG — Color](https://developer.apple.com/design/human-interface-guidelines/color)
- `https://developer.apple.com/design/human-interface-guidelines/design-principles` › Craft
- `https://developer.apple.com/design/human-interface-guidelines/layout` › Visual hierarchy

## Related

- [Anti-generic](anti-generic.md)
- [Layout](../foundations/layout.md)
- [Typography](../foundations/typography.md)
- [Motion](../foundations/motion.md)
- [Principles](../foundations/principles.md)
