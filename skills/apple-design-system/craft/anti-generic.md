---
name: Anti-generic
type: craft
source: https://developer.apple.com/design/human-interface-guidelines/branding
updated: 2026-11-02
---

# Anti-generic

Apple's guidelines make an app usable. They do not make it memorable. Those are different jobs,
and a design that only does the first can end up looking like every other app that followed the
same rules.

This page is the second job: finding a point of view that belongs to the product, without breaking
the platform.

## The three template looks

Generated interfaces cluster around a few defaults. If a design arrives with one of these and no
reason rooted in the product, it is a default, not a choice:

1. **Warm cream, high-contrast serif, terracotta accent.** The "editorial" default.
2. **Near-black, one acid-green or vermilion accent.** The "developer tool" default.
3. **Broadsheet of hairline rules, zero radius, dense columns.** The "serious publication" default.

Other reliable tells:

- A hero made of a big number over a small label, with a gradient accent.
- `01 / 02 / 03` markers on content that is not a sequence.
- Glassmorphism applied to cards because it looks modern.
- A bento grid with no content that needs a grid.
- A gradient blob behind a headline.
- An icon set from three different families.
- A dark theme that is just an inversion.

None of these is forbidden. Each is a default that needs a reason. If the reason is "it looks
good", keep looking.

## Finding a point of view

### 1. Ground it in the subject

Name the product, the audience, and the screen's single job. Then look at the subject's own
materials: the tools, artifacts, vocabulary, places, and rituals people associate with it. A
cycling app can draw from route maps, cadence, elevation profiles, and jersey typography. A
banking app can draw from ledger paper, stamps, vaults, and the language of trust. A developer tool
can draw from terminals, diffs, traces, and the physical act of typing.

The visual world should be recognizable to someone who knows the subject, and legible to someone
who does not.

### 2. Plan a compact token system

Before touching layout, write down:

- **Color:** four to six named roles with light/dark values and contrast figures. Surface, content,
  accent, signal. Not twenty swatches.
- **Type:** a display face used with restraint, a body face, and a utility face for data if needed.
  Show the scale and the minimum sizes.
- **Layout:** one sentence and an ASCII wireframe of the key screen at compact and regular widths.
- **Signature:** the one element this design will be remembered by, and why it belongs to this
  product.
- **Motion:** one orchestrated moment if it serves the subject; otherwise none.

### 3. Critique the plan before proposing it

Ask: would I have produced this same plan for a different product with a similar brief? If yes, it
is a default. Revise it and say what changed and why. If the plan already reads as specific, say so
and keep it.

Check the plan against the platform. Navigation and controls still use system components and
conventions. The signature lives in the content, the type, the color, the imagery, or one moment —
not in a reinvented tab bar.

### 4. Spend the boldness in one place

One signature element, everything around it quiet. A screen with a custom header, a custom tab bar,
a custom cursor, and an animated background has no signature; it has noise.

Apple's version of this: brand color is saved for primary actions and status, or moved into the
content layer; logos do not repeat; branding defers to content. The identity is carried by a few
well-chosen moves.

### 5. Remove one accessory

Ask what can go without loss. If nothing can, the design is already lean. If something can, remove
it and see whether the screen gets better. Most screens improve.

## The tension

"Feels at home on the platform" and "couldn't be mistaken for anyone else" are both real goals.
Resolve the tension the way Apple does:

- **Familiar components carry navigation and controls.** People should not have to learn how to
  use a tab bar again.
- **Identity lives in color, type, imagery, tone of voice, and a few defining moments.** Those are
  the places where a product can be unmistakable without being disorienting.
- **A restyled component keeps familiar sizing, placement, and behavior.** Change the surface, not
  the contract.
- **One signature element is enough.** Spend the boldness there.

## A workable signature

A signature can be small. It does not need a custom illustration system.

| Kind | Example |
| --- | --- |
| A type treatment | A distinctive display face used only for screen titles |
| A color move | One accent used only for the primary action, nowhere else |
| A spatial move | A persistent left rail that carries the product's taxonomy |
| A data visualization | A chart form that is specific to the domain |
| A motion moment | One transition that expresses the product's core metaphor |
| A content voice | Empty states and errors written in a recognizable voice |
| A material choice | A paper texture or a precision-instrument surface, used once |

The test: remove it, and the design becomes generic. If the design is still distinctive without
it, it was decoration.

## Anti-generic checklist

- [ ] The design has a one-sentence thesis tied to the product.
- [ ] The visual world comes from the subject, not from a trend.
- [ ] There is one signature element, and it is specific to this product.
- [ ] The boldness is concentrated, not sprayed across every screen.
- [ ] The palette has roles, not just hues; each color means something.
- [ ] The type carries some personality, but body text remains legible.
- [ ] Structure encodes real information; markers and dividers are not decoration.
- [ ] Navigation and controls still use familiar platform patterns.
- [ ] One accessory has been removed.
- [ ] The design would survive a blind comparison with a template.

## Sources

- [Apple HIG — Branding](https://developer.apple.com/design/human-interface-guidelines/branding)
- [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles) › Craft, Delight
- `https://developer.apple.com/design/human-interface-guidelines/branding` › Best practices
- `https://developer.apple.com/design/human-interface-guidelines/design-principles` › Craft, Delight

## Related

- [Branding](../foundations/branding.md)
- [Hierarchy and craft](hierarchy-and-craft.md)
- [Principles](../foundations/principles.md)
- [Typography](../foundations/typography.md)
- [Color](../foundations/color.md)
