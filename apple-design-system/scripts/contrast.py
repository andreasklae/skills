#!/usr/bin/env python3
"""WCAG contrast calculator for Apple-platform color checks.

Apple's Accessibility guidance uses WCAG Level AA: 4.5:1 for text up to 17 pt,
3:1 for 18 pt or larger, and 3:1 for bold text at any size. This script computes
the ratio and tells you which threshold applies.

Usage:
    python3 scripts/contrast.py "#777777" "#FFFFFF"
    python3 scripts/contrast.py "#777777" "#FFFFFF" --size 18
    python3 scripts/contrast.py "#777777" "#FFFFFF" --bold
    python3 scripts/contrast.py "#777777" "#FFFFFF" --json

Colors may be #RGB, #RGBA, #RRGGBB, or #RRGGBBAA. Alpha is composited over the
background color. No third-party dependencies.
"""

from __future__ import annotations

import argparse
import json
import sys

NAMED = {
    "black": "#000000",
    "white": "#FFFFFF",
    "red": "#FF0000",
    "green": "#008000",
    "blue": "#0000FF",
    "gray": "#808080",
    "grey": "#808080",
}


def parse_color(value: str) -> tuple[float, float, float, float]:
    value = NAMED.get(value.lower(), value).strip()
    if value.startswith("#"):
        value = value[1:]
    if len(value) == 3:
        value = "".join(ch * 2 for ch in value)
    if len(value) == 4:
        value = "".join(ch * 2 for ch in value)
    if len(value) not in (6, 8):
        raise ValueError(f"expected #RGB, #RGBA, #RRGGBB, or #RRGGBBAA, got {value!r}")
    try:
        channels = [int(value[i : i + 2], 16) / 255.0 for i in range(0, len(value), 2)]
    except ValueError as exc:
        raise ValueError(f"invalid hex color: {value!r}") from exc
    if len(channels) == 3:
        channels.append(1.0)
    return tuple(channels)  # type: ignore[return-value]


def composite(fg: tuple[float, float, float, float], bg: tuple[float, float, float, float]) -> tuple[float, float, float]:
    a = fg[3]
    if a >= 1.0:
        return fg[0], fg[1], fg[2]
    return (
        fg[0] * a + bg[0] * (1 - a),
        fg[1] * a + bg[1] * (1 - a),
        fg[2] * a + bg[2] * (1 - a),
    )


def linear(channel: float) -> float:
    return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4


def luminance(rgb: tuple[float, float, float]) -> float:
    r, g, b = (linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(fg: str, bg: str) -> float:
    fg_color = parse_color(fg)
    bg_color = parse_color(bg)
    fg_rgb = composite(fg_color, bg_color)
    bg_rgb = composite(bg_color, (0.0, 0.0, 0.0, 1.0))
    l1, l2 = luminance(fg_rgb), luminance(bg_rgb)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute WCAG contrast and check Apple's thresholds.")
    parser.add_argument("foreground", help="foreground color, e.g. #595959")
    parser.add_argument("background", help="background color, e.g. #FFFFFF")
    parser.add_argument("--size", type=float, default=17, help="text size in points (default 17)")
    parser.add_argument("--bold", action="store_true", help="treat the text as bold")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    try:
        ratio = contrast(args.foreground, args.background)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    large = args.size >= 18 or args.bold
    required = 3.0 if large else 4.5
    passed = ratio >= required
    verdict = "PASS" if passed else "FAIL"
    label = "large/bold" if large else "normal"

    if args.json:
        print(json.dumps({
            "foreground": args.foreground,
            "background": args.background,
            "ratio": round(ratio, 2),
            "size_pt": args.size,
            "bold": args.bold,
            "threshold": required,
            "threshold_class": label,
            "pass": passed,
        }, indent=2))
    else:
        print(f"{args.foreground} on {args.background}: {ratio:.2f}:1")
        print(f"  {label} text ({args.size:g} pt{', bold' if args.bold else ''}): needs {required}:1 → {verdict}")
        if not large:
            print(f"  large or bold text: needs 3:1 → {'PASS' if ratio >= 3.0 else 'FAIL'}")
        print("  target for small custom text: 7:1")

    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
