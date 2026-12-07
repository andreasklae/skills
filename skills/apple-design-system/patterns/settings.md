---
name: Settings
type: pattern
source: https://developer.apple.com/design/human-interface-guidelines/settings
updated: 2026-11-02
---

# Settings

Settings are where people adjust the few things the app cannot decide for them. Every setting is a
question you are asking instead of answering. The best settings screen is a short one with good
defaults.

## The rule

**Choose defaults for the largest number of people.** The app should be enjoyable before anyone
opens Settings. Detect what can be detected; do not ask people to configure performance, appearance,
or input devices the system can identify.

**Minimize the number of settings.** Too many make the app feel less approachable and make the
important ones hard to find. If a setting exists for an edge case, consider whether the edge case
needs a setting at all.

**Respect systemwide settings.** Do not duplicate Dark Mode, text size, Reduce Motion, Reduce
Transparency, scrolling behavior, or authentication methods. People expect the system Settings app
to govern those, and a duplicate implies the system choice may not apply.

**Put settings where people expect them.** On macOS, Settings under the app menu with Command-Comma.
On iOS, in the app or in the system Settings app, following the platform's convention for the kind
of app. In games, Escape is common.

**Only ask for setup information you cannot get elsewhere.** Detect a controller; use the system
appearance; read the locale. Do not make people type what the system already knows.

## What belongs in Settings

| Belongs | Does not belong |
| --- | --- |
| Account and sync choices | Dark Mode / appearance |
| Notification preferences specific to the app | Text size / Dynamic Type |
| Privacy choices and data controls | Reduce Motion / Reduce Transparency |
| Content preferences that change the experience | Basic navigation or primary actions |
| Advanced options for expert workflows | Onboarding or permission education |
| Legal, licenses, version, support | Marketing or news |

## Settings UI

- Group related settings under clear section headers.
- Use the platform's standard controls: toggles for on/off, pickers for choices, sliders for
  ranges, steppers for increments.
- Label by what the setting does; describe the on state and let people infer the off state.
- Add a short explanation only when the label is not enough.
- Link directly to a system setting instead of describing where to find it.
- Search settings when there are many; keep the search results scoped to settings.
- On macOS, use a settings window with a toolbar of panes for a large app; a single pane for a
  small one.

## Anti-patterns

- A "Dark Mode" toggle inside the app.
- A text-size slider that duplicates Dynamic Type.
- Asking people to choose a performance mode on first launch.
- A settings screen with forty toggles and no grouping.
- Settings that require a restart to take effect, with no explanation.
- A setting whose label describes the off state.
- Duplicating notification permissions inside the app after the system prompt.
- Hiding account deletion or privacy controls.

## Checklist

- [ ] Defaults give the best experience before any configuration.
- [ ] The number of settings is minimal and each earns its place.
- [ ] No duplicated system settings: appearance, text size, motion, transparency.
- [ ] Settings are reachable where the platform expects them.
- [ ] Setup information is detected, not asked for.
- [ ] Related settings are grouped with clear headers.
- [ ] Standard controls are used; labels describe the on state.
- [ ] A direct link is provided when sending people to a system setting.
- [ ] Settings search works when the list is long.
- [ ] Privacy, account deletion, and legal information are present and findable.

## Sources

- [Apple HIG — Settings](https://developer.apple.com/design/human-interface-guidelines/settings)
- `https://developer.apple.com/design/human-interface-guidelines/settings` › Best practices, General settings
- [Apple HIG — Preferences](https://developer.apple.com/design/human-interface-guidelines/settings)

## Related

- [Writing](../foundations/writing.md)
- [Dark Mode](../foundations/dark-mode.md)
- [Onboarding](onboarding.md)
- [Platforms: macOS](../platforms/macos.md)
