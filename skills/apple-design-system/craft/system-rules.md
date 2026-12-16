---
name: System rules
type: craft
source: Claudex's design language (brain/wiki/concepts/design-language.md in the Claudex repo), built on the HIG pages this wiki cites
updated: 2026-11-09
---

# System rules — what makes a design system hold

The HIG says what a good screen looks like. These rules are about keeping a whole app that way while many people
(and agents) change it one piece at a time. They were worked out building Claudex's design system (macOS, web
tech, 2026-11) and are written to apply to any project. Each says what it protects against; break one only where
that reason does not reach your case, and say so.

**Provenance.** *[HIG]* rests on Apple's guidance (cited by Apple's URL). *[judgement]* is ours: tested
in one app, not Apple's word. Numbers marked *(Claudex)* are that app's choices, not requirements.

## 1. The physical model

- **Every element has a home, and comes and goes by the same path.** A sheet opens from what opened it and closes
  back into it; a panel belongs to an edge; one object across two states morphs rather than swapping. *[HIG,
  motion; Apple's "Designing Fluid Interfaces"]* Protects against an interface that teleports things.
- **Focus, tension, release.** Hover winds a control toward its result (feedforward), press winds it further,
  release fires the action and lets it settle. **After a release it rests, even while still hovered**; hover returns
  only after the pointer leaves and comes back. *[judgement on the HIG's motion guidance]* Protects against an icon
  that half-undoes its own answer (a disclosure arrow that turns back toward its hover tilt on release).
- **One meaning, one signature.** Answers are a small vocabulary used everywhere: an error shakes, a warning nods,
  success is usually silent, a level ticks. It plays at the cause, never alone (a word or icon says it too), once,
  and under Reduce Motion it is its end state. *[judgement; macOS's own error shake]*
- **An animation superseded mid-way leaves no trace.** If an element changes again before its transition ends,
  the new one replaces the old cleanly: give transitions a generation and let the stale one remove itself.
  *[judgement]* Protects against ghost glyphs drawn over each other in fast, parallel updates.

## 2. Geometry you can measure

- **Content near a circular corner.** For equal horizontal and vertical insets inside a circular corner of radius R, a rectangular item clears the arc by d when its nearest corner sits at d + (R − d)(1 − cos(π/4)) from both edges (0 ≤ d ≤ R). This is geometry, not an Apple-mandated padding value. Apply it to the visible bounds of icons or text, preserve the hit area, and check optical balance at each supported size. For nested surfaces, match the curve family as well as radius and measure the inset from the actual outer edge. [CSS corner shaping](https://www.w3.org/TR/css-borders-4/#corner-shaping)
- **Concentric means exact.** A child in its parent's corner, the same distance `d` from both edges, has radius
  `R − d`. Below a smallest nested radius (≈4px) it is no longer nested: give it its own radius instead of a
  curve that cannot be parallel. *[HIG, layout; Apple's concentric shapes]*
- **One interval per container.** A container's inset and the gap between its children are one value. Two
  spacings that belong together are equal or clearly different (one at least twice the other). *[judgement]*
- **Nothing pokes out** of a rounded parent; a child flush with an edge takes the parent's radius there. *[HIG]*
- **Nothing square cuts a shadow.** A rounded shape that casts a shadow (a drop shadow, a glow, the shadow
  Liquid Glass draws for itself) paints outside its own edge. Whatever clips at the shape's bounding box (a parent's
  `overflow: hidden`, SwiftUI's `.clipped()` or a `Rectangle` clip, a window or view edge flush with the shape) cuts
  that shadow along straight lines, and past the curve the box's corner shows as a faint square. Clip to the shape
  itself, or leave the clip standing outside the shadow's reach (its blur radius plus its offset; system glass on
  iOS and macOS needs about 32pt, measured), or give the shape no shadow and let a border separate it. A clip that
  exists only to hide something (a collapsed view at zero height) applies only while it hides. Look in light
  appearance, zoomed in on a corner: that is where such a shadow shows. *[judgement; geometry]* Protects against a
  fault that is invisible in dark mode and returns each time a container is wrapped in a clip for an unrelated reason.
- **The container gives its children their geometry.** Where several elements share a place (cards stacked above a
  composer, rows in a list), the place sets their inset, nested corner and side padding, and a child's own
  margins and radius are overruled. *[judgement]* Protects against siblings drifting apart one change at a time:
  aligning each child fixes today's children, not the next one someone adds.
- **Rounder than you think.** On a modern Apple-like surface, generous radii read as calm: Claudex settled on
  10/16/24 px for small/medium/large *(Claudex)*, after its first 6/10/16 felt hard. Pills and circles stay round;
  every other corner is a continuous-curvature squircle where the platform can draw one. *[HIG, materials; judgement
  on the numbers]*

## 3. Room, words and icons

- **When it does not fit, it makes room; it never overflows.** A row running out of width drops its words first
  (each icon stays; the word becomes its tooltip and accessible name), then its optional parts (a second way to do
  the same thing, such as move-up/down arrows beside a drag handle). Text that may be cut ellipsizes and keeps a
  readable minimum width. A stack past its height scrolls; the controls under it never shrink. **Measure** whether
  content fits as drawn; do not guess with breakpoints, which break when a label, a language or a count changes.
  *[judgement; HIG layout's "adapt to the space"]*
- **Every action, concept and state has an icon that means it**, so the interface still reads with the words
  gone, and the same thing has the same icon everywhere. Keep a glossary that ties word, meaning and icon (and the
  words never to use). *[judgement; HIG icons, writing]* Protects against the previous rule having nothing to fall
  back to, and one meaning drawn three ways.
- **A picture before a sentence.** Show a state, choice or count as its icon, a figure or a small diagram (a full
  ring for a spent limit, bars for an effort level, an hourglass and a countdown for something held); put the
  sentence in the tooltip and accessible name. *[judgement; HIG writing: "be brief"]* Protects against controls
  explaining themselves in paragraphs nobody reads.
- **An icon pack is closed.** Icons come from one pack (SF Symbols where it has the meaning); a missing one is
  requested and reviewed, with existing icons offered as alternatives, never drawn on the spot. *[judgement]*

## 4. Values

- **Every value comes from a scale** (spacing, type roles, radii, control heights, colours by role) and **every
  value names something that exists**: a token or variable used must be defined or carry a fallback. In CSS a
  `var(--x)` that names nothing resolves silently to the initial value. *[judgement]* Protects against a type size
  or colour that quietly is not there.
- **Colour by role.** A colour from data (a project's hue) is drawn at a theme-set lightness, and as text mixed
  with the text colour, so every hue passes 4.5:1 in both appearances. A status colour's text is checked on its
  own tinted background, not only on the page. *[HIG, color; judgement on the mix]*

## 5. How a system holds

In order of strength:

1. **By construction.** Components own every value; feature code passes meaning (`variant`, `size`, `tone`).
2. **From one source.** Tokens and their types are generated, never restated. A string two layers depend on (a
   client's text a server recognises) is a contract: generate it into both, or test it on both ends.
3. **Checked, with reasons.** A linter for raw values, undefined tokens and banned words; an exception carries its
   reason in the code (`design: allow — why`).
4. **Measured in the running page.** What a static check cannot see: nested corners, lopsided insets, things poking
   out, **content spilling out of its box**, small targets, contrast as rendered. Run it **crowded and narrow**
   (long text, every optional card shown, the smallest supported window) in two engines, not at one comfortable
   width with ordinary content.
5. **Seen.** What only a person can judge goes to them as an interactive review page, with choices preselected and
   room for a note.

Faults found one at a time by eye are the sign a rule is missing from 1–4. When the same kind of fault comes back,
fix the system upstream (a container rule, a measurement, a check), not the instance.

## Worked example

Claudex (macOS, Electron + React): the design artifact `assets/design/` (tokens, laws, component contracts, motion
as data), the fit rule `web/src/ui/system/fit.ts`, the composer shelf `web/src/features/chat/shelf.css`, the
inspector `web/src/ui/system/inspect.ts`, the checker `web/scripts/check-design.mjs`; the reasons in its brain's
postmortem `2026-11-09-interface-faults-found-one-at-a-time.md`.

## Related

- [Hierarchy and craft](hierarchy-and-craft.md), [Anti-generic](anti-generic.md)
- [Layout](../foundations/layout.md), [Motion](../foundations/motion.md), [Icons](../foundations/icons.md)
- [Design review](../checklists/design-review.md)
