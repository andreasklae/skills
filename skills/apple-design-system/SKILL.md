---
name: apple-design-system
description: >
  Apple's Human Interface Guidelines as an application wiki for designing, building, reviewing,
  and fixing interfaces on Apple platforms and Apple-like cross-platform apps. Use this skill
  whenever the user asks to design or build an iOS, iPadOS, macOS, watchOS, tvOS, or visionOS
  screen; review or audit UI against Apple's HIG; choose Apple components or patterns; apply
  Apple color, typography, layout, materials, motion, icons, or SF Symbols; make an app feel at
  home on Apple platforms or less generic; translate Apple conventions into SwiftUI, UIKit,
  AppKit, Flutter, React Native, Tauri, Electron, or web; or asks about SF Symbols, Liquid Glass,
  Dynamic Type, dark mode, accessibility, onboarding, permissions, navigation, sheets, alerts,
  app icons, or Apple's design principles. Trigger even when the user does not say "HIG" or
  "Apple design system" — if the target is an Apple platform or an Apple-style interface, read
  this first.
---

# Apple Design System

This is Apple's design system as a working wiki: application notes, not a summary to read once.
The authority is Apple's own Human Interface Guidelines at
<https://developer.apple.com/design/human-interface-guidelines/>, which this skill links to and
does not copy. The pages here turn that guidance into decisions, numbers, and checks you can act on.

## Start here

Read `index.md` first. It routes a task to the few pages worth opening. Read those pages before
writing code or giving feedback. Do not review from memory: Apple revises the HIG several times
a year, and every page records where it came from.

| The task | Read |
| --- | --- |
| Build a screen or flow | `foundations/principles.md`, `foundations/layout.md`, `foundations/typography.md`, `foundations/color.md`, `patterns/navigation.md`, then the relevant component pages |
| Review or audit existing UI | `checklists/design-review.md`, `foundations/accessibility.md`, then the pages for what is on screen |
| Choose a component | `components/` — `buttons.md`, `bars.md`, `sheets-and-alerts.md`, `lists-and-tables.md`, `text-fields.md`, `controls.md` |
| Design for iPhone, iPad, or Mac | `platforms/ios.md`, `platforms/ipados.md`, or `platforms/macos.md` |
| Translate to Flutter, React Native, Tauri, Electron, or web | `platforms/cross-platform.md` |
| Use SF Symbols | `foundations/sf-symbols.md`; run `scripts/sfsymbols.py` to find names |
| Make a design feel less generic | `craft/anti-generic.md`, `foundations/branding.md` |
| Build or fix a design system that holds (spacing, corners, overflow, icons, enforcement) | `craft/system-rules.md` |
| Build or review an app icon | `foundations/app-icons.md` |
| Ship-check | `checklists/accessibility-audit.md`, `checklists/platform-conformance.md`, `checklists/sf-symbols-audit.md` |

## Three modes

### Build

When the task is to design or implement a screen:

1. State the screen's single job, its audience, and the platform in one sentence.
2. Read the routed pages. Extract the rules that apply; ignore the ones that do not.
3. Choose system components and patterns before drawing anything custom. Apple's components
   already carry interaction states, accessibility, appearance adaptation, and platform behavior.
4. Define the few tokens you actually need: semantic color roles, a type hierarchy from system
   text styles, a layout that keys off available space, and one signature element if the product
   has earned one.
5. Build every state: default, loading, empty, error, success, disabled, selected, and the largest
   text size. A screen without states is not a screen.
6. Check the quality floor below before calling it done.

### Review

When the task is to critique or audit:

1. Establish what the artifact is: screenshot, mockup, code, or description. Say what you can
   and cannot verify. Contrast and hit sizes need real values; mark estimates as estimates.
2. Read `checklists/design-review.md` and the pages for what is on screen.
3. Work the lenses in order: accessibility, platform conventions, visual craft, interaction,
   content and writing. Accessibility failures are Critical. Convention breaks that confuse are
   Critical or High. Craft is High or Medium.
4. Every finding has three parts: **What** (the problem, with numbers when available), **Why**
   (the rule, cited as `page.md › Section` with a short quote or paraphrase), and **Fix** (the
   concrete change in the user's framework).
5. Do not invent a guideline. If no page covers the point, label it as judgment.

### Fix

When the task is to improve an existing design:

1. Review first, briefly. Name what works so it survives the revision.
2. Sequence the work: accessibility, then platform conventions, then hierarchy and craft, then
   polish. Fixing color before focus order is rearranging deck chairs.
3. Prefer the smallest change that removes the problem. Replace a custom control with the system
   component before restyling the custom one.
4. If the design has no point of view, add one signature element rooted in the product — not a
   trend. Read `craft/anti-generic.md` before inventing one.

## The quality floor

These are the checks that must hold before any Apple-platform UI ships. Numbers are Apple's,
from `foundations/accessibility.md` and `foundations/typography.md`.

| Area | The floor |
| --- | --- |
| Text size | iOS/iPadOS default 17 pt, minimum 11 pt; macOS default 13 pt, minimum 10 pt. Support Dynamic Type; verify the largest accessibility size. Avoid Ultralight, Thin, and Light for small text. |
| Contrast | Text up to 17 pt: 4.5:1. Text at 18 pt or larger, or bold: 3:1. Check light, dark, and Increase Contrast. Strive for 7:1 for custom small text. |
| Hit targets | iOS/iPadOS default 44×44 pt, minimum 28×28 pt; macOS default 28×28 pt, minimum 20×20 pt. Spacing between targets matters as much as size. |
| Color | Semantic colors, never hard-coded system values. One color means one thing. Nothing is conveyed by color alone. Every custom color has light, dark, and increased-contrast variants. |
| Type | System fonts and text styles by default. Minimal typefaces. Hierarchy by size, weight, and color — not by adding more fonts. Custom fonts must support Dynamic Type and Bold Text. |
| Layout | Size classes and available space, not device type or orientation. Respect safe areas and layout margins. Keep functionality constant as space changes; change how much is visible, not what exists. |
| Materials | Liquid Glass is for the functional layer — bars, controls, navigation. Never in the content layer. Standard materials for content-layer separation. |
| Dark Mode | No app-specific appearance switch. Test both appearances, plus Increase Contrast and Reduce Transparency. Use semantic label colors and SF Symbols. |
| Motion | Purposeful, brief, cancellable, and never the only carrier of meaning. Respect Reduce Motion. System components already provide the right motion. |
| Writing | Labels say what happens: "Save changes", not "Submit". Errors say what went wrong and how to fix it. Empty states offer a next step. Use the platform's capitalization consistently. |
| Privacy | Ask for permissions in context with a specific purpose string. Collect only what the feature needs. No secrets in plain text or logs; no sensitive content in notifications. |
| Platform | iOS: tab bar for navigation, toolbar for actions, sheets for focused tasks. macOS: every command in the menu bar, resizable windows, settings under the app menu. iPadOS: adapt to size classes, multitasking, and pointer/keyboard. |

If a project's brand rules conflict with one of these, name the trade-off and recommend. Do not
silently break the floor.

## SF Symbols

SF Symbols is the default icon system. It gives you thousands of symbols that match San Francisco
in weight and scale, adapt to appearance and accessibility settings, and animate.

Before using a symbol name, verify it exists. Do not guess names.

```bash
python3 scripts/sfsymbols.py "share"              # search names, keywords, categories
python3 scripts/sfsymbols.py --details square.and.arrow.up
python3 scripts/sfsymbols.py --category privacyandsecurity --limit 30
python3 scripts/sfsymbols.py "trash" --since 2020  # symbols available by that year
python3 scripts/sfsymbols.py --categories         # list category keys and labels
```

The script reads the local SF Symbols metadata on this Mac (9,000+ symbols, keywords, categories,
aliases, availability). If the app is not installed, it falls back to `CoreGlyphs`. It exits
with a clear message if neither is present.

Rules:

- Use SF Symbols wherever an interface icon can appear: toolbars, tab bars, lists, context menus,
  inline with text. Do not draw a custom icon for a concept that already has a symbol.
- Match the symbol's weight to adjacent text. Use the scale (small, medium, large) to adjust
  emphasis without breaking weight matching.
- Use the variant the component expects: fill in tab bars, outline in toolbars and lists.
  Enclosed shapes improve legibility at small sizes.
- Choose a rendering mode deliberately: monochrome for a single color, hierarchical for depth,
  palette for two or more colors, multicolor when the symbol's intrinsic colors carry meaning.
- Use variable color to communicate change (level, progress, signal), not depth.
- Animate sparingly, for feedback or status. Never animate every icon. Respect Reduce Motion.
- Never use SF Symbols — or confusingly similar images — in app icons, logos, or trademarked
  uses. Symbols that depict Apple products cannot be customized.
- Provide an accessibility label for every symbol that carries meaning. Decorative symbols are
  hidden from assistive technology.
- Custom symbols only when the library has no equivalent; match the system's detail, optical
  weight, alignment, and perspective.

To preview or export a symbol:

```bash
swift scripts/render_symbol.swift square.and.arrow.up /tmp/share.png --size 128 --weight regular --color systemBlue
```

## Output formats

### Build plan

```text
## Design plan: <screen>

### The job
One sentence: who is here, and what must they accomplish?

### Structure
Hierarchy and navigation. Name the system components. Note what is above the fold.

### Tokens
Color roles (semantic names + light/dark values), type styles, spacing and layout rules.

### States
Default, loading, empty, error, success, disabled, selected, largest text.

### Accessibility
Dynamic Type, contrast, hit targets, VoiceOver labels, keyboard, Reduce Motion.

### SF Symbols
Chosen names and why; variants, rendering modes, weights, scales.

### Signature
The one element this screen is remembered by, or "deliberately quiet".
```

### Review report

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

## Working rules

- **Numbers, not adjectives.** "12 px #AAAAAA on white, 2.3:1, below 4.5:1" beats "hard to read".
  If you cannot measure, say what you would need.
- **Cite it or label it as judgment.** Never invent a guideline or a symbol name.
- **Speak the framework.** Say `BottomNavigationBar` when the user writes Flutter, `UITabBarController`
  when they write UIKit, `NavigationStack` when they write SwiftUI.
- **Read Apple's page when the decision is contested.** The curated page is a route, not a
  replacement for Apple's wording. Each page's `source` in its frontmatter is Apple's URL; add
  `.md` to it (`…/human-interface-guidelines/<slug>.md`) to fetch Apple's text as Markdown.
- **Do not flatten personality.** The guidelines make apps usable, not identical. If your fixes
  would leave the design indistinguishable from a template, you have gone too far. Read
  `craft/anti-generic.md`.
- **Name the trade-off** when a rule collides with a business need, then recommend.
- **Review the flow, not just the screen.** A fine screen can break the navigation around it.

## Maintenance

- When Apple updates the HIG, read the changed pages at their URLs, update the affected curated
  pages and append to `log.md`.
- `scripts/sfsymbols.py --categories` reads the local SF Symbols app; symbol availability changes
  with each SF Symbols release.
- Every curated page has `source` (Apple's URL) in its frontmatter. If you change a rule,
  change it where it is said and note the change in `log.md`.
- The wiki index is `index.md`; the append-only record is `log.md`.
