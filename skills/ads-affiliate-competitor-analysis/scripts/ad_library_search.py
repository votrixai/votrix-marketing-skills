#!/usr/bin/env python3
"""Search the Meta Ad Library in headless Chromium and list each ad's real destination.

For each exact phrase: open the Ad Library (US, active, exact phrase), scroll until no new ads load, and
read every ad card's Library ID, page name, start date and the real link target (the l.php?u= value).
Then classify the destination: candidate bridge page, vendor page, direct HopLink, or drop.

Usage:
  ad_library_search.py "Product Name" ["Another Phrase" ...] [--vendor-domain example.com ...]
                       [--country US] [--all] [--max-scrolls 15] [--out ads.json]

Writes the JSON list and prints the candidates. Pass the candidate URLs to cb_check.py.
Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import json
import sys
import time
from urllib.parse import quote, urlparse

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

EXTRACT = r"""() => {
  const out = [], seen = new Set();
  for (const n of [...document.querySelectorAll('div')].filter(d => /^Library ID: \d+$/.test((d.innerText || '').trim()))) {
    const id = n.innerText.trim().split(': ')[1];
    if (seen.has(id)) continue; seen.add(id);
    let card = n;
    for (let i = 0; i < 12 && card; i++) { card = card.parentElement; if (card && card.querySelector('a[href*="l.php"]')) break; }
    const t = (card || n).innerText, a = card && card.querySelector('a[href*="l.php"]');
    let link = '';
    if (a) { try { link = new URL(a.href).searchParams.get('u') || ''; } catch (e) {} }
    const L = t.split('\n').filter(x => x.trim()), i = L.indexOf('Sponsored');
    const lowImp = /Low impression count|Impressions:\s*<\s*100/i.test(t);
    const grp = t.match(/(\d+)\s+ads?\s+use this creative and text/i);
    out.push({ id, start: (t.match(/Started running on ([^\n]+)/) || [])[1] || '',
               page: i > 0 ? L[i - 1] : '', status: (t.match(/\b(Active|Inactive)\b/) || [])[1] || '',
               low_impression: lowImp, creative_ads: grp ? parseInt(grp[1], 10) : 1,
               text: (L[i + 1] || '').slice(0, 160), link });
  }
  return out;
}"""

DROP = ("facebook.com", "fb.me", "fb.com", "instagram.com", "play.google.com", "apps.apple.com", "amazon.",
        "youtube.com", "tiktok.com", "wa.me", "m.me")


def classify(link, vendor_domains):
    if not link:
        return "no-link"
    u = urlparse(link)
    host = u.netloc.lower().removeprefix("www.")
    q = u.query.lower()
    if host == "hop.clickbank.net" or host.endswith(".hop.clickbank.net"):
        return "direct-hoplink"
    if any(host == d or host.endswith("." + d) for d in vendor_domains):
        return "vendor-affiliate" if ("affiliate=" in q or "hop=" in q) else "vendor"
    if any(d in host for d in DROP):
        return "drop"
    return "candidate"


def search(page, phrase, country, active, max_scrolls):
    url = ("https://www.facebook.com/ads/library/?active_status=" + ("active" if active else "all") +
           f"&ad_type=all&country={country}&q=" + quote(f'"{phrase}"') +
           "&search_type=keyword_exact_phrase&media_type=all")
    page.goto(url, wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(5000)
    last, stable = -1, 0
    for _ in range(max_scrolls):
        n = page.evaluate("() => document.body.innerText.split('Library ID:').length")
        if n == last:
            stable += 1
            if stable >= 2:
                break
        else:
            stable = 0
        last = n
        page.mouse.wheel(0, 6000)
        page.wait_for_timeout(1800)
    count = page.evaluate(r"() => (document.body.innerText.match(/~?[\d,]+ results?/) || [''])[0]")
    return url, count, page.evaluate(EXTRACT)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("phrases", nargs="+")
    ap.add_argument("--vendor-domain", action="append", default=[], help="the offer's own domain(s)")
    ap.add_argument("--country", default="US")
    ap.add_argument("--all", action="store_true", help="include inactive ads")
    ap.add_argument("--include-low-impressions", action="store_true", help="keep <100 impression ads as candidates")
    ap.add_argument("--max-scrolls", type=int, default=15)
    ap.add_argument("--out", default="ads.json")
    a = ap.parse_args()
    vendors = [d.lower().removeprefix("www.") for d in a.vendor_domain]
    rows = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        ctx = browser.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US",
                                  user_agent="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                                             "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
        page = ctx.new_page()
        for phrase in a.phrases:
            try:
                url, count, ads = search(page, phrase, a.country, not a.all, a.max_scrolls)
            except Exception as e:
                print(f"{phrase}: failed: {str(e).splitlines()[0][:160]}", file=sys.stderr)
                continue
            for ad in ads:
                kind = classify(ad["link"], vendors)
                if kind == "candidate" and ad.get("low_impression") and not a.include_low_impressions:
                    kind = "low-impression"
                ad.update(phrase=phrase, search_url=url, kind=kind,
                          library_url=f"https://www.facebook.com/ads/library/?id={ad['id']}")
            rows += ads
            kinds = {}
            for ad in ads:
                kinds[ad["kind"]] = kinds.get(ad["kind"], 0) + 1
            print(f"{phrase}: {count or len(ads)} ({len(ads)} read) {kinds}")
            time.sleep(2)
        browser.close()
    with open(a.out, "w") as f:
        json.dump(rows, f, indent=2)
    seen = set()
    for r in rows:
        if r["kind"] == "candidate":
            u = urlparse(r["link"])
            key = u.netloc + u.path
            if key not in seen:
                seen.add(key)
                grp = f", {r['creative_ads']} ads" if r.get("creative_ads", 1) > 1 else ""
                print(f"candidate  {r['link'][:150]}  ({r['page']}, {r['start']}{grp}, {r['library_url']})")
    print(f"{len(rows)} ads → {a.out}")


if __name__ == "__main__":
    main()
