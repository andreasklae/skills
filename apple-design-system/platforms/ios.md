---
name: iOS
type: platform
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-ios
source_file: raw/apple-hig/designing-for-ios.md
updated: 2026-11-02
---

# iOS

iPhone is a personal, one-handed, always-with-you device. People use it in short bursts and long
sessions, in bright sun and in bed, while walking and while driving (as a passenger, hopefully). The
interface has to be reachable, legible, and interruptible.

## Device characteristics

- **Display:** medium-size, high-resolution, often viewed at one or two feet.
- **Ergonomics:** held in one or both hands; orientation changes; the thumb reaches the middle and
  bottom of the screen more easily than the top.
- **Inputs:** Multi-Touch, virtual keyboards, voice, gyroscope, accelerometer, and sometimes
  spatial interactions.
- **App interactions:** bursts of a minute or two, or long sessions; frequent app switching.
- **System features:** widgets, Home Screen quick actions, Spotlight, Shortcuts, activity views.

## The rules

- **Limit onscreen controls; make secondary detail discoverable.** The small screen rewards focus.
- **Put important controls in the middle or bottom**, within one-handed reach. Top corners are for
  titles and rare actions.
- **Let people swipe to go back and swipe on list rows** for common actions, and always provide a
  visible alternative.
- **Respect safe areas.** The Dynamic Island, camera housing, rounded corners, status bar, tab bar,
  and home indicator all claim space.
- **Adapt to appearance changes**: orientation, Dark Mode, Dynamic Type, Increase Contrast.
- **Use platform capabilities with permission**: payments, biometrics, location, contacts,
  calendars. Do not ask people to type what the system can provide.
- **Keep the tab bar visible** while navigating; use it for navigation, not actions.
- **Use sheets for focused tasks**, with a visible way out and swipe-to-dismiss.
- **Put search where it matters**: a dedicated tab or a bottom toolbar field.
- **Support the largest Dynamic Type size** without clipping or losing hierarchy.

## iPhone Duo

iPhone Duo adds a second display and a fold. The principles do not change; the layout must:

- Build from size classes, not fixed widths.
- Keep the same functions on both displays; change how much is visible, not what exists.
- Leave tab bars and toolbars in the system's default placement so the system can adapt them.
- Keep essential content clear of cameras and the fold.
- Test the outer display, the inner display, a partial fold, and Split View.
- Custom bars and dialogs drawn outside system components will not adapt automatically.

## Anti-patterns

- A desktop-style dense layout on a phone.
- Critical actions in the top corners, out of thumb reach.
- A custom bottom bar that mixes navigation and actions.
- Content under the Dynamic Island or home indicator.
- A sheet with no visible dismissal.
- Fixed font sizes; no Dynamic Type.
- A permission prompt on launch with no context.
- A tab bar hidden while navigating.
- A five-column table on a phone.
- Ignoring landscape because "it's a portrait app".

## Checklist

- [ ] Important controls sit in the middle or bottom, within reach.
- [ ] The tab bar is visible and used for navigation.
- [ ] Toolbars hold actions on the current view.
- [ ] Safe areas and the Dynamic Island are respected.
- [ ] Dynamic Type works at the largest size.
- [ ] Dark Mode and Increase Contrast are tested.
- [ ] Swipe-back and swipe actions have visible alternatives.
- [ ] Search has a primary position if it matters.
- [ ] Permissions are requested in context.
- [ ] iPhone Duo's displays, fold, and Split View are tested if supported.
- [ ] The app restores its previous state on relaunch.

## Sources

- [Apple HIG — Designing for iOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ios)
- [Apple HIG — Designing for iPhone Duo](https://developer.apple.com/design/human-interface-guidelines/designing-for-iphone-duo)
- `raw/apple-hig/designing-for-ios.md` › Discussion, Best practices
- [Apple HIG — Layout](https://developer.apple.com/design/human-interface-guidelines/layout)

## Related

- [iPadOS](ipados.md)
- [macOS](macos.md)
- [Navigation](../patterns/navigation.md)
- [Bars](../components/bars.md)
- [Accessibility](../foundations/accessibility.md)
