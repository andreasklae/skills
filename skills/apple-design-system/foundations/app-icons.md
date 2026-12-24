---
name: App icons
type: foundation
source: https://developer.apple.com/design/human-interface-guidelines/app-icons
updated: 2026-11-02
---

# App icons

The app icon is the product's face: it appears on the Home Screen, in search, notifications,
Settings, share sheets, and the App Store. It has one job — to be recognizable at a glance and to
feel like it belongs on the platform — and it is the one place where brand can be rich, layered,
and expressive.

## Layers

Modern Apple app icons are **layered**: a background layer plus one or more foreground layers. The
system applies Liquid Glass effects — specular highlights, refraction, translucency — that respond
to the environment and to interaction. Layers give you control over how those effects apply.

- Prefer **clearly defined edges** in foreground layers. Soft, feathered edges fight system
  highlights and shadows.
- **Vary opacity** across foreground layers to create depth. Import fully opaque layers and
  adjust transparency in Icon Composer so you can see how system effects interact.
- Design a background that both stands out and supports the foreground. Solid colors and gradients
  are usually enough; if you import a background image, make it full-bleed and opaque.
- Prefer **vector** layers (SVG, PDF) and outline text. Use PNG for mesh gradients and raster art.

## Formats

| Format | What it gives you |
| --- | --- |
| Layered Icon Composer file | Full control over which elements receive Liquid Glass, and over light/dark/tinted variants |
| Nonlayered bitmap (PNG) | Simpler, but the system has to segment foreground from background; small text and thin lines may not receive glass effects |

Use Icon Composer when you can. It is included with Xcode and available from Apple's developer site.
For tvOS and visionOS, add layers to an image stack in Xcode; Parallax Previewer and Exporter are
available from Apple Design Resources.

## Shape and masking

- iOS, iPadOS, macOS: square layers; the system applies rounded corners that match the platform's
  curvature.
- tvOS: rectangular layers; the system applies rounded corners and parallax.
- visionOS and watchOS: square layers; the system applies a circular mask.
- Provide **unmasked** layers. Pre-masking harms specular highlights and makes edges jagged.
- Keep primary content centered so corner rounding and masking do not crop it. Use Apple's icon
  grids from Apple Design Resources.

### Drawing the shape yourself

When you show an icon outside the system's own mask (a web page, a list of apps, a favicon as a tile):

- *[Judgement, by geometry]* A superellipse `|x|ⁿ + |y|ⁿ = 1` with n = 5 over the whole square is a close match: its
  corner cuts in 13% of half the side, as a 22.4% rounded corner does, but with no point where the curve starts. In
  CSS: `border-radius: 50%; corner-shape: superellipse(2.3)` (the argument is log₂ n), with
  `border-radius: 22.5%` where `corner-shape` is missing.
- No outline: a full-bleed icon has its own edge. A mark on a transparent ground needs a plate, with the mark inset
  so the mask does not touch it. *[Judgement]*
- Start from square, unmasked art. Masking an already rounded picture shows two curves.

## Design

- **Embrace simplicity.** A single concept, a minimal number of shapes, and a simple background
  read best at small sizes and under system effects.
- **Use filled, overlapping shapes.** Solid shapes with transparency and blur create depth;
  thin outlines tend to disappear.
- **Include text only when essential.** Text does not localize or support accessibility, is often
  too small, and dates the icon. A mnemonic letter can work; "Watch" or "New" does not.
- **Prefer illustration to photography.** Photos carry detail that fails at small sizes and across
  appearances. Avoid thin line weights and sharp corners.
- **Do not replicate UI or Apple hardware.** No screenshots, no standard controls, no product
  replicas. Apple hardware is copyrighted and changes over time.
- **Keep the design consistent across platforms.** The same identity should be recognizable on
  iPhone, iPad, Mac, and any other platform you support.

## Visual effects and appearances

- Let the system handle blur, shadows, highlights, bevels, glows, and refraction. Custom effects
  are static and can conflict with system effects.
- Build light, dark, and tinted variants from the light icon. The system may generate variants from
  a bitmap, but a layered file gives you control.
- Group layers when several elements should receive the same effect.
- Test in Icon Composer, in Device Hub, and on a device.

## Anti-patterns

- A screenshot of the app as the icon.
- A thin-line logo that disappears at small sizes.
- Text spelling out the app name or a call to action.
- Apple hardware or a recognizable Apple product in the icon.
- Pre-masked layers with rounded corners baked in.
- A dark variant that is just the light icon inverted.
- Custom drop shadows and glows layered on top of system effects.
- A different icon concept on each platform, so the app looks like several apps.

## Checklist

- [ ] The icon expresses one idea and is recognizable at the smallest size.
- [ ] It is built from a background layer and clearly edged foreground layers.
- [ ] Layers are unmasked and content is centered within the platform grid.
- [ ] It uses filled, overlapping shapes; no thin outlines or tiny detail.
- [ ] Text is absent unless essential and localized.
- [ ] It is an illustration, not a photo or UI replica.
- [ ] No Apple hardware replicas.
- [ ] The system supplies blur, shadows, and highlights; no custom versions.
- [ ] Light, dark, and tinted variants are tested.
- [ ] The identity is consistent across all supported platforms.

## Sources

- [Apple HIG — App icons](https://developer.apple.com/design/human-interface-guidelines/app-icons)
- `https://developer.apple.com/design/human-interface-guidelines/app-icons` › Layer design, Icon formats, Icon shape, Design, Visual effects, Appearances
- [Apple — Icon Composer](https://developer.apple.com/icon-composer/)
- [Apple Design Resources](https://developer.apple.com/design/resources/)

## Related

- [Icons](icons.md)
- [Branding](branding.md)
- [SF Symbols](sf-symbols.md)
