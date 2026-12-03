#!/usr/bin/env swift
//
// render_symbol.swift
//
// Render an SF Symbol to PNG or PDF for previews, design comps, and documentation.
// This is a preview tool, not a production asset pipeline: SF Symbols are licensed
// for use in app interfaces, not as standalone trademarks or app icons.
//
// Usage:
//   swift scripts/render_symbol.swift square.and.arrow.up /tmp/share.png
//   swift scripts/render_symbol.swift gear /tmp/gear.png --size 128 --weight semibold
//   swift scripts/render_symbol.swift heart.fill /tmp/heart.pdf --format pdf --color "#FF3B30"
//   swift scripts/render_symbol.swift person.crop.circle /tmp/person.png --background "#F2F2F7"
//
// Options:
//   --size N        point size (default 256)
//   --weight W      ultralight | thin | light | regular | medium | semibold | bold | heavy | black
//   --scale S       small | medium | large (default medium)
//   --color C       systemBlue, systemRed, labelColor, or #RRGGBB / #RRGGBBAA (default labelColor)
//   --background C  optional background color; default transparent
//   --format F      png | pdf (default png)
//

import AppKit
import Foundation

struct Options {
    var name = ""
    var output = ""
    var size: CGFloat = 256
    var weight: NSFont.Weight = .regular
    var scale: NSImage.SymbolScale = .medium
    var color = NSColor.labelColor
    var background: NSColor? = nil
    var format = "png"
}

func fail(_ message: String) -> Never {
    FileHandle.standardError.write((message + "\n").data(using: .utf8)!)
    exit(1)
}

func color(named value: String) -> NSColor? {
    let systems: [String: NSColor] = [
        "labelColor": .labelColor,
        "secondaryLabelColor": .secondaryLabelColor,
        "tertiaryLabelColor": .tertiaryLabelColor,
        "systemBlue": .systemBlue,
        "systemGreen": .systemGreen,
        "systemRed": .systemRed,
        "systemOrange": .systemOrange,
        "systemYellow": .systemYellow,
        "systemPink": .systemPink,
        "systemPurple": .systemPurple,
        "systemTeal": .systemTeal,
        "systemIndigo": .systemIndigo,
        "systemGray": .systemGray,
        "systemBrown": .systemBrown,
        "systemMint": .systemMint,
        "systemCyan": .systemCyan,
        "black": .black,
        "white": .white,
        "clear": .clear,
    ]
    if let named = systems[value] { return named }

    var hex = value.trimmingCharacters(in: .whitespacesAndNewlines)
    if hex.hasPrefix("#") { hex.removeFirst() }
    if hex.count == 3 { hex = hex.map { "\($0)\($0)" }.joined() }
    guard hex.count == 6 || hex.count == 8, let number = UInt64(hex, radix: 16) else {
        return nil
    }
    let r, g, b, a: CGFloat
    if hex.count == 6 {
        r = CGFloat((number >> 16) & 0xFF) / 255
        g = CGFloat((number >> 8) & 0xFF) / 255
        b = CGFloat(number & 0xFF) / 255
        a = 1
    } else {
        r = CGFloat((number >> 24) & 0xFF) / 255
        g = CGFloat((number >> 16) & 0xFF) / 255
        b = CGFloat((number >> 8) & 0xFF) / 255
        a = CGFloat(number & 0xFF) / 255
    }
    return NSColor(srgbRed: r, green: g, blue: b, alpha: a)
}

func parse(_ arguments: [String]) -> Options {
    var options = Options()
    var positionals: [String] = []
    var index = 1
    while index < arguments.count {
        let arg = arguments[index]
        switch arg {
        case "--size":
            index += 1
            guard index < arguments.count, let value = Double(arguments[index]) else { fail("--size needs a number") }
            options.size = CGFloat(value)
        case "--weight":
            index += 1
            guard index < arguments.count else { fail("--weight needs a value") }
            let weights: [String: NSFont.Weight] = [
                "ultralight": .ultraLight, "thin": .thin, "light": .light,
                "regular": .regular, "medium": .medium, "semibold": .semibold,
                "bold": .bold, "heavy": .heavy, "black": .black,
            ]
            guard let weight = weights[arguments[index].lowercased()] else { fail("unknown weight") }
            options.weight = weight
        case "--scale":
            index += 1
            guard index < arguments.count else { fail("--scale needs a value") }
            switch arguments[index].lowercased() {
            case "small": options.scale = .small
            case "medium": options.scale = .medium
            case "large": options.scale = .large
            default: fail("unknown scale")
            }
        case "--color":
            index += 1
            guard index < arguments.count, let value = color(named: arguments[index]) else { fail("unknown color") }
            options.color = value
        case "--background":
            index += 1
            guard index < arguments.count, let value = color(named: arguments[index]) else { fail("unknown background color") }
            options.background = value
        case "--format":
            index += 1
            guard index < arguments.count else { fail("--format needs a value") }
            let value = arguments[index].lowercased()
            guard value == "png" || value == "pdf" else { fail("format must be png or pdf") }
            options.format = value
        case "--help", "-h":
            print("usage: render_symbol.swift <symbol-name> <output> [--size N] [--weight W] [--scale S] [--color C] [--background C] [--format png|pdf]")
            exit(0)
        default:
            positionals.append(arg)
        }
        index += 1
    }
    guard positionals.count == 2 else {
        fail("usage: render_symbol.swift <symbol-name> <output> [options]")
    }
    options.name = positionals[0]
    options.output = positionals[1]
    return options
}

let options = parse(CommandLine.arguments)

let configuration = NSImage.SymbolConfiguration(pointSize: options.size, weight: options.weight, scale: options.scale)
    .applying(NSImage.SymbolConfiguration(paletteColors: [options.color]))

guard let symbol = NSImage(systemSymbolName: options.name, accessibilityDescription: options.name)?
    .withSymbolConfiguration(configuration) else {
    fail("Symbol not found: \(options.name)\nRun scripts/sfsymbols.py \"<query>\" to find a valid name.")
}

let outputURL = URL(fileURLWithPath: options.output)
let imageSize = symbol.size

if options.format == "pdf" {
    var mediaBox = CGRect(origin: .zero, size: imageSize)
    guard let consumer = CGDataConsumer(url: outputURL as CFURL),
          let context = CGContext(consumer: consumer, mediaBox: &mediaBox, nil) else {
        fail("Could not create PDF at \(options.output)")
    }
    context.beginPDFPage(nil)
    if let background = options.background {
        context.setFillColor(background.cgColor)
        context.fill(mediaBox)
    }
    let graphics = NSGraphicsContext(cgContext: context, flipped: false)
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = graphics
    symbol.draw(in: CGRect(origin: .zero, size: imageSize))
    NSGraphicsContext.restoreGraphicsState()
    context.endPDFPage()
    context.closePDF()
} else {
    let scale: CGFloat = 2
    guard let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: Int(imageSize.width * scale),
        pixelsHigh: Int(imageSize.height * scale),
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    ) else {
        fail("Could not create bitmap")
    }
    rep.size = imageSize
    guard let graphics = NSGraphicsContext(bitmapImageRep: rep) else {
        fail("Could not create graphics context")
    }
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = graphics
    if let background = options.background {
        background.setFill()
        NSRect(origin: .zero, size: imageSize).fill()
    }
    symbol.draw(in: NSRect(origin: .zero, size: imageSize))
    NSGraphicsContext.restoreGraphicsState()
    guard let data = rep.representation(using: .png, properties: [:]) else {
        fail("Could not encode PNG")
    }
    do {
        try data.write(to: outputURL)
    } catch {
        fail("Could not write \(options.output): \(error)")
    }
}

print("wrote \(options.output) (\(Int(imageSize.width))×\(Int(imageSize.height)) pt)")
