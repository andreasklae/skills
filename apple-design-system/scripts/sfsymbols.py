#!/usr/bin/env python3
"""Search the local SF Symbols library.

Reads the metadata shipped with the SF Symbols app (or CoreGlyphs as a fallback) and searches
names, keywords, categories, and aliases. No network, no third-party dependencies.

Examples:
    python3 scripts/sfsymbols.py share
    python3 scripts/sfsymbols.py --details square.and.arrow.up
    python3 scripts/sfsymbols.py --category privacyandsecurity --limit 30
    python3 scripts/sfsymbols.py --categories
    python3 scripts/sfsymbols.py sparkles --since 2023
    python3 scripts/sfsymbols.py person --json

Metadata:
    /Applications/SF Symbols.app/Contents/Resources/Metadata/
    /System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources/   (fallback)
"""

from __future__ import annotations

import argparse
import json
import plistlib
import re
import subprocess
import sys
from pathlib import Path

APP_META = Path("/Applications/SF Symbols.app/Contents/Resources/Metadata")
CORE_META = Path("/System/Library/CoreServices/CoreGlyphs.bundle/Contents/Resources")

# Common interface intents. These are the symbols people almost always mean when they
# search for the action rather than the picture. Checked against name_availability at
# search time; entries not present in the local library are simply ignored.
INTENTS = {
    "share": "square.and.arrow.up",
    "search": "magnifyingglass",
    "find": "magnifyingglass",
    "settings": "gear",
    "preferences": "gearshape",
    "delete": "trash",
    "trash": "trash",
    "remove": "trash",
    "add": "plus",
    "create": "plus",
    "new": "plus",
    "close": "xmark",
    "dismiss": "xmark",
    "cancel": "xmark",
    "more": "ellipsis",
    "overflow": "ellipsis",
    "back": "chevron.backward",
    "forward": "chevron.forward",
    "favorite": "heart",
    "favourite": "heart",
    "like": "heart",
    "edit": "pencil",
    "filter": "line.3.horizontal.decrease",
    "sort": "arrow.up.arrow.down",
    "info": "info.circle",
    "information": "info.circle",
    "warning": "exclamationmark.triangle",
    "error": "xmark.circle",
    "refresh": "arrow.clockwise",
    "reload": "arrow.clockwise",
    "download": "arrow.down.circle",
    "upload": "arrow.up.circle",
    "play": "play.fill",
    "pause": "pause.fill",
    "stop": "stop.fill",
    "record": "record.circle",
    "camera": "camera",
    "photo": "photo",
    "folder": "folder",
    "file": "doc",
    "document": "doc.text",
    "home": "house",
    "profile": "person.crop.circle",
    "account": "person.crop.circle",
    "login": "person.crop.circle",
    "lock": "lock",
    "unlock": "lock.open",
    "notification": "bell",
    "notifications": "bell",
    "calendar": "calendar",
    "clock": "clock",
    "time": "clock",
    "location": "location",
    "map": "map",
    "email": "envelope",
    "mail": "envelope",
    "message": "message",
    "phone": "phone",
    "cart": "cart",
    "payment": "creditcard",
    "cloud": "icloud",
    "wifi": "wifi",
    "bluetooth": "bluetooth",
    "battery": "battery.100",
    "volume": "speaker.wave.3",
    "mute": "speaker.slash",
}


def find_metadata() -> Path:
    for candidate in (APP_META, CORE_META):
        if (candidate / "name_availability.plist").exists():
            return candidate
    raise SystemExit(
        "SF Symbols metadata not found.\n"
        "Install the SF Symbols app from https://developer.apple.com/sf-symbols/,\n"
        "or run on a Mac with CoreGlyphs installed."
    )


def load_plist(path: Path):
    with path.open("rb") as handle:
        return plistlib.load(handle)


def load_strings(path: Path) -> dict[str, str]:
    """Read an old-style .strings file through plutil."""
    if not path.exists():
        return {}
    try:
        proc = subprocess.run(
            ["plutil", "-convert", "json", "-o", "-", str(path)],
            capture_output=True,
            check=True,
        )
        data = json.loads(proc.stdout.decode("utf-8", "replace"))
        return {str(k): str(v) for k, v in data.items()}
    except Exception:
        return {}


def year_of(value: str) -> int:
    match = re.match(r"(\d{4})", str(value))
    return int(match.group(1)) if match else 0


class Library:
    def __init__(self, meta: Path):
        self.meta = meta
        availability = load_plist(meta / "name_availability.plist")
        self.availability: dict[str, str] = availability.get("symbols", availability)
        self.categories = load_plist(meta / "symbol_categories.plist") if (meta / "symbol_categories.plist").exists() else {}
        self.search = load_plist(meta / "symbol_search.plist") if (meta / "symbol_search.plist").exists() else {}
        self.layersets = {}
        if (meta / "layerset_availability.plist").exists():
            self.layersets = load_plist(meta / "layerset_availability.plist").get("symbols", {})

        raw_categories = load_plist(meta / "categories.plist") if (meta / "categories.plist").exists() else []
        self.category_labels = {
            str(item.get("key")): str(item.get("label", item.get("key"))) for item in raw_categories
        }

        self.aliases: dict[str, str] = {}
        for name in ("name_aliases.strings", "legacy_aliases.strings"):
            self.aliases.update(load_strings(meta / name))

    def category_names(self, symbol: str) -> list[str]:
        keys = self.categories.get(symbol, [])
        return [self.category_labels.get(key, key) for key in keys]

    def keywords(self, symbol: str) -> list[str]:
        return list(self.search.get(symbol, []))

    def details(self, symbol: str) -> dict:
        canonical = self.aliases.get(symbol, symbol)
        found = canonical in self.availability
        if not found:
            return {"name": symbol, "found": False}

        variants = []
        for suffix in (
            ".fill", ".slash", ".slash.fill", ".circle", ".circle.fill",
            ".square", ".square.fill", ".rectangle", ".rectangle.fill",
        ):
            candidate = canonical + suffix
            if candidate in self.availability:
                variants.append({"name": candidate, "year": self.availability[candidate]})
        badges = sorted(
            name for name in self.availability
            if name.startswith(canonical + ".badge.")
        )

        aliases = sorted(old for old, new in self.aliases.items() if new == canonical)
        layersets = self.layersets.get(canonical, {})

        return {
            "name": canonical,
            "found": True,
            "requested": symbol,
            "year": self.availability.get(canonical, ""),
            "categories": self.category_names(canonical),
            "keywords": self.keywords(canonical),
            "variants": variants,
            "badges": badges,
            "aliases": aliases,
            "layersets": layersets,
        }

    def search_symbols(self, query: str, category: str | None, since: int | None) -> list[dict]:
        q = query.strip().lower()
        tokens = [t for t in re.split(r"[^a-z0-9.+]+", q) if t]
        category_key = category.lower().replace(" ", "").replace("&", "") if category else None
        results = []

        for name, year in self.availability.items():
            if since is not None and year_of(year) > since:
                continue
            if category_key is not None:
                keys = [k.lower().replace("&", "") for k in self.categories.get(name, [])]
                labels = [self.category_labels.get(k, k).lower().replace(" ", "").replace("&", "") for k in self.categories.get(name, [])]
                if category_key not in keys and category_key not in labels:
                    continue
            if not q:
                score = 1
            else:
                score = 0
                lname = name.lower()
                name_tokens = [t for t in re.split(r"[^a-z0-9]+", lname) if t]
                if lname == q:
                    score += 150
                elif lname.startswith(q):
                    score += 110
                elif q in lname:
                    score += 55
                if tokens and all(any(t in nt or nt.startswith(t) for nt in name_tokens) for t in tokens):
                    score += 30

                keywords = [k.lower() for k in self.search.get(name, [])]
                for keyword in keywords:
                    if keyword == q:
                        score += 160
                    elif keyword.startswith(q):
                        score += 90
                    elif q in keyword:
                        score += 60

                for old, new in self.aliases.items():
                    if new != name:
                        continue
                    old_l = old.lower()
                    if old_l == q:
                        score += 170
                    elif old_l.startswith(q):
                        score += 25

                intent = INTENTS.get(q)
                if intent and name == intent and name in self.availability:
                    score += 500

                for label in self.category_names(name):
                    if q in label.lower():
                        score += 25

                if score == 0:
                    continue

            results.append({
                "name": name,
                "score": score,
                "year": year,
                "categories": self.category_names(name),
                "keywords": self.keywords(name),
            })

        results.sort(key=lambda item: (-item["score"], year_of(item["year"]), len(item["name"]), item["name"]))
        return results


def print_details(item: dict) -> None:
    if not item["found"]:
        print(f"Not found: {item['name']}")
        if item.get("requested") and item["requested"] != item["name"]:
            print(f"  (requested '{item['requested']}')")
        return
    print(item["name"])
    if item["requested"] != item["name"]:
        print(f"  requested as: {item['requested']} (alias)")
    print(f"  introduced:  {item['year']}")
    print(f"  categories:  {', '.join(item['categories']) or '—'}")
    print(f"  keywords:    {', '.join(item['keywords']) or '—'}")
    if item["variants"]:
        print("  variants:    " + ", ".join(f"{v['name'].split(item['name'], 1)[-1]} ({v['year']})" for v in item["variants"]))
    if item["badges"]:
        print("  badges:      " + ", ".join(b.split(".badge.", 1)[-1] for b in item["badges"]))
    if item["aliases"]:
        print("  aliases:     " + ", ".join(item["aliases"][:20]))
    if item["layersets"]:
        print("  layersets:   " + ", ".join(f"{k} ({v})" for k, v in sorted(item["layersets"].items())))
    print()
    print("  Verify loading in code: the name exists in the local library, but availability")
    print(f"  starts in {item['year']}; provide a fallback for older deployment targets.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Search the local SF Symbols library.")
    parser.add_argument("query", nargs="?", default="", help="name, keyword, or category to search")
    parser.add_argument("--details", "-d", metavar="NAME", help="show details for one symbol")
    parser.add_argument("--category", "-c", help="filter by category key or label")
    parser.add_argument("--since", "-y", type=int, help="only symbols available by this year (e.g. 2023)")
    parser.add_argument("--limit", "-l", type=int, default=25, help="maximum results (0 = all)")
    parser.add_argument("--categories", action="store_true", help="list categories and counts")
    parser.add_argument("--json", "-j", action="store_true", help="machine-readable output")
    args = parser.parse_args()

    library = Library(find_metadata())

    if args.categories:
        counts: dict[str, int] = {}
        for keys in library.categories.values():
            for key in keys:
                counts[key] = counts.get(key, 0) + 1
        rows = [
            {"key": key, "label": library.category_labels.get(key, key), "count": count}
            for key, count in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
        ]
        if args.json:
            print(json.dumps(rows, indent=2))
        else:
            print(f"{'KEY':28} {'COUNT':>6}  LABEL")
            for row in rows:
                print(f"{row['key']:28} {row['count']:>6}  {row['label']}")
        return 0

    if args.details:
        item = library.details(args.details)
        if args.json:
            print(json.dumps(item, indent=2))
        else:
            print_details(item)
        return 0 if item["found"] else 1

    results = library.search_symbols(args.query, args.category, args.since)
    if args.limit and args.limit > 0:
        results = results[: args.limit]

    if args.json:
        print(json.dumps([{k: v for k, v in r.items() if k != "score"} for r in results], indent=2))
        return 0 if results else 1

    if not results:
        print(f"No symbols matched '{args.query}'" + (f" in category '{args.category}'" if args.category else "") + ".")
        print("Try a broader keyword, a name fragment, or run --categories.")
        return 1

    print(f"{'NAME':46} {'YEAR':6} {'CATEGORIES':32} KEYWORDS")
    for item in results:
        categories = ", ".join(item["categories"][:2])
        keywords = ", ".join(item["keywords"][:4])
        print(f"{item['name']:46} {item['year']:6} {categories[:30]:32} {keywords}")
    if args.limit and len(results) == args.limit:
        print(f"\nShowing {len(results)}; raise --limit for more.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
