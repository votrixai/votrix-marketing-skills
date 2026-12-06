#!/usr/bin/env python3
"""Full-page screenshots of a page at several widths, after it has fully loaded.

For each width: wait for the network to go idle, scroll slowly to the bottom and
back so lazy images and scroll animations load, optionally click away popups,
then take a full-page shot. --scroll-shots also saves viewport shots at evenly
spaced scroll positions (for video and scroll-driven pages).

Usage:
  screenshot.py URL [URL ...] --out DIR [--widths 1280,1440,390]
                [--scroll-shots N] [--click-selector CSS ...] [--wait-ms 800]

Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

HEIGHTS = {390: 844}


def slug(url: str) -> str:
    parts = urlparse(url)
    path = parts.path.strip("/") or "home"
    return re.sub(r"[^a-zA-Z0-9]+", "-", f"{parts.netloc}-{path}").strip("-")[:80]


def settle(page, wait_ms: int) -> None:
    try:
        page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    height = page.evaluate("document.documentElement.scrollHeight")
    y = 0
    while y < height:
        y += 400
        page.evaluate(f"window.scrollTo(0, {y})")
        page.wait_for_timeout(120)
        height = page.evaluate("document.documentElement.scrollHeight")
    page.wait_for_timeout(wait_ms)
    page.evaluate("window.scrollTo(0, 0)")
    try:
        page.wait_for_load_state("networkidle", timeout=10000)
    except Exception:
        pass
    page.wait_for_timeout(wait_ms)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--widths", default="1280,1440,390")
    ap.add_argument("--scroll-shots", type=int, default=0, help="extra viewport shots at N scroll positions")
    ap.add_argument("--click-selector", action="append", default=[], help="click if present (cookie banners, popups)")
    ap.add_argument("--wait-ms", type=int, default=800)
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    widths = [int(w) for w in args.widths.split(",") if w.strip()]
    saved = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for url in args.urls:
            for width in widths:
                mobile = width < 600
                context = browser.new_context(
                    viewport={"width": width, "height": HEIGHTS.get(width, 900)},
                    device_scale_factor=2 if mobile else 1,
                    is_mobile=mobile,
                    has_touch=mobile,
                )
                page = context.new_page()
                errors = []
                page.on("pageerror", lambda e: errors.append(str(e)))
                page.goto(url, wait_until="load", timeout=60000)
                for selector in args.click_selector:
                    try:
                        page.locator(selector).first.click(timeout=2000)
                    except Exception:
                        pass
                settle(page, args.wait_ms)
                base = out / f"{slug(url)}-{width}"
                page.screenshot(path=f"{base}-full.png", full_page=True)
                saved.append(f"{base}-full.png")
                if args.scroll_shots:
                    height = page.evaluate("document.documentElement.scrollHeight - window.innerHeight")
                    for i in range(args.scroll_shots):
                        y = round(height * i / max(args.scroll_shots - 1, 1))
                        page.evaluate(f"window.scrollTo(0, {y})")
                        page.wait_for_timeout(args.wait_ms)
                        path = f"{base}-scroll{i + 1:02d}.png"
                        page.screenshot(path=path)
                        saved.append(path)
                for e in errors:
                    print(f"JS error on {url} @ {width}: {e}", file=sys.stderr)
                context.close()
        browser.close()

    print("\n".join(saved))


if __name__ == "__main__":
    main()
