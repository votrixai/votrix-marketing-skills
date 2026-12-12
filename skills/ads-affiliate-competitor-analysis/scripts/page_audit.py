#!/usr/bin/env python3
"""Audit competitor Facebook Pages in Meta Ad Library for Page age, total active ads, and real impression health.

Implements the Page Maturity & Real-Spend filter:
  - Prefer Facebook Pages created >= 6 months ago (survived long-term Meta review), OR
    newer pages actively scaling high volume (>= 10 active ads with non-low impressions).
  - Exclude zombie ads / pages where nearly all ads carry Meta's `Low impression count` (<100) badge.

Usage:
  page_audit.py AD_ID [AD_ID ...] [--out page_audit.json]
  page_audit.py --from-ads ads.json [--limit 20] [--out page_audit.json]

Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"
)


def parse_created_months(created_str: str):
    if not created_str:
        return None
    for fmt in ("%B %d, %Y", "%b %d, %Y"):
        try:
            d = datetime.strptime(created_str.strip(), fmt).date()
            return round((date.today() - d).days / 30.44, 1)
        except ValueError:
            pass
    return None


def parse_int(s: str):
    m = re.search(r"[\d,]+", s or "")
    return int(m.group(0).replace(",", "")) if m else 0


def audit_ids(ad_ids):
    rows = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1440, "height": 1000}, locale="en-US", user_agent=UA)
        page = ctx.new_page()

        seen_pages = set()
        for ad_id in ad_ids:
            row = {"ad_id": str(ad_id)}
            try:
                page.goto(f"https://www.facebook.com/ads/library/?id={ad_id}", wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(3000)
                pid = page.evaluate(r"""() => {
                  const a = document.querySelector('a[href*="view_all_page_id="]');
                  const html = document.documentElement.innerHTML;
                  const m = (a ? a.href : '').match(/view_all_page_id=(\d+)/)
                    || html.match(/view_all_page_id=(\d+)/)
                    || html.match(/"page_id":"(\d+)"/);
                  return m ? m[1] : '';
                }""")
                row["page_id"] = pid
                if not pid or pid in seen_pages:
                    if pid in seen_pages:
                        row["skipped"] = "duplicate_page_id"
                    rows.append(row)
                    continue
                seen_pages.add(pid)

                purl = (
                    "https://www.facebook.com/ads/library/?active_status=active&ad_type=all"
                    f"&country=ALL&view_all_page_id={pid}&search_type=page&media_type=all"
                )
                page.goto(purl, wait_until="domcontentloaded", timeout=30000)
                page.wait_for_timeout(3800)

                # 1. Read total active ads & per-card impression flags BEFORE switching to About
                stats = page.evaluate(r"""() => {
                  const body = document.body.innerText || '';
                  const total = (body.match(/~?[\d,]+\s+results?/i) || ['0'])[0];
                  const heading = document.querySelector('h1, [role="heading"]');
                  const cards = [];
                  const seen = new Set();
                  for (const n of [...document.querySelectorAll('div')].filter(d => /^Library ID: \d+$/.test((d.innerText||'').trim()))) {
                    const id = n.innerText.trim().split(': ')[1];
                    if (seen.has(id)) continue; seen.add(id);
                    let c = n;
                    for (let i=0; i<10 && c; i++) { c = c.parentElement; if (c && (c.innerText||'').includes('Sponsored')) break; }
                    const ct = (c || n).innerText || '';
                    cards.push({
                      id,
                      low: /Low impression count|Impressions:\s*<\s*100/i.test(ct),
                      start: (ct.match(/Started running on ([^\n]+)/) || ['',''])[1],
                      grp: parseInt((ct.match(/(\d+)\s+ads?\s+use this creative and text/i) || ['','1'])[1], 10)
                    });
                  }
                  return {
                    page_name: heading ? heading.innerText.trim() : '',
                    page_active_ads_raw: total,
                    cards_read: cards.length,
                    normal_imp_cards: cards.filter(x => !x.low).length,
                    low_imp_cards: cards.filter(x => x.low).length,
                  };
                }""")
                row.update(stats)
                row["page_active_ads"] = parse_int(stats["page_active_ads_raw"])

                # 2. Click About tab to read Page created date
                created = ""
                try:
                    about_btn = page.locator("text=About").first
                    if about_btn.count() and about_btn.is_visible():
                        about_btn.click()
                        page.wait_for_timeout(1500)
                        txt = page.evaluate("() => document.body.innerText || ''")
                        m = re.search(r"Page created\s*[-–—:]?\s*([A-Za-z]+\s+\d{1,2},\s+\d{4})", txt, re.I)
                        if m:
                            created = m.group(1)
                except Exception:
                    pass
                row["page_created"] = created
                row["page_age_months"] = parse_created_months(created)

                # Verdict: mature page (>=6m) OR high-volume active account (>=10 ads), WITH real non-low impressions
                age_ok = (row["page_age_months"] or 0) >= 6.0
                vol_ok = row["page_active_ads"] >= 10
                imp_ok = row["normal_imp_cards"] >= 1
                row["page_quality_pass"] = bool(imp_ok and (age_ok or vol_ok))
            except Exception as e:
                row["error"] = str(e).splitlines()[0][:160]
            rows.append(row)
            print(
                f"{row.get('page_name', row['ad_id']):<26} | created={row.get('page_created','?'):<13} "
                f"| active={row.get('page_active_ads',0):>5} | normal={row.get('normal_imp_cards',0):>2}/{row.get('cards_read',0):<2} "
                f"| pass={row.get('page_quality_pass')}",
                flush=True,
            )
        b.close()
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ad_ids", nargs="*", help="Meta Ad Library IDs")
    ap.add_argument("--from-ads", help="Read candidate ad IDs from ad_library_search.py JSON output")
    ap.add_argument("--limit", type=int, default=20, help="Max unique pages to audit when using --from-ads")
    ap.add_argument("--out", default="page_audit.json")
    a = ap.parse_args()

    ids = list(a.ad_ids)
    if a.from_ads:
        data = json.loads(Path(a.from_ads).read_text())
        seen_p = set()
        for r in data:
            if r.get("kind") == "candidate" and r.get("page") not in seen_p:
                seen_p.add(r.get("page"))
                ids.append(r["id"])
                if len(ids) >= a.limit:
                    break
    if not ids:
        sys.exit("Pass AD_IDs or --from-ads ads.json")

    rows = audit_ids(ids)
    Path(a.out).write_text(json.dumps(rows, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"{len(rows)} pages audited → {a.out}")


if __name__ == "__main__":
    main()
