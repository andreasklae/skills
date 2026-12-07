---
name: SF Symbols
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/sf-symbols
updated: 2026-11-02
---

# SF Symbols

SF Symbols is Apple's icon library: thousands of symbols drawn to integrate with San Francisco in
every weight and size, organized into layers for rendering modes and animation, and available
through the system on every Apple platform. It is the default icon system for an Apple-style
interface. Draw a custom icon only when the library genuinely lacks the concept.

The local SF Symbols app on this Mac carries the full metadata: **9,524 symbol names**, 3,330
keyword sets, 7,936 category assignments, aliases, and per-symbol availability. Use the lookup
script before typing a name from memory.

## Look it up

```bash
python3 scripts/sfsymbols.py "share"                 # search name, keywords, categories
python3 scripts/sfsymbols.py "trash" --limit 20
python3 scripts/sfsymbols.py --details square.and.arrow.up
python3 scripts/sfsymbols.py --category privacyandsecurity
python3 scripts/sfsymbols.py --categories            # list category keys and labels
python3 scripts/sfsymbols.py "sparkles" --since 2023 # symbols available in 2023 or earlier
python3 scripts/sfsymbols.py --json "person"         # machine-readable output
```

The script reads `/Applications/SF Symbols.app/Contents/Resources/Metadata/` and falls back to
`/System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources/`. It reports the name,
introduction year, categories, search keywords, aliases, and which variants exist (`.fill`,
`.slash`, `.circle`, `.square`, `.rectangle`, `.badge`).

## Rendering modes

A symbol's paths are divided into layers — primary, secondary, tertiary. The rendering mode decides
how color applies to them.

| Mode | What it does | Use it for |
| --- | --- | --- |
| Monochrome | One color on every layer | Toolbars, inline text, simple controls |
| Hierarchical | One color, varied opacity by layer | Depth and emphasis without a second color |
| Palette | Two or more colors, one per layer | Coordinating a symbol with a multi-color surface |
| Multicolor | The symbol's intrinsic colors | Meaningful color, such as a red trash slash or green leaf |

- `automatic` picks the symbol's preferred mode, but check the result. A mode can look fine at one
  size and muddy at another.
- Use system colors so the symbol adapts to appearance, vibrancy, and accessibility settings.
- Gradients (SF Symbols 7 and later) generate a smooth linear gradient from one source color; they
  look best at larger sizes.
- **Variable color** represents a value that changes over time — capacity, strength, progress.
  Apply it to the layers that actually change, not to the whole symbol. Do not use variable color
  to communicate depth; hierarchical mode does that.

## Weights and scales

- Nine weights, from Ultralight to Black, matching San Francisco weights exactly.
- Three scales: small, medium (default), large. Scale adjusts emphasis relative to adjacent text
  without breaking weight matching.
- Match the symbol's weight to the text. Use scale, not weight, when you need the symbol slightly
  larger or smaller than the text's cap height.

```swift
// SwiftUI: weight follows the font; scale adjusts emphasis
Image(systemName: "square.and.arrow.up")
    .font(.body)
    .imageScale(.medium)
```

```swift
// UIKit
let config = UIImage.SymbolConfiguration(pointSize: 17, weight: .regular, scale: .medium)
let image = UIImage(systemName: "square.and.arrow.up", withConfiguration: config)
```

```swift
// AppKit
let config = NSImage.SymbolConfiguration(pointSize: 17, weight: .regular, scale: .medium)
let image = NSImage(systemSymbolName: "square.and.arrow.up", accessibilityDescription: "Share")?
    .withSymbolConfiguration(config)
```

## Design variants

| Variant | Meaning | Where it fits |
| --- | --- | --- |
| Outline | Default, text-like | Toolbars, lists, inline with text |
| Fill | Solid, more emphasis | Tab bars, swipe actions, selected states |
| Slash | Unavailable, muted, forbidden | Disabled actions, "no" states |
| Enclosed (`circle`, `square`, `rectangle`) | Improves legibility at small sizes | Small icons, badges, status |
| Badge | Adds a small status mark | Counts, alerts, presence |

Many symbols combine variants: `heart.fill`, `trash.slash`, `person.crop.circle.fill.badge.checkmark`.
The view often chooses the variant for you — an iOS tab bar prefers fill, a toolbar prefers
outline. Do not force a variant that fights the component.

## Animations

SF Symbols animations work in every rendering mode, weight, and scale, and on custom symbols.

| Animation | What it communicates | Notes |
| --- | --- | --- |
| Appear / Disappear | A symbol entering or leaving | Layer-by-layer |
| Bounce | An action occurred or needs attention | Plays once by default |
| Scale | Selection or emphasis | Persists until changed |
| Pulse | Ongoing activity | Can run until a condition is met |
| Variable color | Progress or level | Cumulative or iterative |
| Replace | A state change | Down-up, up-up, off-up |
| Magic Replace | Related shapes morph | Badges and slashes draw on/off |
| Wiggle | A change or call to action | Directional |
| Breathe | Living, ongoing status | Opacity and size |
| Rotate | Work in progress or real-world motion | Some symbols rotate by layer |
| Draw On / Draw Off | Progress or reinforcement | SF Symbols 7+ |

Rules:

- Animate for feedback, status, or a meaningful state change — not constantly.
- Too many animated symbols overwhelm the interface. One animated element is usually enough.
- Match the animation to the meaning. A bounce is not a progress indicator; a pulse is not a
  success confirmation.
- Respect Reduce Motion; provide a static equivalent.
- Test custom symbols with every animation preset; shapes can behave unexpectedly in motion.

```swift
Image(systemName: "arrow.clockwise")
    .symbolEffect(.rotate, options: .repeat(.continuous))
```

## Custom symbols

Create a custom symbol only when the library has no adequate concept.

1. Export a similar symbol as a template from the SF Symbols app.
2. Modify it in a vector editor, matching the system's detail, optical weight, alignment, position,
   and perspective.
3. Annotate layers as primary, secondary, tertiary; assign rendering-mode behavior.
4. Add negative side margins if a badge or appendix makes the symbol optically off-center.
5. Test every animation preset and both appearances.
6. Provide an accessibility label.

Do not design custom symbols that reproduce common variants, enclosures, or badges; use the
component library in the SF Symbols app. Do not customize symbols the app marks as restricted;
they depict Apple products or features.

## Legal and platform limits

- You may use SF Symbols in your app's interface.
- You may not use SF Symbols — or images that are confusingly similar — in app icons, logos, or
  any trademarked use.
- You may not customize a symbol that SF Symbols marks as representing an Apple product or feature.
- Do not design replicas of Apple hardware.
- Availability varies by OS version. A symbol introduced in 2025 will not render on a 2023 OS.
  Check the introduction year and provide a fallback if you support older systems.

## Accessibility

- Give every meaningful symbol an accessibility label. In SwiftUI:

```swift
Image(systemName: "trash")
    .accessibilityLabel("Delete")
```

- Hide decorative symbols:

```swift
Image(systemName: "sparkles")
    .accessibilityHidden(true)
```

- When a symbol is the only content of a button, the button's label is the accessibility label.
- Do not rely on the symbol name as the label; "xmark.circle" is not "Close".

## Anti-patterns

- Guessing a symbol name and shipping a blank icon when it does not exist.
- Using a custom icon for a concept SF Symbols already covers.
- Mixing symbol weights with text weights on the same line.
- Using `.fill` in a toolbar and outline in a tab bar because it "looks better".
- Multicolor on every symbol, so color stops meaning anything.
- Variable color used for decoration.
- A symbol animation on every row, or on every value change.
- Using an SF Symbol in an app icon or logo.
- A symbol introduced in a newer OS with no fallback.
- An icon-only button with no accessibility label.

## Checklist

- [ ] Every symbol name is verified with `scripts/sfsymbols.py`.
- [ ] The symbol's introduction year is compatible with the deployment target.
- [ ] Weight matches adjacent text; scale is used for emphasis.
- [ ] The variant matches the component (fill for tab bars, outline for toolbars).
- [ ] The rendering mode is deliberate and legible at the actual size.
- [ ] Variable color is used for change, not depth.
- [ ] Animations are rare, purposeful, and respect Reduce Motion.
- [ ] Custom symbols match system detail, weight, alignment, and perspective.
- [ ] No SF Symbols in app icons, logos, or trademarked uses.
- [ ] Every meaningful symbol has an accessibility label; decorative ones are hidden.
- [ ] There is a fallback for symbols unavailable on older OS versions.

## Sources

- [Apple HIG — SF Symbols](https://developer.apple.com/design/human-interface-guidelines/sf-symbols)
- `https://developer.apple.com/design/human-interface-guidelines/sf-symbols` › Rendering modes, Gradients, Variable color, Weights and scales, Design variants, Animations, Custom symbols
- Local metadata: `/Applications/SF Symbols.app/Contents/Resources/Metadata/`
- [Apple — SF Symbols](https://developer.apple.com/sf-symbols/)

## Related

- [Icons](icons.md)
- [Typography](typography.md)
- [Motion](motion.md)
- [Accessibility](accessibility.md)
- [SF Symbols audit](../checklists/sf-symbols-audit.md)
