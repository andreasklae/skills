---
name: iPadOS
type: platform
source: https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados
source_file: raw/apple-hig/designing-for-ipados.md
updated: 2026-11-02
---

# iPadOS

iPad is a large, flexible, multi-input device. It can be a tablet in one hand, a laptop with a
keyboard and trackpad, a drawing canvas with Apple Pencil, and a window in macOS. The design job is
to use the space without assuming a single posture.

## Device characteristics

- **Display:** large, high-resolution; viewed at up to about three feet.
- **Ergonomics:** held, propped, or set on a surface; orientation and viewing distance vary.
- **Inputs:** Multi-Touch, virtual keyboard, attached keyboard, pointing device, Apple Pencil, and
  voice — often combined.
- **App interactions:** quick actions or hours of immersive work; multiple apps on screen;
  drag-and-drop between apps.
- **System features:** multitasking, widgets, drag and drop, external displays, Apple Pencil.

## The rules

- **Elevate content; minimize modal and full-screen transitions.** The large display is for content,
  not chrome.
- **Use viewing distance and input mode to set density.** A tablet held close needs larger targets
  than a Mac-like setup with a pointer.
- **Support multiple input modes**: touch, keyboard, trackpad, Pencil, voice. Do not assume touch is
  the only input.
- **Adapt to size classes, multitasking, orientation, Dark Mode, and Dynamic Type.** The app can be
  full screen, in Split View, in Slide Over, or mirrored to a Mac.
- **Use a sidebar or split view for complex structure.** A tab bar can adapt into a sidebar when
  width allows; on iPadOS 18 and later it can also appear at the top of the window. Let the system
  choose the adapted form, and keep the same destinations when it changes.
- **Support pointer hover and keyboard shortcuts** where they help; keep touch targets comfortable.
- **Let people resize and rearrange** where the platform allows it.
- **Use Apple Pencil for precision and expression**, not as a mouse substitute.

## Multitasking

- Test full screen, Split View (half, third, two-thirds), Slide Over, and Stage Manager.
- Keep functionality constant; change how much is visible.
- Do not assume a minimum width or a fixed aspect ratio.
- Keep the primary action reachable in every configuration.
- Handle the transition between compact and regular widths without losing state.

## Pointing and keyboard

- Provide hover states for interactive elements.
- Use standard keyboard shortcuts; support Command-key navigation.
- Make focus visible and logical.
- Let people use the keyboard alone for core tasks.
- Support context menus (secondary click / long press) for row and item actions.

## Apple Pencil

- Support precision selection, drawing, annotation, and handwriting where relevant.
- Use the system's PencilKit tools rather than building a drawing engine from scratch.
- Provide a non-Pencil path for every Pencil action.
- Respect palm rejection and Scribble where the system provides it.

## Anti-patterns

- A stretched iPhone layout with huge empty margins.
- A modal for content that could live in a split view.
- A fixed width that breaks in Split View.
- Ignoring keyboard and pointer input.
- Touch targets sized for a phone but spaced for a desktop.
- A sidebar with no way to hide it.
- A full-screen-only experience that cannot run in a window.
- Assuming the app is always in landscape or always full screen.

## Checklist

- [ ] The layout keys off size classes, not device or orientation.
- [ ] Full screen, Split View, Slide Over, and Stage Manager are tested.
- [ ] Content is elevated; modality is minimized.
- [ ] Touch, keyboard, trackpad, Pencil, and voice are supported where relevant.
- [ ] Pointer hover, focus, and keyboard shortcuts work.
- [ ] Sidebar or split view handles complex structure; it can be hidden.
- [ ] Drag-and-drop works within and between apps where relevant.
- [ ] Dynamic Type, Dark Mode, and Increase Contrast are tested.
- [ ] The app can run in a resized window without breaking.
- [ ] Apple Pencil actions have a non-Pencil alternative.

## Sources

- [Apple HIG — Designing for iPadOS](https://developer.apple.com/design/human-interface-guidelines/designing-for-ipados)
- `raw/apple-hig/designing-for-ipados.md` › Discussion, Best practices
- [Apple HIG — Multitasking](https://developer.apple.com/design/human-interface-guidelines/multitasking)
- [Apple HIG — Pointing devices](https://developer.apple.com/design/human-interface-guidelines/pointing-devices)
- [Apple HIG — Apple Pencil and Scribble](https://developer.apple.com/design/human-interface-guidelines/apple-pencil-and-scribble)

## Related

- [iOS](ios.md)
- [macOS](macos.md)
- [Navigation](../patterns/navigation.md)
- [Layout](../foundations/layout.md)
