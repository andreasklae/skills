---
name: Principles
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/design-principles
source_file: raw/apple-hig/design-principles.md
updated: 2026-11-02
---

# Principles

Apple's eight design principles are tools for weighing competing priorities, not a checklist to
pass. They sit above the component and foundation rules: a screen that breaks a principle has a
bigger problem than any single guideline it breaks. Apple reintroduced them on June 8, 2026.

Use them in this order when a decision is contested: Purpose first, then Responsibility and
Agency, then Familiarity and Flexibility, then Simplicity and Craft, and Delight last. A design
that is delightful but purposeless has failed at the top of the list.

| Principle | Apple's line | The question to ask | Failure smells like |
| --- | --- | --- | --- |
| Purpose | Make something meaningful. | What is this screen for, and does every element serve it? | Features that exist because they were easy; a screen with no single job. |
| Agency | Let people do things their own way. | Can people explore, skip, and recover from mistakes? | Forced flows, no escape, no undo, hidden state. |
| Responsibility | Act in people's best interest. | Are permissions, data use, and intent transparent? | Permission prompts without a reason; collecting more than you need. |
| Familiarity | Build on what people know. | Do the patterns match the platform and stay consistent? | Custom navigation, invented gestures, the same action named three ways. |
| Flexibility | Adapt to diverse contexts and needs. | Does it work across sizes, inputs, text sizes, and abilities? | Fixed widths, one input method, layout that breaks at large text. |
| Simplicity | Be clear and direct. | Has every element earned its place? | Decoration, duplicate actions, density without hierarchy. |
| Craft | Care about every detail. | Are spacing, alignment, wording, and motion finished? | Misaligned edges, inconsistent radii, clipped text, abrupt transitions. |
| Delight | Make it human. | Is there a feeling here, and is it the right one? | Whimsy that delays the task; delight mistaken for decoration. |

## Purpose — make something meaningful

- Name the screen's single job in one sentence. If you cannot, the screen is doing too much.
- Ask what the product is for at every stage, not only at kickoff. Purpose drifts during
  implementation.
- Focus on making the most important features great rather than adding more features. A product
  with a clear use is more effective than a broad one with none.
- Investigate existing solutions before inventing. If you rebuild a familiar pattern, say what
  your version does better.

**In practice:** a screen that tries to be a dashboard, an onboarding step, and a settings page
at once has no purpose. Split it.

## Agency — let people do things their own way

- Stay out of the way. The best interface is the one that gets someone to the task.
- Let people explore without being locked into a flow. Guided flows need an obvious skip or exit.
- Build forgiveness in: undo, cancel, back, and a way to recover from mistakes without losing work.
- Keep people informed about what is happening. Hidden state and silent failure remove agency.

**In practice:** a multi-step wizard with no "Skip" and no back button fails Agency even if every
step is beautiful.

## Responsibility — act in people's best interest

- Be transparent about what the product does and why, from the first interaction.
- Ask for permissions in context, with a clear rationale. A permission prompt on launch is a
  failure of both Responsibility and Onboarding.
- Collect only what the product needs. Anticipate misuse and put protections in place.
- Do not use dark patterns: no pre-checked consent, no hidden cancellation, no fake urgency.

**In practice:** if the purpose string could be written for any app, it is not a rationale.

## Familiarity — build on what people know

- Use real-world and platform concepts people already understand. A tab bar, a sheet, a menu,
  and a back gesture are knowledge you do not have to teach.
- Keep visuals and interactions consistent. Once a behavior is established, apply it everywhere.
- Provide clear feedback with system patterns: alerts, progress, selection states, errors.
- Consistency is not rigidity. A custom control can keep familiar sizing, placement, and behavior
  while changing its surface.

**In practice:** a custom bottom bar that looks like a tab bar but acts like a toolbar breaks
Familiarity twice — appearance promises navigation, behavior delivers actions.

## Flexibility — adapt to diverse contexts and needs

- Design for everyone. Treat accessibility as a priority from the start, not a pass at the end.
- Preserve context when the layout changes. Keep content and controls in predictable positions
  and use natural transitions.
- Support the inputs people actually use: touch, keyboard, pointer, voice, Apple Pencil, and
  assistive technologies.
- Approach every platform with intention. An iPad app is not a stretched iPhone app; a Mac app
  is not an iPad app in a window.

**In practice:** test the largest Dynamic Type size, the narrowest window, keyboard-only use, and
Reduce Motion. If one of them breaks, the design is not flexible yet.

## Simplicity — be clear and direct

- Include just what is necessary. Simplicity is not minimalism; it is a focused experience that
  keeps the important things close.
- Be concise. The simplest wording is usually the most universal.
- Establish hierarchy so people know where they are and what comes next.
- Remove one thing. If nothing can go without loss, the design is already lean.

**In practice:** every extra button, badge, divider, and label costs attention. Ask what each one
buys.

## Craft — care about every detail

- Quality sets the tone. Be deliberate about spacing, alignment, type, color, motion, sound, and
  wording.
- Experiment and iterate. Prototype early, discard what does not work, and test in real settings.
- Maintain the craft after shipping. Keep up with platform capabilities and keep the quality bar.
- Craft is visible in the edges: the last row, the empty state, the error, the disabled control,
  the transition between two screens.

**In practice:** a screen is not finished when the happy path works. It is finished when the
unhappy paths look designed too.

## Delight — make it human

- Identify the emotion the product should inspire, and let it shape the design. A fitness app
  energizes; a meditation app calms; a game thrills.
- Create defining moments. A button press, a completion, an empty state, or an error can carry
  character.
- Do not mistake delight for decoration. Delight that delays the task is friction.
- Consider the whole. Delight is the sum of freedom, safety, familiarity, and flexibility — not
  an animation added at the end.

**In practice:** one signature moment, spent where the product's meaning is clearest, beats
whimsy on every screen.

## Using the principles in a review

1. **Purpose:** can you state the screen's job and its thesis? If not, say so before critiquing
   pixels.
2. **Responsibility and Agency:** permissions, data, exits, undo, and reversibility. These are
   Critical when broken.
3. **Familiarity and Flexibility:** platform conventions, consistency, size classes, inputs,
   text scaling.
4. **Simplicity and Craft:** hierarchy, restraint, alignment, type, color, motion, copy.
5. **Delight:** is there a point of view? Is it the right one for this product? Is it in one
   place, or sprayed everywhere?

## Sources

- [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- `raw/apple-hig/design-principles.md` › Purpose, Agency, Responsibility, Familiarity, Flexibility, Simplicity, Craft, Delight

## Related

- [Accessibility](accessibility.md)
- [Layout](layout.md)
- [Writing](writing.md)
- [Anti-generic](../craft/anti-generic.md)
- [005 Familiarity before novelty](../decisions/005-familiarity-before-novelty.md)
