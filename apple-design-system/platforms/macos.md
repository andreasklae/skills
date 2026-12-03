---
name: macOS
type: platform
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-macos
source_file: raw/apple-hig/designing-for-macos.md
updated: 2026-11-02
---

# macOS

Mac is a precision, multi-window, keyboard-and-pointer environment. People use it for deep work,
often for hours, often with several apps open. The interface can be denser than on a phone, but
density is not permission to be cramped: every command should be reachable, every window should
resize, and the menu bar should tell the truth about what the app can do.

## Device characteristics

- **Display:** large, high-resolution; multiple displays and Sidecar.
- **Ergonomics:** stationary, at a desk or table; touch is for brief, intentional interactions on
  touch-capable Macs, not sustained work.
- **Inputs:** keyboard and pointing device first; trackpad gestures, Siri, Voice Control, game
  controllers, and touch on supported devices.
- **App interactions:** minutes of quick tasks to hours of concentration; frequent app switching.
- **System features:** menu bar, file management, full screen, Dock menus, window management.

## The rules

- **Use the space to show more content in fewer nested levels, with less modality.** Do not make
  people drill through five screens that could be one split view.
- **Let windows resize, hide, show, and move.** Support full screen for distraction-free work.
- **Put every command in the menu bar.** Toolbar items are shortcuts, not the only route. If a
  command exists, it should be discoverable in a menu.
- **Respect standard keyboard shortcuts** and add few custom ones. Command-Comma opens settings.
- **Support high-precision input** for selection and editing.
- **Support trackpad gestures and pointer hover**; provide hover states and tooltips.
- **Allow personalization** where it helps: toolbar customization, window configurations, sidebar
  contents, font and color choices where appropriate.
- **Keep the menu bar and window chrome native.** Do not draw your own title bar, traffic lights, or
  menu bar unless there is no alternative.

## Window anatomy

- Title bar with the window title and the standard traffic-light controls.
- Toolbar below or integrated with the title bar; items are actions on the window's content.
- Sidebar on the leading edge for navigation; it can be hidden and resized.
- Content area with the main view.
- Inspector or panel on the trailing edge when needed.
- Status bar or footer only if it carries real status; do not put critical actions there.

## Menu bar

- App menu: About, Settings (Command-Comma), Services, Hide, Quit.
- File, Edit, View, Window, Help: the standard menus, with the standard items.
- Every custom command belongs in a logical menu, with its keyboard shortcut shown.
- Disable unavailable commands; do not hide them.
- Use the Help menu's search field for discoverability.
- Dock menus can expose a few common actions, but the menu bar is the source of truth.

## Settings

- Settings live under the app menu, in a dedicated window.
- Use a toolbar of panes for a large app; a single pane for a small one.
- Keep settings for infrequently changed options; put frequently used controls in the main window.
- Respect system settings; do not duplicate appearance, text size, or accessibility options.

## Pointer and keyboard

- Provide a hover state for every interactive element.
- Use the standard pointer shapes; change the pointer only when it adds meaning.
- Support click, double-click, secondary click, drag, and spring-loading where appropriate.
- Support Full Keyboard Access, focus rings, and logical tab order.
- Use standard shortcuts: Command-C/V/X/Z, Command-F, Command-N, Command-W, Command-Q.

## Anti-patterns

- A mobile-style single-column layout stretched across a 27-inch display.
- A command that exists only in a toolbar and not in the menu bar.
- A custom title bar or fake traffic lights.
- A window that cannot be resized or has a fixed minimum that is too large.
- Critical information in a bottom bar that disappears when the window is short.
- Settings in a modal sheet instead of the Settings window.
- No hover states, so the pointer gives no feedback.
- A sidebar that cannot be hidden.
- Touch-sized controls with desktop density, or desktop density with touch targets.
- A full-screen-only app that cannot run in a window.

## Checklist

- [ ] The layout uses the space: more content, fewer nested levels, less modality.
- [ ] Windows resize, move, hide, and support full screen.
- [ ] Every command is reachable from the menu bar, with its shortcut.
- [ ] Standard menus and shortcuts are respected.
- [ ] Toolbar items are shortcuts, not the only route.
- [ ] Sidebar can be hidden and resized.
- [ ] Settings use the standard Settings window and Command-Comma.
- [ ] Pointer hover, focus, and context menus work.
- [ ] Keyboard-only use works, with visible focus.
- [ ] Native window chrome and menu bar are preserved.
- [ ] Critical content is not in a bottom bar that a short window clips.
- [ ] Personalization is available where it helps.

## Sources

- [Apple HIG — Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos)
- `raw/apple-hig/designing-for-macos.md` › Discussion, Best practices
- [Apple HIG — The menu bar](https://developer.apple.com/design/human-interface-guidelines/the-menu-bar)
- [Apple HIG — Windows](https://developer.apple.com/design/human-interface-guidelines/windows)
- [Apple HIG — Settings](https://developer.apple.com/design/human-interface-guidelines/settings)

## Related

- [iOS](ios.md)
- [iPadOS](ipados.md)
- [Navigation](../patterns/navigation.md)
- [Bars](../components/bars.md)
