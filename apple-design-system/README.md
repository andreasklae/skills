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
| `raw/apple-hig/` | 123 HIG pages mirrored from Apple's Markdown endpoints |
| `scripts/` | SF Symbols lookup, symbol renderer, contrast calculator, HIG refresh |

## Install

Betty discovers skills in `~/.claudex/skills/`. This folder is already there. For Claude Code,
symlink or copy it to `~/.claude/skills/apple-design-system`:

```bash
ln -s ~/.claudex/skills/apple-design-system ~/.claude/skills/apple-design-system
```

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

## Refresh the HIG mirror

```bash
python3 scripts/pull_hig.py
```

Apple publishes Markdown at `https://developer.apple.com/design/human-interface-guidelines/<slug>.md`.
The script fetches every slug in `scripts/hig-slugs.txt`, removes images and Apple's footer, and
regenerates `raw/index.md`.

## Sources and license

The HIG text and SF Symbols belong to Apple Inc. The mirror is reproduced for AI-assisted design
work, with a source link on every page. This project is not affiliated with or endorsed by Apple.
