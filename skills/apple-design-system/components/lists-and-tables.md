---
name: Lists and tables
type: component
source: https://developer.apple.com/design/human-interface-guidelines/lists-and-tables
source_file: raw/apple-hig/lists-and-tables.md
updated: 2026-11-02
---

# Lists and tables

Lists and tables present rows of content. They are the workhorse of Apple interfaces: settings,
mailboxes, files, search results, and almost anything with more than a handful of items. The row
is a contract — one item, one line, one clear action — and most list problems are row problems.

## The rule

**Prefer a list for text.** The row format is easy to scan. If items vary widely in size or you
need a large number of images, use a collection instead.

**Keep row content succinct.** Short text minimizes truncation and keeps rows scannable. If an item
needs a lot of text, show the title in the list and the content in a detail view.

**One row, one item, one action.** A row can navigate, select, or toggle — not all three at once
with no visual distinction. Use the accessory to say which.

**Make selection visible.** A navigation list persistently highlights the selected row. An options
list can highlight briefly and then show a checkmark. Do not leave selection to color alone.

**Let people edit when it makes sense.** Reordering is valuable even when add/remove is not. On
iOS and iPadOS, selection usually requires an explicit edit mode.

## Styles

| Style | Use |
| --- | --- |
| Plain | Long lists, dense content, navigation |
| Grouped | Settings-like content with headers and footers; groups separated by space |
| Inset grouped | Grouped content inside a rounded surface, common on iOS |
| Sidebar | Top-level navigation on iPad/Mac |
| Bordered (macOS) | Large tables; alternating row colors aid tracking |
| Outline (macOS) | Hierarchical data with disclosure triangles |

Choose the style that matches the content and the platform; do not invent a row style that breaks
scannability.

## Row anatomy

- **Leading:** image, icon, avatar, or status indicator.
- **Title:** the primary identifier, one line where possible.
- **Subtitle:** supporting detail, secondary label color.
- **Trailing:** accessory — chevron for navigation, checkmark for selection, info button for more
  information, toggle or control for state.
- **Swipe actions:** destructive and secondary actions revealed by swiping; always provide a
  non-gesture alternative for core actions.

Rows should align on their leading and trailing edges. Mixed row heights are fine when content
demands it, but the rhythm should remain readable.

## Section headers and footers

- Use headers to group related rows. Keep them short and noun-like.
- Use footers for explanation that applies to the group, not for repeated row content.
- In a single-column list without a header, use a label or title so people know the context.
- Do not use a header as a decorative divider; it is a claim about grouping.

## Selection and editing

- Navigation selection persists; option selection can be temporary with a checkmark.
- Provide an edit mode for reordering, multi-select, and deletion where appropriate.
- In edit mode, make the available actions obvious: drag handles, selection circles, Delete.
- Preserve selection when the list updates unless the item is gone.
- Support keyboard selection and navigation on iPadOS and macOS.

## Swipe actions

- Use swipe actions for frequent, row-specific actions: delete, archive, flag, mark read.
- The leading swipe can reveal a primary positive action; the trailing swipe usually reveals
  destructive or secondary actions.
- Destructive swipe actions should require confirmation or offer undo, depending on the stakes.
- Always provide a non-swipe path for the same action; gestures are not discoverable enough to be
  the only route.
- Do not overload a row with five swipe actions; people cannot remember them.

## Empty and loading states

- An empty list is not a blank screen. Say why it is empty and offer the action that fills it.
- A loading list shows a skeleton or placeholder rows, not a spinner floating in empty space.
- An error state appears in the list area, with a retry or an explanation.
- A list that is empty because of a filter should say so and offer to clear the filter.

## macOS tables

- Let people click a column heading to sort; clicking again reverses the sort.
- Let people resize columns.
- Consider alternating row colors for wide tables.
- Use an outline view for hierarchical data, not a flat table with indentation hacks.
- Support keyboard navigation, type-select, and context menus.

## Anti-patterns

- A row that navigates when tapped but also has a toggle with no clear hit separation.
- Truncated titles with no way to see the full text.
- A list with no empty state.
- A swipe-only destructive action with no visible alternative.
- An index that overlaps disclosure indicators.
- A grouped list with no headers, so the groups are invisible.
- Rows of wildly different heights with no hierarchy.
- A table with columns that cannot be resized on Mac.
- Selection indicated only by a faint background tint.
- A list that reloads and loses scroll position.

## Checklist

- [ ] The list style matches the content and platform.
- [ ] Rows are succinct and scannable; long content moves to a detail view.
- [ ] One row has one primary action; the accessory says which.
- [ ] Selection is visible in both navigation and option lists.
- [ ] Editing, reordering, and multi-select are available where useful.
- [ ] Swipe actions are frequent, row-specific, and have a non-gesture alternative.
- [ ] Section headers and footers express real grouping.
- [ ] Empty, loading, error, and filtered states are designed.
- [ ] macOS columns sort and resize; outline views handle hierarchy.
- [ ] Scroll position and selection survive updates where appropriate.
- [ ] Rows remain legible at the largest Dynamic Type size.

## Sources

- [Apple HIG — Lists and tables](https://developer.apple.com/design/human-interface-guidelines/lists-and-tables)
- `raw/apple-hig/lists-and-tables.md` › Best practices, Content, Style, Platform considerations
- [Apple HIG — Collections](https://developer.apple.com/design/human-interface-guidelines/collections)
- [Apple HIG — Outline views](https://developer.apple.com/design/human-interface-guidelines/outline-views)

## Related

- [Navigation](../patterns/navigation.md)
- [Searching](../patterns/searching.md)
- [Data entry](../patterns/data-entry.md)
- [Accessibility](../foundations/accessibility.md)
