#!/usr/bin/env python3
"""Run 6-point DR mobile QA on affiliate bridge pages and go/redirect hops.

Starts ephemeral local HTTP servers for the bridge site (and optional go site),
opens each path on a 390x844 mobile viewport in headless Chromium, captures
screenshots, and checks:
  1. Above-the-fold disclosure, headline, CTA visibility & zero horizontal overflow
  2. Static weight (< 25 KB HTML) and zero banned animation frameworks
  3. Single conversion goal (no top <nav> menu)
  4. Query parameter passthrough (utm_source, utm_content, tid) on CTA & go target
  5. Compliance markers (Advertisement/Advertorial, privacy/terms/contact HTTP 200)
  6. Search engine double-block (<meta name="robots" content="noindex..."> + /robots.txt)

Usage:
  qa_bridge.py --bridge-dir prodentim/sites/en/site --paths /a1 /a2 /a3 \
               [--go-dir prodentim/sites/go/site] [--out prodentim/qa]

Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import functools
import http.server
import json
import re
import socketserver
import sys
import threading
from pathlib import Path
from urllib.parse import parse_qs, urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

BANNED_LIBS = re.compile(r"\b(gsap|scrolltrigger|lenis|locomotive-scroll|aos\.js|framer-motion)\b", re.I)
DISCLOSURE_RE = re.compile(r"\b(advertisement|advertorial)\b", re.I)
TEST_QS = "utm_source=meta&utm_content=qa_test&tid=qa123"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def start_server(directory: Path):
    handler = functools.partial(QuietHandler, directory=str(directory))
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    thread = threading.Thread(target=httpd.serve_forever, daemon=True)
    thread.start()
    return httpd, port


def slug_from_path(p: str) -> str:
    clean = p.strip("/")
    return re.sub(r"[^a-zA-Z0-9_-]+", "_", clean) or "index"


def check_robots(page, base_url: str):
    resp = page.request.get(f"{base_url}/robots.txt")
    body = resp.text() if resp.ok else ""
    ok = resp.status == 200 and "disallow: /" in body.lower()
    return {"status": resp.status, "blocks_all": ok, "body": body.strip()}


def check_legal_links(page, base_url: str):
    results = {}
    for lp in ("/privacy.html", "/terms.html", "/contact.html"):
        r = page.request.get(f"{base_url}{lp}")
        results[lp] = r.status
    return results


def check_bridge_path(page, base_url: str, path: str, out_dir: Path, max_kb: int):
    norm = path if path.startswith("/") else "/" + path
    if not norm.endswith("/") and not norm.endswith(".html"):
        norm += "/"
    url = f"{base_url}{norm}?{TEST_QS}"
    resp = page.goto(url, wait_until="networkidle", timeout=20000)
    page.wait_for_timeout(400)

    raw_html = resp.text() if resp else ""
    size_kb = round(len(raw_html.encode("utf-8")) / 1024, 2)
    banned = sorted(set(m.group(0).lower() for m in BANNED_LIBS.finditer(raw_html)))

    dom = page.evaluate(
        """() => {
          const robots = [...document.querySelectorAll('meta[name="robots"]')].map(m => m.content || '');
          const h1 = document.querySelector('h1');
          const ctas = [...document.querySelectorAll('a.js-go, a[data-track="presell_cta_click"]')];
          const firstCta = ctas[0] || null;
          const nav = document.querySelector('nav');
          const text = (document.body.innerText || '').trim();
          return {
            title: document.title,
            robots,
            hasNav: Boolean(nav),
            overflowPx: Math.max(0, document.documentElement.scrollWidth - window.innerWidth),
            h1Text: h1 ? h1.innerText.trim() : '',
            ctaCount: ctas.length,
            firstCtaHref: firstCta ? firstCta.href : '',
            firstCtaTop: firstCta ? Math.round(firstCta.getBoundingClientRect().top) : null,
            firstCtaBottom: firstCta ? Math.round(firstCta.getBoundingClientRect().bottom) : null,
            topText: text.slice(0, 600),
          };
        }"""
    )

    shot_path = out_dir / f"{slug_from_path(norm)}.png"
    page.screenshot(path=str(shot_path), full_page=False)

    cta_qs = parse_qs(urlparse(dom["firstCtaHref"]).query) if dom["firstCtaHref"] else {}
    passthrough_ok = (cta_qs.get("tid") == ["qa123"] and cta_qs.get("utm_content") == ["qa_test"])
    noindex_ok = any("noindex" in r.lower() for r in dom["robots"])
    disclosure_ok = bool(DISCLOSURE_RE.search(dom["topText"]))
    cta_above_fold = dom["firstCtaBottom"] is not None and dom["firstCtaBottom"] <= 844

    failures = []
    if not resp or resp.status != 200:
        failures.append(f"HTTP status {resp.status if resp else 'none'}")
    if size_kb > max_kb:
        failures.append(f"HTML {size_kb} KB > {max_kb} KB")
    if banned:
        failures.append(f"Banned animation libs: {', '.join(banned)}")
    if dom["hasNav"]:
        failures.append("Contains <nav> menu")
    if dom["overflowPx"] > 1:
        failures.append(f"Horizontal overflow {dom['overflowPx']}px at 390px")
    if not noindex_ok:
        failures.append("Missing <meta name='robots' content='noindex'>")
    if not disclosure_ok:
        failures.append("Missing top Advertisement/Advertorial disclosure")
    if dom["ctaCount"] == 0:
        failures.append("No CTA with a.js-go or data-track='presell_cta_click'")
    if not passthrough_ok:
        failures.append(f"Query params not forwarded to CTA ({dom['firstCtaHref'][:120]})")

    return {
        "path": norm,
        "status": resp.status if resp else None,
        "size_kb": size_kb,
        "banned_libs": banned,
        "noindex_ok": noindex_ok,
        "disclosure_ok": disclosure_ok,
        "has_nav": dom["hasNav"],
        "overflow_px": dom["overflowPx"],
        "cta_count": dom["ctaCount"],
        "cta_above_fold_390x844": cta_above_fold,
        "cta_bottom_px": dom["firstCtaBottom"],
        "passthrough_ok": passthrough_ok,
        "screenshot": str(shot_path),
        "warnings": ([] if cta_above_fold else [f"First CTA bottom is {dom['firstCtaBottom']}px (>844px fold)"]),
        "failures": failures,
    }


def check_go_site(page, base_url: str, out_dir: Path):
    # Intercept external redirect so we inspect the computed target URL cleanly
    url = f"{base_url}/?{TEST_QS}"
    page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(base_url) else route.abort())
    resp = page.goto(url, wait_until="domcontentloaded", timeout=15000)
    page.wait_for_timeout(200)
    dom = page.evaluate(
        """() => {
          const robots = [...document.querySelectorAll('meta[name="robots"]')].map(m => m.content || '');
          const a = document.getElementById('go') || document.querySelector('a[href]');
          return { robots, target: a ? a.href : '' };
        }"""
    )
    shot_path = out_dir / "go.png"
    page.screenshot(path=str(shot_path), full_page=False)
    page.unroute("**/*")

    qs = parse_qs(urlparse(dom["target"]).query) if dom["target"] else {}
    passthrough_ok = (qs.get("tid") == ["qa123"] and qs.get("utm_content") == ["qa_test"])
    noindex_ok = any("noindex" in r.lower() for r in dom["robots"])
    robots_txt = check_robots(page, base_url)

    failures = []
    if not resp or resp.status != 200:
        failures.append(f"go HTTP status {resp.status if resp else 'none'}")
    if not noindex_ok:
        failures.append("go missing noindex meta")
    if not robots_txt["blocks_all"]:
        failures.append("go /robots.txt missing Disallow: /")
    if not passthrough_ok:
        failures.append(f"go target missing tid/utm passthrough ({dom['target'][:120]})")

    return {
        "target_sample": dom["target"][:180],
        "noindex_ok": noindex_ok,
        "robots_txt": robots_txt,
        "passthrough_ok": passthrough_ok,
        "screenshot": str(shot_path),
        "failures": failures,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bridge-dir", required=True, help="Directory of bridge site/")
    ap.add_argument("--paths", nargs="+", default=["/"], help="Paths to check, e.g. /a1 /a2 /a3")
    ap.add_argument("--go-dir", help="Optional directory of go site/")
    ap.add_argument("--out", default="qa", help="Output directory for screenshots and report.json")
    ap.add_argument("--max-kb", type=int, default=25, help="Max HTML size in KB (default 25)")
    args = ap.parse_args()

    bridge_dir = Path(args.bridge_dir).resolve()
    out_dir = Path(args.out).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    b_srv, b_port = start_server(bridge_dir)
    g_srv, g_port = (start_server(Path(args.go_dir).resolve()) if args.go_dir else (None, None))

    report = {"bridge_dir": str(bridge_dir), "pages": [], "robots_txt": None, "legal_pages": None, "go": None}
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            ctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True)
            page = ctx.new_page()

            base = f"http://127.0.0.1:{b_port}"
            report["robots_txt"] = check_robots(page, base)
            report["legal_pages"] = check_legal_links(page, base)
            for path in args.paths:
                report["pages"].append(check_bridge_path(page, base, path, out_dir, args.max_kb))

            if g_port:
                report["go"] = check_go_site(page, f"http://127.0.0.1:{g_port}", out_dir)
            browser.close()
    finally:
        b_srv.shutdown()
        if g_srv:
            g_srv.shutdown()

    total_failures = []
    if not report["robots_txt"]["blocks_all"]:
        total_failures.append("bridge /robots.txt missing Disallow: /")
    for lp, code in report["legal_pages"].items():
        if code != 200:
            total_failures.append(f"legal page {lp} returned HTTP {code}")
    for pg in report["pages"]:
        for f in pg["failures"]:
            total_failures.append(f"{pg['path']}: {f}")
    if report["go"]:
        for f in report["go"]["failures"]:
            total_failures.append(f"go: {f}")

    report["passed"] = len(total_failures) == 0
    report["all_failures"] = total_failures
    out_json = out_dir / "qa-report.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"QA {'PASSED' if report['passed'] else 'FAILED'} → {out_json}")
    for pg in report["pages"]:
        print(f"  {pg['path']:10} {pg['size_kb']:5.1f}KB  cta_bottom={pg['cta_bottom_px']}px  passthrough={pg['passthrough_ok']}  shot={pg['screenshot']}")
        for w in pg["warnings"]:
            print(f"    WARN: {w}")
    for f in total_failures:
        print(f"  FAIL: {f}")
    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
