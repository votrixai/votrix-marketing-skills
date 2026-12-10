#!/usr/bin/env python3
"""Check landing pages for ClickBank affiliate tracking in their calls to action.

For each URL: open it on a phone viewport, inspect both the final redirected URL
and outbound links grouped by host and path (most repeated first: usually the CTA),
and classify the ClickBank evidence. Reads hrefs only by default: never submits
forms or opens checkouts. With --follow, opens an encrypted HopLink or custom
tracker click link (/click, /go, /offers/) once to see the vendor page & tracking.

Usage:
  cb_check.py URL [URL ...] [--follow] [--workers 6] [--out results.json]
  cb_check.py --file urls.txt [--follow]

Evidence classes:
  hoplink           hop.clickbank.net/?affiliate=...&vendor=...           confirmed
  encrypted         <random>.hop.clickbank.net                            confirmed
  paylink           <vendor>.pay.clickbank.net with a filled affiliate    confirmed
  direct            a link with ?affiliate= or ?hop= filled               confirmed (direct tracking)
  redirect-hopid    final URL after redirect has hopId= / hop=            confirmed (tracker/redirect)
  tracker-followed  followed tracker CTA landed on ClickBank hopId/hop    confirmed (tracker CTA)
  script-only       scripts.clickbank.net loaded, no tracked link         suspected
  js-cta-detected   JS postback / button CTA with no static outbound a    suspected (needs click trace)
  other-network     buygoods / digistore24 / maxweb / aff_id= links       not-clickbank (other network)
  none              nothing found                                         none

Needs: pip install playwright && python3 -m playwright install chromium
"""

import argparse
import asyncio
import json
import re
import sys
from collections import OrderedDict
from urllib.parse import parse_qs, urlparse

try:
    from playwright.async_api import async_playwright
except ImportError:
    sys.exit("playwright is missing: pip install playwright && python3 -m playwright install chromium")

PHONE = {
    "viewport": {"width": 390, "height": 844},
    "device_scale_factor": 2,
    "is_mobile": True,
    "has_touch": True,
    "user_agent": (
        "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 "
        "(KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1"
    ),
}
PLACEHOLDER = re.compile(r"^(none|x{3,}|affiliate|your.*|\{.*\}|\[.*\])$", re.I)
OTHER = re.compile(r"buygoods|digistore24|checkout-ds24|maxweb|sellhealth", re.I)
TRACKER_PATH = re.compile(r"(^|/)(click|go|out|offers?|visit|redirect)(/|$)", re.I)

LINKS_AND_SIGNALS = """() => {
  const links = [...document.querySelectorAll('a[href]')].map(a => ({
    href: a.href,
    text: (a.innerText || a.getAttribute('aria-label') || '').trim().slice(0, 40)
  }));
  const html = document.documentElement ? document.documentElement.innerHTML : '';
  const hasPostback = /__doPostBack|__VIEWSTATE|__EVENTTARGET/.test(html);
  const buttons = [...document.querySelectorAll('button, input[type="submit"], [role="button"]')]
    .map(b => (b.innerText || b.value || '').trim().slice(0, 40))
    .filter(Boolean);
  return { links, hasPostback, buttons: buttons.slice(0, 6) };
}"""


def filled(v):
    return bool(v) and not PLACEHOLDER.match(v)


def classify(href):
    u = urlparse(href)
    host, q = u.netloc.lower(), parse_qs(u.query)
    aff = (q.get("affiliate") or q.get("hop") or [""])[0]
    hop_id = (q.get("hopId") or q.get("hopid") or [""])[0]
    if host == "hop.clickbank.net" and filled(aff):
        return "hoplink", (q.get("vendor") or [""])[0]
    if host.endswith(".hop.clickbank.net"):
        return "encrypted", ""
    if host.endswith(".pay.clickbank.net") and filled(aff):
        return "paylink", host.split(".")[0]
    if filled(aff):
        return "direct", host
    if filled(hop_id):
        return "redirect-hopid", host
    if OTHER.search(host) or filled((q.get("aff_id") or [""])[0]):
        return "other-network", host
    return None, ""


async def check(ctx, url, follow):
    page = await ctx.new_page()
    row = {"url": url}
    try:
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)
        await page.wait_for_timeout(2500)
        final_url = page.url
        row.update(final=final_url, title=(await page.title())[:120])
        here = urlparse(final_url).netloc

        payload = await page.evaluate(LINKS_AND_SIGNALS)
        groups = OrderedDict()
        for link in payload["links"]:
            u = urlparse(link["href"])
            if not u.scheme.startswith("http") or u.netloc == here:
                continue
            key = u.netloc + u.path
            g = groups.setdefault(key, {"href": link["href"], "count": 0, "text": link["text"]})
            g["count"] += 1
        ranked = sorted(groups.values(), key=lambda g: -g["count"])
        row["outbound"] = [{"link": g["href"][:200], "count": g["count"], "text": g["text"]} for g in ranked[:8]]

        evidence = []
        # 1. Check final URL after redirect (catches tracker redirects carrying hopId= / hop=)
        f_kind, f_detail = classify(final_url)
        if f_kind in ("hoplink", "encrypted", "paylink", "direct", "redirect-hopid"):
            evidence.append({"type": f_kind, "detail": f_detail, "link": final_url[:200], "cta_text": "(final redirect)"})

        # 2. Check outbound links
        for g in ranked:
            kind, detail = classify(g["href"])
            if kind:
                evidence.append({"type": kind, "detail": detail, "link": g["href"][:200], "cta_text": g["text"]})

        # 3. Follow one encrypted HopLink OR custom tracker CTA (/click, /offers/, /go)
        strong_types = ("hoplink", "encrypted", "paylink", "direct", "redirect-hopid", "tracker-followed")
        if follow:
            enc = next((e for e in evidence if e["type"] == "encrypted"), None)
            if enc:
                p2 = await ctx.new_page()
                try:
                    await p2.goto(enc["link"], wait_until="domcontentloaded", timeout=30000)
                    enc["lands_on"] = urlparse(p2.url).netloc + urlparse(p2.url).path
                except Exception as e:
                    enc["lands_on"] = f"failed: {str(e).splitlines()[0][:120]}"
                await p2.close()
            elif not any(e["type"] in strong_types for e in evidence):
                tracker_cta = next((g for g in ranked if TRACKER_PATH.search(urlparse(g["href"]).path)), None)
                if tracker_cta:
                    p2 = await ctx.new_page()
                    try:
                        await p2.goto(tracker_cta["href"], wait_until="domcontentloaded", timeout=30000)
                        await p2.wait_for_timeout(1500)
                        t_kind, t_detail = classify(p2.url)
                        if t_kind in ("hoplink", "encrypted", "paylink", "direct", "redirect-hopid"):
                            evidence.append({
                                "type": "tracker-followed",
                                "detail": t_detail,
                                "link": tracker_cta["href"][:200],
                                "cta_text": tracker_cta["text"],
                                "lands_on": urlparse(p2.url).netloc + urlparse(p2.url).path,
                            })
                        elif t_kind == "other-network":
                            evidence.append({
                                "type": "other-network",
                                "detail": t_detail,
                                "link": p2.url[:200],
                                "cta_text": tracker_cta["text"],
                            })
                    except Exception:
                        pass
                    await p2.close()

        # 4. Fallback signals: ClickBank script or JS postback / button-only CTA
        scripts = await page.evaluate("() => [...document.scripts].map(s => s.src).filter(Boolean)")
        if not any(e["type"] in strong_types for e in evidence):
            if any("clickbank" in s for s in scripts):
                evidence.append({"type": "script-only", "detail": "scripts.clickbank.net", "link": "", "cta_text": ""})
            elif not ranked and (payload["hasPostback"] or payload["buttons"]):
                detail = "__doPostBack" if payload["hasPostback"] else ", ".join(payload["buttons"][:2])
                evidence.append({"type": "js-cta-detected", "detail": detail, "link": "", "cta_text": ""})

        row["evidence"] = evidence
        strong = [e for e in evidence if e["type"] in strong_types]
        suspected = [e for e in evidence if e["type"] in ("script-only", "js-cta-detected")]
        row["verdict"] = (
            "confirmed" if strong
            else "suspected" if suspected
            else "not-clickbank" if evidence
            else "none"
        )
    except Exception as e:
        row.update(verdict="unverifiable", error=str(e).splitlines()[0][:200])
    await page.close()
    return row


def line(r):
    ev = r.get("evidence") or []
    return f"{r['verdict']:13} {r['url']}  " + "; ".join(
        f"{e['type']}{(':' + e['detail']) if e['detail'] else ''}" + (f" → {e['lands_on']}" if e.get("lands_on") else "")
        for e in ev[:3]
    )


async def run_all(urls, follow, workers):
    sem = asyncio.Semaphore(workers)
    async with async_playwright() as p:
        browser = await p.chromium.launch()

        async def one(u):
            async with sem:
                ctx = await browser.new_context(**PHONE)
                try:
                    r = await check(ctx, u, follow)
                finally:
                    await ctx.close()
                print(line(r), flush=True)
                return r

        rows = await asyncio.gather(*(one(u) for u in urls))
        await browser.close()
    return list(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--file")
    ap.add_argument("--follow", action="store_true", help="open encrypted HopLinks & custom tracker CTAs once")
    ap.add_argument("--out", default="cb_check.json")
    ap.add_argument("--workers", type=int, default=6, help="pages checked at once")
    a = ap.parse_args()
    urls = list(a.urls)
    if a.file:
        urls += [l.strip() for l in open(a.file) if l.strip() and not l.startswith("#")]
    if not urls:
        sys.exit("give URLs or --file")
    rows = asyncio.run(run_all(urls, a.follow, a.workers))
    with open(a.out, "w") as f:
        json.dump(rows, f, indent=2)
    print(f"{len(rows)} pages → {a.out}")


if __name__ == "__main__":
    main()
