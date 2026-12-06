#!/usr/bin/env python3
"""Follow a competitor's click path from the ad's landing URL, the way a visitor would.

For each URL: open it on a phone viewport, record every redirect, take a full-page
screenshot, note the title, H1, robots meta, price-like text and outbound links,
JavaScript redirects included, then follow the page's main CTA (the link most repeated on the page, else the most
prominent outbound one) for up to --depth pages. Records checkout or cart links without opening them; never fills forms.

Usage:
  funnel_walk.py URL [URL ...] --out DIR [--depth 2]
  funnel_walk.py --from-csv research/ads.csv --top 10 --out DIR   (unique landing domains, best score first)

Writes DIR/<n>-<domain>/step<k>.png, DIR/walk.json and DIR/walk.md.
Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

PHONE = {"viewport": {"width": 390, "height": 844}, "device_scale_factor": 2, "is_mobile": True, "has_touch": True,
         "user_agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 "
                       "(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"}
SKIP = re.compile(r"(privacy|terms|contact|about|cookie|policy|login|account|facebook\.com|instagram\.com|"
                  r"twitter\.com|x\.com|tiktok\.com|youtube\.com|mailto:|tel:|javascript:|#$)", re.I)
STOP = re.compile(r"(checkout|/cart|/order|/buy|payment|/pay\b)", re.I)
PRICE = re.compile(r"(\$|€|£)\s?\d[\d,.]*|\d+\s?% off|money[- ]back|guarantee", re.I)

EXTRACT = """() => {
  const links = [...document.querySelectorAll('a[href]')].map(a => {
    const r = a.getBoundingClientRect();
    return {href: a.href, text: (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 80),
            area: Math.round(r.width * r.height)};
  });
  const robots = document.querySelector('meta[name=robots]');
  return {title: document.title, h1: (document.querySelector('h1')?.innerText || '').trim().slice(0, 200),
          robots: robots ? robots.content : '', text: document.body ? document.body.innerText.slice(0, 20000) : '',
          links};
}"""


def domain(u):
    return urlparse(u).netloc.lower().removeprefix("www.")


def pick_cta(links, here):
    cands = [l for l in links if l["href"].startswith("http") and not SKIP.search(l["href"])
             and l["href"].split("#")[0] != here.split("#")[0]]
    if not cands:
        return None
    counts = Counter(l["href"].split("#")[0] for l in cands)
    href, n = counts.most_common(1)[0]
    if n >= 2:
        return href
    outbound = [l for l in cands if domain(l["href"]) != domain(here)]
    pool = outbound or cands
    return max(pool, key=lambda l: l["area"])["href"]


def walk(ctx, url, folder, depth):
    folder.mkdir(parents=True, exist_ok=True)
    steps, current = [], url
    for k in range(1, depth + 1):
        page = ctx.new_page()
        chain = []
        page.on("response", lambda r: chain.append({"url": r.url, "status": r.status})
                if r.request.is_navigation_request() and r.request.frame == page.main_frame else None)
        try:
            page.goto(current, wait_until="domcontentloaded", timeout=45000)
            page.wait_for_load_state("networkidle", timeout=15000)
        except Exception as e:
            if not chain:
                steps.append({"step": k, "start": current, "error": str(e).splitlines()[0][:200]})
                page.close()
                break
        page.wait_for_timeout(1500)
        if page.url.startswith("chrome-error:"):
            steps.append({"step": k, "start": current, "error": f"page failed to load after {len(chain)} responses"})
            page.close()
            break
        info = page.evaluate(EXTRACT)
        shot = folder / f"step{k}.png"
        try:
            page.screenshot(path=str(shot), full_page=True)
        except Exception:
            page.screenshot(path=str(shot))
        outbound = sorted({domain(l["href"]) for l in info["links"]
                           if l["href"].startswith("http") and domain(l["href"]) != domain(page.url)})
        cta = pick_cta(info["links"], page.url)
        steps.append({
            "step": k, "start": current, "final": page.url,
            "chain": chain,
            "title": info["title"], "h1": info["h1"], "robots": info["robots"],
            "prices": sorted(set(m.group(0) for m in PRICE.finditer(info["text"])))[:12],
            "outbound_domains": outbound[:20], "cta": cta, "screenshot": str(shot),
        })
        page.close()
        if not cta:
            break
        if STOP.search(cta):
            steps[-1]["stopped_at_checkout"] = True
            break
        current = cta
    return steps


def from_csv(path, top):
    with open(path, newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("link_url") and r.get("status") != "missing"]
    rows.sort(key=lambda r: -float(r.get("score") or 0))
    seen, urls = set(), []
    for r in rows:
        d = r.get("link_domain") or domain(r["link_url"])
        if d and d not in seen:
            seen.add(d)
            urls.append(r["link_url"])
        if len(urls) >= top:
            break
    return urls


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--from-csv")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    urls = list(a.urls) + (from_csv(a.from_csv, a.top) if a.from_csv else [])
    if not urls:
        sys.exit("give URLs or --from-csv")
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for i, u in enumerate(urls, 1):
            ctx = browser.new_context(**PHONE)
            steps = walk(ctx, u, out / f"{i:02d}-{domain(u) or 'url'}", a.depth)
            ctx.close()
            results.append({"landing_url": u, "steps": steps})
            print(" → ".join(domain(s.get("final") or s["start"]) for s in steps) or u)
        browser.close()
    (out / "walk.json").write_text(json.dumps(results, indent=2))
    md = ["# Funnel walk", ""]
    for r in results:
        md.append(f"## {domain(r['landing_url'])}")
        for s in r["steps"]:
            if "error" in s:
                md.append(f"- step {s['step']}: {s['start']} — failed: {s['error']}")
                continue
            hops = " → ".join(f"{c['url'][:90]} [{c['status']}]" for c in s["chain"][:-1])
            md.append(f"- step {s['step']}: {s['final']}" + (f" (via {hops})" if hops else ""))
            md.append(f"  - title: {s['title']} | h1: {s['h1']} | robots: {s['robots'] or '—'}")
            if s["prices"]:
                md.append(f"  - price/guarantee text: {', '.join(s['prices'])}")
            md.append(f"  - outbound: {', '.join(s['outbound_domains']) or '—'} | CTA: {s['cta'] or '—'}")
            md.append(f"  - screenshot: {s['screenshot']}")
        md.append("")
    (out / "walk.md").write_text("\n".join(md))
    print(f"{len(results)} funnels → {out / 'walk.md'}")


if __name__ == "__main__":
    main()
