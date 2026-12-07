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
  — every page is available as `<slug>.md`, which is the way to read Apple's text from an agent.

## What is authoritative

Apple's pages are the authority. The curated pages — `foundations/`, `patterns/`, `components/`,
`platforms/`, `craft/`, `decisions/`, `checklists/` — are this wiki's synthesis: application rules,
numbers, decision tables, and checks. Each links Apple's page it rests on (`source` in its
frontmatter). When a curated page and Apple's page disagree, Apple wins. Update the curated page
and note the change in `log.md`.

Apple revises the HIG several times a year. The curated pages were written against the HIG as
retrieved on 2026-11-02 (`updated` in each page's frontmatter says when it was last checked).

Until 2026-12-07 this skill kept a verbatim mirror of 123 HIG pages under `raw/apple-hig/`. It was
removed so that the skill restates none of Apple's text; the pages link to Apple instead.

## Liquid Glass

Apple does not publish `liquid-glass` as a separate HIG page in this revision; the material is
covered under [Materials](https://developer.apple.com/design/human-interface-guidelines/materials).
The curated [Materials](foundations/materials.md) page is the route.

## SF Symbols

The local symbol metadata is not from the HIG. It comes from the SF Symbols app installed on the
Mac:

- `/Applications/SF Symbols.app/Contents/Resources/Metadata/`
- Fallback: `/System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources/`

`scripts/sfsymbols.py` reads it there; nothing of it is copied into this skill. The symbols are
licensed for use in app interfaces, not in app icons, logos, or trademarked uses. See
[Apple's SF Symbols terms](https://developer.apple.com/sf-symbols/).

## Copyright

The Human Interface Guidelines and SF Symbols belong to Apple Inc. This skill links to them and is
not affiliated with or endorsed by Apple.
