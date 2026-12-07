# Apple Design System

An application wiki of Apple's Human Interface Guidelines, packaged as an agent skill. It is meant
to be read in the middle of work: designing a screen, choosing a component, reviewing a UI, fixing
an accessibility problem, or finding the right SF Symbol.

## What is here

| Path | What it is |
| --- | --- |
| `SKILL.md` | How an agent should use the wiki: modes, quality floor, output formats, SF Symbols |
| `index.md` | Catalog and task routing |
| `foundations/` | Principles, accessibility, color, typography, layout, materials, motion, icons, SF Symbols, writing, dark mode, app icons, branding, inclusion, privacy |
| `patterns/` | Navigation, onboarding, loading, feedback, modality, searching, settings, data entry, notifications |
| `components/` | Buttons, bars, sheets and alerts, lists and tables, text fields, controls |
| `platforms/` | iOS, iPadOS, macOS, cross-platform translation |
| `craft/` | Anti-generic design and hierarchy/craft |
| `decisions/` | Six ADR-style decisions with context and consequences |
| `checklists/` | Design review, accessibility audit, platform conformance, SF Symbols audit |
| `sources.md` | Where the wiki comes from, and why Apple's pages are the authority |
| `scripts/` | SF Symbols lookup, symbol renderer, contrast calculator |

## Install

See the [repository's README](../../README.md#install). By hand, link or copy this folder to
`~/.claude/skills/apple-design-system`.

## SF Symbols

The lookup reads the local SF Symbols library, so it works offline:

```bash
python3 scripts/sfsymbols.py share
python3 scripts/sfsymbols.py --details square.and.arrow.up
python3 scripts/sfsymbols.py --categories
```

Preview a symbol:

```bash
swift scripts/render_symbol.swift square.and.arrow.up /tmp/share.png --size 128 --color systemBlue
```

## Apple's pages

Every curated page links the HIG page it rests on. Apple publishes each as Markdown at
`https://developer.apple.com/design/human-interface-guidelines/<slug>.md`, which is how an agent
reads Apple's own wording when a decision is contested.

## Sources and license

The HIG and SF Symbols belong to Apple Inc. This skill links to them rather than copying them, and
is not affiliated with or endorsed by Apple. See [sources.md](sources.md).
