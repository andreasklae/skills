# Wiki log

## 2026-11-02 | bootstrap | Apple Design System wiki initialized

- Source: Apple Human Interface Guidelines — getting-started, design-principles, foundations (plus 123 HIG pages mirrored locally)
- Summary: Built an application-focused wiki from Apple's HIG, with foundations, patterns, components, platforms, craft notes, decisions, checklists, and local SF Symbols tooling.
- Touched: `SKILL.md`, `index.md`, `foundations/`, `patterns/`, `components/`, `platforms/`, `craft/`, `decisions/`, `checklists/`, `raw/`, `scripts/`

## 2026-11-02 | ingest | Design principles reintroduced June 2026

- Source: [Apple HIG — Design principles](https://developer.apple.com/design/human-interface-guidelines/design-principles)
- Summary: Captured the eight principles Apple reintroduced on June 8, 2026 (purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight) and turned each into a decision filter with application questions.
- Touched: `foundations/principles.md`

## 2026-11-02 | ingest | SF Symbols metadata from the local app

- Source: `/Applications/SF Symbols.app/Contents/Resources/Metadata/` (fallback: `CoreGlyphs.bundle`)
- Summary: Added a lookup script over 9,524 symbol names, 3,330 keyword sets, 7,936 category assignments, aliases, and availability years; added a Swift renderer for previews.
- Touched: `foundations/sf-symbols.md`, `scripts/sfsymbols.py`, `scripts/render_symbol.swift`

## 2026-11-02 | lint | Evaluation refinements

- Summary: After the first eval round (with-skill 100% vs baseline 78.8%), added explicit macOS no-Dynamic-Type guidance, a Flutter SF Symbols translation section, and iPadOS tab-bar adaptation notes.
- Touched: `foundations/typography.md`, `platforms/cross-platform.md`, `components/bars.md`, `platforms/ipados.md`
- Evidence: `foundations/typography.md` now cites `raw/apple-hig/typography.md` › macOS; `platforms/cross-platform.md` distinguishes CupertinoIcons from SF Symbols and gives the vector-asset/package/native-view routes; `components/bars.md` and `platforms/ipados.md` describe the iPadOS top tab bar and sidebar adaptation.

## 2026-11-09 | ingest | System rules from Claudex's design system

- Source: Claudex's design language and its stage-E work (brain/wiki/concepts/design-language.md, postmortem 2026-11-09-interface-faults-found-one-at-a-time.md in the Claudex repo)
- Summary: New `craft/system-rules.md`: rules for keeping a whole app consistent (focus/tension/release, superseded animations, exact concentric radii, one interval, the container gives geometry, rounder radii, rows that make room by measurement, an icon for every action, a picture before a sentence, every value exists, colour from data, the five layers of enforcement, test crowded and narrow). Each marked [HIG] or [judgement]. Linked from SKILL.md, index.md and the design-review checklist.
- Touched: `craft/system-rules.md`, `SKILL.md`, `index.md`, `checklists/design-review.md`

## 2026-12-04 — Circular corner clearance

Added the 45° clearance calculation for rectangular content to craft/system-rules.md, with its domain, optical adjustment guidance, and a distinction between geometry and Apple guidance.

## 2026-12-07 | update | Links to Apple instead of a mirror

- Summary: Removed the verbatim mirror of 123 HIG pages (`raw/apple-hig/`, `raw/index.md`) and its refresh script (`scripts/pull_hig.py`, `scripts/hig-slugs.txt`), so the skill restates none of Apple's text and stands alone in a public repository. Every citation of a mirrored page now links Apple's URL (61 distinct pages, each checked to answer at `<url>.md`); `source_file` in frontmatter is gone, `source` is Apple's URL. `raw/sources.md` moved to `sources.md`. Older entries above still name `raw/` paths: they say what was true then.
- Touched: `SKILL.md`, `index.md`, `README.md`, `sources.md`, every curated page that cited the mirror

## 2026-12-16 | update | Nothing square cuts a shadow

- Source: Betty's postmortem `2026-12-16-a-shadow-clipped-square` (three occurrences: the desktop browser's
  switch, 2026-11-24; the Quick window's edge, 2026-12; the phone composer's collapse clip, 2026-12-16).
- Summary: New rule in `craft/system-rules.md` § Geometry: a rounded shape's shadow is cut square by any clip or
  edge at its bounding box; clip to the shape, leave room outside the shadow's reach, or drop the shadow; a
  hiding clip applies only while it hides; check in light appearance. A matching line in the design-review
  checklist's craft lens.
- Touched: `craft/system-rules.md`, `checklists/design-review.md`


## 2026-12-24 | update | macOS text styles, titles, and the icon shape

- Source: Apple's typography, toolbars, app icons and layout pages, read 2026-12-24 at their `.md` addresses; Betty's sidebar title and project tiles.
- Summary: The whole macOS text style table (only four sizes were given). New § Titles in navigation: length, what to name, large titles, and how to space one, which Apple does not say. App icons: how to draw the shape outside the system's mask. What is not Apple's is marked as judgement.
- Touched: `foundations/typography.md`, `patterns/navigation.md`, `foundations/app-icons.md`
