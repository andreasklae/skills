---
name: Navigation
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/tab-bars
updated: 2026-11-02
---

# Navigation

Navigation answers three questions at every moment: where am I, where can I go, and how do I get
back. On Apple platforms the answer is built from a small set of system components — tab bars,
sidebars, split views, navigation bars, and toolbars — used in the places people expect.

## The rule

**Use the platform's navigation model.** On iPhone, a tab bar for top-level sections and a
navigation bar for the current hierarchy. On iPad, a tab bar that can adapt into a sidebar, or a
split view for master-detail. On Mac, a sidebar plus a toolbar and the menu bar. Do not invent a
bottom bar that acts like a toolbar or a custom header that replaces the navigation bar.

**Tabs navigate; toolbars act.** A tab bar switches between sections of the app. A toolbar holds
actions on the current view. Mixing the two breaks the promise each component makes.

**Keep the current location visible.** Do not hide the tab bar when people navigate. Do not let a
custom header become the only sign of where someone is. Persistent location is how people build a
mental model.

**Keep every section reachable.** A tab bar with overflow pushes content into a More tab that
people struggle to notice. Prefer fewer top-level sections, or a sidebar when the structure is
genuinely complex.

## Choosing the structure

| Structure | Use it when | Platform |
| --- | --- | --- |
| Tab bar | A few top-level, frequently used sections | iPhone, iPad, tvOS |
| Tab bar that adapts to sidebar | Same sections, but a tablet or desktop needs more room | iPadOS, macOS |
| Sidebar + detail | Many top-level areas, or a deep hierarchy with a content list | iPadOS, macOS |
| Split view | Master-detail, where the list and detail should be visible together | iPadOS, macOS |
| Navigation stack | Drill-down within a section | iOS, iPadOS |
| Menu bar | Every command in the app | macOS |
| Toolbar | Actions on the current view | All platforms |

## Tab bars

- Use a tab bar for navigation, not actions.
- Keep it visible while people move between sections. A modal may cover it temporarily.
- Use as few tabs as the structure allows. Fewer tabs are easier to navigate.
- Avoid overflow. If horizontal space forces a More tab, rethink the structure.
- Do not disable or hide tab bar buttons when their content is unavailable. Explain the empty
  state instead.
- Include labels. Use single words where possible.
- Use SF Symbols for tab icons; prefer the fill variant, which the tab bar expects.
- Reserve badges for critical information. A badge on every tab means nothing.
- Do not apply a similar color to tab labels and colorful content behind the bar.

## Titles

- A title says where people are. Name the view, never the app, and aim for under 15 characters so the controls
  beside it have room. *[HIG, toolbars]*
- On iPhone and iPad a large title orients people at the top of a view and becomes a standard title as they
  scroll. *[HIG, toolbars]*
- Apple gives a large title's size and line height ([typography](../foundations/typography.md)), not its margins.
  *[Judgement]* Give it no padding of its own: put it on the same leading edge as the content under it, let the
  line height be its row, and leave less space below it than between groups, so it reads as that content's title.
- *[Judgement]* When a name does not fit, shrink the controls beside it first, then wrap it to a second line.
  Cut it last.

## Toolbars

- Choose items deliberately. Every item competes for attention and space.
- Define what moves into the overflow menu as the toolbar narrows. Do not add an overflow menu
  manually; the system provides one on macOS and iPadOS.
- Put less important actions in a More menu, and only when needed.
- Prefer standard components; their corner radii are concentric with the bar.
- Reduce custom toolbar backgrounds and tinted controls. Let the content layer inform the bar's
  appearance; use a scroll edge effect when separation is needed.
- On iPadOS and macOS, consider toolbar customization for apps with many actions.

## Sidebars

- Show no more than two levels of hierarchy. For deeper data, add a content list between the
  sidebar and the detail view.
- Use succinct, descriptive labels for groups.
- Let people hide and show the sidebar with the platform's standard interaction (edge swipe on
  iPad, a button or View menu command on Mac). Do not hide it by default.
- Use SF Symbols or custom symbols, not bitmap icons.
- Sidebar icons normally use the app accent color. On macOS, people can change the system accent;
  fixed colors are only for meaning.
- Extend rich content beneath the sidebar; use a background extension effect rather than stopping
  the content at the sidebar edge.

## Search

- If search is important, give it a primary position: a dedicated tab, or a field in the bottom
  toolbar on iPhone.
- Provide one clearly identified place to search everything. Local search can filter the current
  view, but it should not replace global search.
- Show the current scope with placeholder text, a scope bar, or a title.
- Offer recent searches and predictive suggestions; let people clear history.
- Start searching as people type when possible; refine results continuously.
- Put the most relevant results first; consider categories and filters.

## iPhone Duo and foldables

Apple's iPhone Duo guidance applies the same principles to a device that opens, closes, and can
run in Split View:

- Build from size classes, not fixed widths.
- Keep the same functions on both displays; change how much is visible, not what exists.
- Leave toolbars and tab bars in the system's default placement so the system can adapt them.
- Keep essential content clear of cameras and the fold.
- Custom bars and dialogs drawn outside the system components will not adapt automatically.

## Anti-patterns

- A custom bottom bar that looks like a tab bar but performs actions.
- Hiding the tab bar on navigation.
- Six tabs and a More tab.
- A sidebar with four levels of hierarchy.
- Critical actions in a toolbar that overflows on a narrow window.
- Search buried in a settings screen.
- A back button that does not go back.
- A modal that looks like a navigation destination.
- Different navigation patterns on iPhone and iPad with no conceptual continuity.

## Checklist

- [ ] The navigation model matches the platform and the information structure.
- [ ] Tab bars navigate; toolbars act; the two are not mixed.
- [ ] The current location is always visible.
- [ ] Every section is reachable without overflow where possible.
- [ ] Tabs have labels and SF Symbols; fill variants are used.
- [ ] Badges are reserved for critical information.
- [ ] Toolbars are deliberate; overflow is defined, not accidental.
- [ ] Sidebars have at most two levels and can be hidden.
- [ ] Search has a primary position, a clear scope, and suggestions.
- [ ] Size classes, multitasking, and iPhone Duo are handled.
- [ ] Back behavior is consistent and predictable.
- [ ] Modal views are visually distinct from navigation destinations.

## Sources

- [Apple HIG — Tab bars](https://developer.apple.com/design/human-interface-guidelines/tab-bars)
- [Apple HIG — Toolbars](https://developer.apple.com/design/human-interface-guidelines/toolbars)
- [Apple HIG — Sidebars](https://developer.apple.com/design/human-interface-guidelines/sidebars)
- [Apple HIG — Split views](https://developer.apple.com/design/human-interface-guidelines/split-views)
- [Apple HIG — Searching](https://developer.apple.com/design/human-interface-guidelines/searching)
- [Apple HIG — Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)

## Related

- [Bars](../components/bars.md)
- [Sheets and alerts](../components/sheets-and-alerts.md)
- [Platforms: iOS](../platforms/ios.md), [iPadOS](../platforms/ipados.md), [macOS](../platforms/macos.md)
- [Layout](../foundations/layout.md)
