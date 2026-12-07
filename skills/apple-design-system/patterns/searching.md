---
name: Searching
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/searching
updated: 2026-11-02
---

# Searching

Search is a navigation shortcut. If people use it often, it deserves a primary position; if it is
buried, it tells people the app expects them to browse. The design job is to make it obvious what
can be searched, what is being searched, and what to do with the results.

## The rule

**Give search a primary position when it matters.** A dedicated tab, or a search field in the
bottom toolbar on iPhone. Do not hide the main search behind a settings screen or a secondary
menu.

**Provide one place to search everything.** People appreciate a single, clearly identified
location for finding anything in the app. Apps with distinct sections can also offer local search
that filters the current view, but local search should complement the global one.

**Show the current scope.** Use placeholder text, a scope bar, or a title to make clear what is
being searched: all content, this mailbox, this folder, this document.

**Help people type less.** Show recent searches before typing and predictive suggestions while
typing. Let people clear their history, and consider privacy before showing it.

**Put the best results first.** Refine results as people type. Categorize when it helps. Offer
filters in the results area, not as a hidden mode.

## Search field behavior

- Start searching as people type when the result set can handle it.
- Keep the field visible while results are shown; people need to edit the query.
- Use a clear button to reset the query.
- Show an empty state that says what to try next, not just "No results".
- If search is unavailable, explain why rather than showing a dead field.
- On macOS and iPadOS, support keyboard focus and the standard search shortcut.

## Results

- Rank by relevance, then by recency or importance as appropriate.
- Group by type or section when the app has several content kinds.
- Show enough context for each result to be recognizable: title, subtitle, thumbnail, match
  highlight.
- Let people act on a result directly where possible; do not force a detail screen for a simple
  action.
- Keep the query and filters visible so people can adjust them.

## Privacy

- Search history can reveal sensitive information. Do not show it where others might see it
  without a way to clear it.
- Do not send queries to a server when on-device search would do.
- If search suggestions come from a server, say so where it matters.

## Systemwide search

- Expose app content to Spotlight where it makes sense, with accurate titles and metadata.
- Support system search shortcuts and deep links.
- Respect the system's privacy and indexing settings.

## Anti-patterns

- Search buried in a "More" tab while browsing is the only alternative.
- A search field with no scope, so people do not know what it covers.
- Results that reset the query when opened.
- "No results" with no suggestion or next step.
- Recent searches shown on a shared screen with no clear option.
- Searching only after pressing Return when live results are feasible.
- Filters hidden in a separate screen, losing the query.
- Search that ignores the current section when local scope is expected.

## Checklist

- [ ] Search has a primary position if it is important to the app.
- [ ] There is one clear place to search everything.
- [ ] The current scope is visible in the field, a scope bar, or a title.
- [ ] Results refine as people type where feasible.
- [ ] Recent searches and suggestions are available and clearable.
- [ ] Results are ranked, grouped, and recognizable.
- [ ] Empty results offer a next step.
- [ ] Filters live with the results and preserve the query.
- [ ] Search history is privacy-safe.
- [ ] Keyboard focus and standard shortcuts work on desktop and iPad.

## Sources

- [Apple HIG — Searching](https://developer.apple.com/design/human-interface-guidelines/searching)
- [Apple HIG — Search fields](https://developer.apple.com/design/human-interface-guidelines/search-fields)
- `https://developer.apple.com/design/human-interface-guidelines/searching` › Best practices, Systemwide search

## Related

- [Navigation](navigation.md)
- [Lists and tables](../components/lists-and-tables.md)
- [Writing](../foundations/writing.md)
- [Feedback](feedback.md)
