---
name: Cross-platform
type: platform
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
source_file: raw/apple-hig/designing-for-ios.md
updated: 2026-11-02
---

# Cross-platform

Apple's guidelines describe the platform, not a framework. When the app is built with Flutter,
React Native, Tauri, Electron, or web technology, the principles still apply, but the vocabulary
and the mechanics change. Translate the intent; do not copy the surface.

The most common failure is a web or cross-platform app that imitates iOS chrome — a fake tab bar,
a fake navigation bar, a fake sheet — without the behavior and accessibility those components
provide. A real platform component, or a faithful framework equivalent, is better than a drawing
of one.

## What translates

| Apple idea | What it means anywhere |
| --- | --- |
| Purpose, agency, responsibility | The same product principles; they are not platform-specific |
| Hierarchy and progressive disclosure | The same layout logic |
| Accessibility | The same obligations; the APIs differ |
| State coverage | The same default, loading, empty, error, success, disabled states |
| Content over chrome | The same restraint |
| Motion with purpose | The same rule; the implementation differs |
| Writing and tone | The same words |

## What does not translate literally

| Apple-specific | Cross-platform equivalent |
| --- | --- |
| SF Symbols | Material Symbols, Lucide, or a custom set — one consistent family |
| SF Pro / New York | The platform's system font stack, or the brand font with accessibility support |
| Dynamic Type | `textScaler` in Flutter, system font scaling in React Native, browser zoom and rem |
| Semantic system colors | Theme tokens with light/dark/high-contrast variants |
| Liquid Glass | Native vibrancy on desktop; `backdrop-filter` on web; not a static blur image |
| Tab bar | `NavigationBar` / `BottomNavigationBar` in Flutter; `UITabBarController`-style navigation in RN; a real tab bar on iOS |
| Sidebar / split view | `NavigationRail` + detail, `UISplitViewController`, or a responsive two-pane layout |
| Toolbar | App bar or header; native toolbar on desktop |
| Sheet | Modal bottom sheet, dialog, or native sheet |
| Alert | Native alert or dialog; not a custom toast for a destructive decision |
| Safe area | `SafeArea`, `MediaQuery.padding`, CSS `env(safe-area-inset-*)` |
| Menu bar | Native app menu on macOS/Windows; a real menu, not a custom div |

## Flutter

- Use `NavigationBar` (Material 3) or `CupertinoTabBar` on iOS; do not draw a custom tab bar.
- Use `SafeArea` and `MediaQuery` for insets, text scaling, and size classes.
- Respect `textScaler`; test at 200% and at the largest accessibility setting.
- Use `ThemeData` with semantic color roles and a dark theme; do not hard-code colors.
- Prefer `showModalBottomSheet` with `isScrollControlled` and a drag handle for sheets.
- Use `CupertinoPageRoute` or the platform-adaptive page transition on iOS.
- Use `Semantics` labels for icon-only controls; test with TalkBack and VoiceOver.
- Use `Focus` and `Shortcuts` for keyboard support on desktop and iPad.
- Use `LayoutBuilder` and breakpoints, not `MediaQuery.orientation`, for layout.

### Flutter and SF Symbols

Flutter has no SF Symbols API. `CupertinoIcons` is a different icon family: names, weights, and
fill behavior differ, and it does not cover every symbol. Verify each constant in the installed
package; never assume `CupertinoIcons.foo` is the SF Symbol `foo`.

Two honest routes to the exact symbols:

1. **Ship vector assets.** Export the verified symbols from the SF Symbols app as SVG/PDF and
   render them with `Image.asset` or a font asset. Apple's license permits use in an app's
   interface, not in app icons or logos, and only on Apple platforms — do not ship the same
   assets in an Android or web build.
2. **Use a package, with verification.** A community package such as `flutter_sfsymbols` can
   expose the glyphs as `IconData`, but coverage tracks a particular SF Symbols release. Pin the
   version and verify each name against the local library (`scripts/sfsymbols.py`) rather than
   assuming the package is current.
3. **Use a native view for system controls.** The share sheet, document picker, and other system
   UI should be presented by the platform, not reimplemented in Dart.

Always set `Semantics(label:)` on icon-only controls; Flutter icon widgets do not inherit the SF
Symbol's accessibility description.

## React Native

- Use `NavigationBar`/native tab navigation on iOS; do not build a JS tab bar that ignores safe
  areas or accessibility.
- Use `SafeAreaView` or `react-native-safe-area-context`.
- Respect `allowFontScaling` and `maxFontSizeMultiplier`; test large text.
- Use `Platform.select` for platform-specific behavior; do not force iOS patterns on Android.
- Use native modal presentation (`presentationStyle`) where possible.
- Use `accessibilityLabel`, `accessibilityRole`, and `accessible` on custom controls.
- Use `Pressable` with a visible pressed state; do not rely on `TouchableOpacity` alone for
  accessibility.
- Use `KeyboardAvoidingView` and the correct keyboard type.
- Use `AppState`/`Linking` for platform integration.

## Tauri and Electron

- Use the native window chrome, menu bar, and traffic lights on macOS. Do not draw a fake title bar
  unless you also implement drag regions, double-click-to-zoom, and the standard window menu.
- Build a real application menu with every command and its accelerator.
- Use native vibrancy/material APIs where available; CSS `backdrop-filter` is a fallback, not a
  substitute for the system material.
- Support keyboard navigation, focus rings, and standard shortcuts.
- Respect the system appearance and accessibility settings; use `prefers-color-scheme` and
  `prefers-reduced-motion` on the web layer.
- Use native context menus or a faithful web equivalent with keyboard access.
- Test window resizing, multiple windows, and full screen.
- Keep the web layer's focus order and screen-reader semantics intact.

## Web

- Use semantic HTML first: `<button>`, `<a>`, `<input>`, `<label>`, `<dialog>`. A `<div>` with a
  click handler is not a button.
- Provide visible focus states; never remove `outline` without a replacement.
- Respect `prefers-reduced-motion`, `prefers-color-scheme`, and `prefers-contrast`.
- Meet 4.5:1 / 3:1 contrast and 44×44 px touch targets (48 dp on Material).
- Use `env(safe-area-inset-*)` for notched devices.
- Use CSS `backdrop-filter` for translucency, with a solid fallback.
- Use `dialog` or a focus-trapped modal; return focus on close.
- Support keyboard-only use and screen readers; test with VoiceOver and NVDA.
- Do not imitate iOS chrome on a web page; use the web's own conventions.

## The hard parts

- **Text scaling.** Flutter's `textScaler`, React Native's font scaling, and browser zoom all behave
  differently. Test each at large sizes.
- **Safe areas.** Notches, home indicators, and browser chrome all claim space. Use the platform's
  inset API, not magic padding.
- **Navigation.** A cross-platform app that uses one navigation pattern everywhere will feel wrong
  on at least one platform. Decide per platform, and say which convention you chose.
- **Materials.** A CSS blur is not Liquid Glass. If you cannot use the native material, use a solid
  surface with clear hierarchy instead of a fake glass effect.
- **Icons.** Material Symbols and SF Symbols have different weights and optical sizes. Match the
  icon set to the text, not to the platform's marketing.

## Anti-patterns

- A fake iOS tab bar in a web app.
- A fake macOS title bar with no drag region or window menu.
- `outline: none` with no focus replacement.
- Fixed pixel font sizes that ignore browser zoom.
- A custom modal with no focus trap or Escape handling.
- Using `MediaQuery.orientation` instead of available width.
- Hard-coded `#007AFF` to look Apple-like.
- A blur div standing in for a native material.
- One navigation pattern for iOS and Android with no platform adaptation.
- Icon-only buttons with no accessibility label.

## Checklist

- [ ] The product principles are preserved; the platform mechanics are translated.
- [ ] Navigation follows each platform's convention, or the deviation is deliberate and stated.
- [ ] Safe areas and text scaling use the platform APIs.
- [ ] Semantic color tokens replace hard-coded Apple colors.
- [ ] The icon set is consistent and weight-matched.
- [ ] Focus, keyboard, and screen-reader support work.
- [ ] `prefers-reduced-motion` and `prefers-color-scheme` are respected on web.
- [ ] Native window chrome and menus are used on desktop where possible.
- [ ] Materials are native or a deliberate solid fallback, not a fake blur.
- [ ] Touch targets meet 44×44 pt / 48 dp.
- [ ] Large text and narrow widths are tested.

## Sources

- [Apple HIG — Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios)
- [Apple HIG — Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados)
- [Apple HIG — Designing for macOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-macos)
- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)
- [Apple HIG — Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)

## Related

- [iOS](ios.md)
- [iPadOS](ipados.md)
- [macOS](macos.md)
- [Accessibility](../foundations/accessibility.md)
- [Anti-generic](../craft/anti-generic.md)
