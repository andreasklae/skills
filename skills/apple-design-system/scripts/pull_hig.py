#!/usr/bin/env python3
"""Refresh the Apple HIG mirror.

Apple publishes a Markdown version of every Human Interface Guidelines page at

    https://developer.apple.com/design/human-interface-guidelines/<slug>.md

This script fetches the pages listed in hig-slugs.txt, removes image/video lines and
Apple's footer (the images are not part of this wiki), and writes one file per page
under raw/apple-hig/. It also regenerates raw/index.md.

Usage:
    python3 scripts/pull_hig.py                # refresh all pages
    python3 scripts/pull_hig.py --only color   # refresh one page
    python3 scripts/pull_hig.py --check        # check availability, write nothing
    python3 scripts/pull_hig.py --concurrency 4

Requires Python 3.9+. No third-party dependencies.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import re
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://developer.apple.com/design/human-interface-guidelines"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
TIMEOUT = 30


def skill_root() -> Path:
    return Path(__file__).resolve().parent.parent


def read_slugs(path: Path) -> list[str]:
    slugs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            slugs.append(line)
    return slugs


def fetch(url: str) -> tuple[int, str]:
    # Prefer curl: on macOS it uses the system trust store, which Python's bundled
    # CA file does not always match (corporate proxies, local roots).
    if shutil.which("curl"):
        try:
            proc = subprocess.run(
                ["curl", "-sSL", "--fail", "--max-time", str(TIMEOUT), "-A", UA, url],
                capture_output=True,
                timeout=TIMEOUT + 5,
            )
            if proc.returncode == 0:
                return 200, proc.stdout.decode("utf-8", "replace")
            if proc.returncode == 22:  # --fail: HTTP error
                return 404, ""
            return 0, proc.stderr.decode("utf-8", "replace")
        except Exception as exc:
            return 0, str(exc)

    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/markdown, text/plain, */*"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except Exception as exc:  # network errors, timeouts
        return 0, str(exc)


def clean(md: str, url: str, today: str) -> str:
    # Drop Apple's leading metadata comment.
    md = re.sub(r"^\s*<!--.*?-->\s*", "", md, count=1, flags=re.S)

    kept = []
    for line in md.splitlines():
        stripped = line.strip()
        # Drop video embeds and standalone images; their assets are not mirrored.
        if "videos/com.apple.HIG" in stripped:
            continue
        if stripped.startswith("!["):
            continue
        # Replace inline images with their alt text (useful for color tables);
        # drop the image link itself because the assets are not mirrored.
        line = re.sub(r"!\[(.*?)\]\([^)]*\)", lambda m: m.group(1).strip(), line)
        kept.append(line)
    md = "\n".join(kept)

    # Drop Apple's footer.
    for marker in ("Copyright &copy;", "Copyright ©"):
        idx = md.find(marker)
        if idx != -1:
            md = md[:idx]
    md = re.sub(r"\n---\s*$", "", md.rstrip())
    md = re.sub(r"\n{3,}", "\n\n", md).strip()

    header = (
        f"<!-- Source: {url} | Retrieved: {today} | "
        "Images and Apple's footer omitted; text otherwise verbatim. -->"
    )
    return f"{header}\n\n{md}\n"


def title_of(md: str, slug: str) -> str:
    match = re.search(r"^#\s+(.+)$", md, flags=re.M)
    if match:
        return match.group(1).strip()
    return slug.replace("-", " ").title()


def main() -> int:
    parser = argparse.ArgumentParser(description="Refresh the Apple HIG mirror.")
    parser.add_argument("--only", action="append", default=[], help="refresh only this slug (repeatable)")
    parser.add_argument("--check", action="store_true", help="check availability without writing")
    parser.add_argument("--concurrency", type=int, default=6)
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--index", type=Path, default=None)
    args = parser.parse_args()

    root = skill_root()
    out_dir = args.out or root / "raw" / "apple-hig"
    index_path = args.index or root / "raw" / "index.md"
    slugs = read_slugs(root / "scripts" / "hig-slugs.txt")
    if args.only:
        wanted = set(args.only)
        slugs = [s for s in slugs if s in wanted]
        missing = wanted - set(slugs)
        if missing:
            print(f"unknown slug(s): {', '.join(sorted(missing))}", file=sys.stderr)

    today = dt.date.today().isoformat()
    out_dir.mkdir(parents=True, exist_ok=True)

    def work(slug: str) -> tuple[str, int, str]:
        url = f"{BASE}/{slug}.md"
        status, body = fetch(url)
        if status == 200 and body.strip():
            text = clean(body, url, today)
            title = title_of(text, slug)
            if not args.check:
                (out_dir / f"{slug}.md").write_text(text, encoding="utf-8")
            return slug, status, title
        return slug, status, ""

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.concurrency)) as pool:
        futures = {pool.submit(work, s): s for s in slugs}
        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())

    ok = sorted([r for r in results if r[1] == 200], key=lambda r: r[2].lower())
    bad = sorted([r for r in results if r[1] != 200])

    for slug, status, title in sorted(results):
        mark = "ok" if status == 200 else f"HTTP {status}"
        print(f"{slug:32} {mark:10} {title}")

    if args.check:
        print(f"\n{len(ok)} available, {len(bad)} unavailable")
        return 0 if not bad else 1

    if not args.only:
        # Regenerate the alphabetized raw index.
        rows = "\n".join(
            f"| [{title}](apple-hig/{slug}.md) | `{slug}` | [Apple]({BASE}/{slug}) |"
            for slug, _, title in ok
        )
        index = f"""# Apple HIG mirror

Apple's own Human Interface Guidelines pages, fetched as Markdown from developer.apple.com.
Images and Apple's footer are omitted; the text is otherwise verbatim. The source URL and
retrieval date are in each file's first line.

This mirror is the authority behind the curated pages. When a curated page and a mirror page
disagree, the mirror wins; update the curated page.

- Pages mirrored: {len(ok)}
- Last refresh: {today}
- Refresh: `python3 scripts/pull_hig.py`
- Index source list: `scripts/hig-slugs.txt`

| Page | File | Source |
| --- | --- | --- |
{rows}
"""
        index_path.write_text(index, encoding="utf-8")
        print(f"\nwrote {len(ok)} pages and {index_path}")

    if bad:
        print(f"\n{len(bad)} page(s) unavailable:", file=sys.stderr)
        for slug, status, _ in bad:
            print(f"  {slug}: {status}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
