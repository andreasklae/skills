# Apple Design System — index

This is the catalog. `SKILL.md` explains how to use the wiki. Each page below is an application
note distilled from Apple's Human Interface Guidelines; the raw mirror of every HIG page is in
`raw/apple-hig/`.

## Start here

| If the task is | Open |
| --- | --- |
| Design or build a screen | `foundations/principles.md`, `foundations/layout.md`, `foundations/typography.md`, `foundations/color.md`, `patterns/navigation.md` |
| Review or audit a UI | `checklists/design-review.md`, `foundations/accessibility.md` |
| Improve a generic design | `craft/anti-generic.md`, `foundations/branding.md` |
| Make a design system hold across many changes | `craft/system-rules.md` |
| Use or audit SF Symbols | `foundations/sf-symbols.md`, `checklists/sf-symbols-audit.md` |
| Ship an app | `checklists/accessibility-audit.md`, `checklists/platform-conformance.md` |
| Translate from Apple terms | `platforms/cross-platform.md` |

## Foundations

- [Principles](foundations/principles.md) — Apple's eight principles as decision filters: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight.
- [Accessibility](foundations/accessibility.md) — vision, hearing, mobility, speech, and cognitive access; the numbers to hit and the states to test.
- [Color](foundations/color.md) — semantic colors, one meaning per color, light/dark/contrast, accent color, Liquid Glass color, wide color.
- [Typography](foundations/typography.md) — San Francisco and New York, text styles, Dynamic Type, legibility, hierarchy, custom fonts.
- [Layout](foundations/layout.md) — visual hierarchy, grouping, progressive disclosure, size classes, safe areas, adaptability.
- [Materials](foundations/materials.md) — Liquid Glass vs standard materials, the functional layer, variants, dimming, vibrancy.
- [Motion](foundations/motion.md) — purpose, feedback, brevity, cancellation, Reduce Motion, platform behavior.
- [Icons](foundations/icons.md) — interface icons, visual consistency, optical alignment, vector assets, accessibility labels.
- [SF Symbols](foundations/sf-symbols.md) — rendering modes, weights and scales, variants, animations, custom symbols, local lookup.
- [Writing](foundations/writing.md) — voice and tone, action labels, capitalization, errors, empty states, settings copy.
- [Dark Mode](foundations/dark-mode.md) — no app-level switch, semantic colors, contrast, icons and images in both appearances.
- [App icons](foundations/app-icons.md) — layers, Icon Composer, shape, simplicity, appearance variants, what not to put in an icon.
- [Branding](foundations/branding.md) — how brand lives inside Apple's system without fighting it.
- [Inclusion](foundations/inclusion.md) — inclusive language, imagery, and representation in UI content.
- [Privacy](foundations/privacy.md) — request only what you need, in context, with purpose strings; protect secrets and sensitive data.

## Patterns

- [Navigation](patterns/navigation.md) — tab bars, sidebars, split views, toolbars, search placement, hierarchy and adaptation.
- [Onboarding](patterns/onboarding.md) — launch instantly, teach through use, delay sign-in, ask for permissions in context.
- [Loading](patterns/loading.md) — show something immediately, keep the app usable, prefer determinate progress, allow cancellation.
- [Feedback](patterns/feedback.md) — status in context, alerts only for what matters, confirmation, error recovery.
- [Modality](patterns/modality.md) — when a modal is justified, sheets, alerts, action sheets, popovers, dismissal and data loss.
- [Searching](patterns/searching.md) — primary search placement, scope, suggestions, results, privacy.
- [Settings](patterns/settings.md) — good defaults, few settings, respect system settings, platform conventions.
- [Data entry](patterns/data-entry.md) — get data from the system, prefer choices, validate early, secure sensitive fields.
- [Notifications](patterns/notifications.md) — concise updates, no duplicates, actions, interruption levels, privacy.

## Components

- [Buttons](components/buttons.md) — styles, roles, hit region, labels, loading and destructive states.
- [Bars](components/bars.md) — tab bars, toolbars, sidebars, navigation bars, status bars, and how they divide labor.
- [Sheets and alerts](components/sheets-and-alerts.md) — sheets, alerts, action sheets, popovers: which one, when, and how to dismiss.
- [Lists and tables](components/lists-and-tables.md) — rows, selection, editing, swipe actions, hierarchy, empty states.
- [Text fields](components/text-fields.md) — labels, hints, keyboard types, validation, secure entry, focus order.
- [Controls](components/controls.md) — pickers, toggles, sliders, steppers, segmented controls, and when not to use them.

## Platforms

- [iOS](platforms/ios.md) — one-handed reach, tab bars, safe areas, gestures, Dynamic Type, iPhone Duo.
- [iPadOS](platforms/ipados.md) — size classes, multitasking, pointer and keyboard, Apple Pencil, sidebars.
- [macOS](platforms/macos.md) — menu bar, windows, toolbars, sidebars, keyboard, pointer, settings.
- [Cross-platform](platforms/cross-platform.md) — Apple's vocabulary and conventions translated to Flutter, React Native, Tauri, Electron, and web.

## Craft

- [Anti-generic](craft/anti-generic.md) — the three template looks, how to find a point of view, and how to spend boldness in one place.
- [System rules](craft/system-rules.md) — what keeps a design system whole: the physical model, exact concentric geometry, containers that give geometry, rows that make room, a picture before a sentence, values that exist, and how enforcement is layered.
- [Hierarchy and craft](craft/hierarchy-and-craft.md) — alignment, spacing, type, restraint, and the details that make a screen feel finished.

## Decisions

- [001 System components first](decisions/001-system-components-first.md) — why the system component is the default, and when a custom one earns its place.
- [002 Semantic colors](decisions/002-semantic-colors.md) — why colors are named by role, not by value.
- [003 System type and Dynamic Type](decisions/003-system-type-and-dynamic-type.md) — why the system font is the default, and what custom type must carry.
- [004 Liquid Glass is functional](decisions/004-liquid-glass-is-functional.md) — why glass belongs to the control layer, never the content.
- [005 Familiarity before novelty](decisions/005-familiarity-before-novelty.md) — why platform conventions beat invented interactions.
- [006 Content over chrome](decisions/006-content-over-chrome.md) — why the interface should recede and let content carry the brand.

## Checklists

- [Design review](checklists/design-review.md) — the five lenses and the report format.
- [Accessibility audit](checklists/accessibility-audit.md) — the complete pass, with numbers.
- [Platform conformance](checklists/platform-conformance.md) — iOS, iPadOS, and macOS conventions in one list.
- [SF Symbols audit](checklists/sf-symbols-audit.md) — names, variants, weights, modes, animations, labels, trademarks.

## Raw sources

- [Source notes](raw/sources.md) — the three Apple URLs this wiki started from, retrieval dates, and the authority rule.
- [HIG mirror](raw/index.md) — all 123 mirrored HIG pages, with links to Apple's originals.

## Scripts

| Script | Use |
| --- | --- |
| `scripts/sfsymbols.py` | Search local SF Symbols by name, keyword, category, or availability; inspect a symbol; list categories. |
| `scripts/render_symbol.swift` | Render an SF Symbol to PNG at a chosen size, weight, scale, and color. |
| `scripts/contrast.py` | Compute WCAG contrast for two colors and check the 4.5:1 / 3:1 thresholds. |
| `scripts/pull_hig.py` | Refresh the HIG mirror from Apple's Markdown endpoints. |
