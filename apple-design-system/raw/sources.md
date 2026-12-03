# Source notes

This wiki began from three Apple Human Interface Guidelines pages:

| Page | URL | Retrieved |
| --- | --- | --- |
| Getting started | https://developer.apple.com/design/human-interface-guidelines/getting-started | 2026-11-02 |
| Design principles | https://developer.apple.com/design/human-interface-guidelines/design-principles | 2026-11-02 |
| Foundations | https://developer.apple.com/design/human-interface-guidelines/foundations | 2026-11-02 |

From there it was expanded to the full HIG:

- [HIG index](https://developer.apple.com/design/human-interface-guidelines/)
- [Apple's Markdown endpoint](https://developer.apple.com/design/human-interface-guidelines/design-principles.md)
  — every page is available as `<slug>.md`; `scripts/pull_hig.py` uses this.

## What is authoritative

The mirror in `apple-hig/` is Apple's text, with images and Apple's footer omitted. The curated
pages — `foundations/`, `patterns/`, `components/`, `platforms/`, `craft/`, `decisions/`,
`checklists/` — are this wiki's synthesis: application rules, numbers, decision tables, and checks.
When a curated page and a mirror page disagree, the mirror wins. Update the curated page and note
the change in `log.md`.

Apple revises the HIG several times a year. Each mirrored page records its source URL and retrieval
date in the first line. Each curated page records `source` and `source_file` in its frontmatter.

## Liquid Glass

Apple does not publish `liquid-glass` as a separate HIG page in this revision; the material is
covered under [Materials](https://developer.apple.com/design/human-interface-guidelines/materials)
(`apple-hig/materials.md`). The curated [Materials](../foundations/materials.md) page is the route.

## SF Symbols

The local symbol metadata is not from the HIG. It comes from the SF Symbols app installed on this
Mac:

- `/Applications/SF Symbols.app/Contents/Resources/Metadata/`
- Fallback: `/System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources/`

`scripts/sfsymbols.py` reads it. The metadata is Apple's; the symbols are licensed for use in app
interfaces, not in app icons, logos, or trademarked uses. See
[Apple's SF Symbols terms](https://developer.apple.com/sf-symbols/).

## Copyright

The guideline text and SF Symbols belong to Apple Inc. This wiki reproduces the HIG for
AI-assisted design work, with a source link on every mirrored page. It is not affiliated with or
endorsed by Apple.
