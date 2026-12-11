---
name: ads-affiliate-funnel-pages
description: "Build fast, compliant, direct-response affiliate bridge pages (presell, advertorial, buying guide) and noindex redirect hops for paid traffic (Meta, TikTok, Native) sending clicks to ClickBank, BuyGoods, Digistore24 or similar affiliate offers. Deliberately decoupled from `website-builder`: plain static HTML/CSS (<25 KB), mobile-first (390px), zero animation frameworks, zero AI full-page design drafts, V1 article-first (video reserved for V2 split tests), robots.txt + noindex blocked from search, modeled on proven long-running competitor bridges from `ads-affiliate-competitor-analysis`. Reuses `ads-funnel-pages` tracking/go-page primitives and `votrix-cli` deploy. Use when building or modeling an affiliate bridge page, advertorial, presell, or go/redirect hop for paid affiliate traffic. Do NOT use for brand websites, B2B lead forms, Shopify/DTC stores, or SEO content sites — use `ads-funnel-pages` + `website-builder` instead."
metadata:
  version: "0.1.4"
  updated: "2026-12-11"
---

# Ads Affiliate Funnel Pages

Build direct-response affiliate bridge pages whose **only job** is to bridge cold ad traffic into the vendor's sales page / VSL with high Bridge CTR and full click-ID attribution.

**Do NOT route affiliate bridge pages through `website-builder`.** Brand-site rules (GSAP/Lenis motion, full-page AI design drafts, heavy hero visuals, icon-card grids, SEO passes) hurt affiliate bridge CTR, slow mobile load times, and waste credits. Plain, editorial, fast-loading pages win in direct response.

## Companion Skills (Reused, Not Duplicated)

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-funnel-pages
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
```

- **Tracking & UTM/ClickID passthrough:** reuse `ads-funnel-pages` → `references/tracking.md` (`visit → presell_cta_click → go_redirect`).
- **Go / redirect hop:** start from `ads-funnel-pages` → `templates/go.html` so destination offers or tracker click URLs can rotate without editing the bridge page or live ads.
- **Deploy, domains & image hosting:** `votrix-cli` (`votrix tools site deploy`, `site domain add`, `site track`, `files publish`).

## Core Affiliate Rules

1. **You control only two things: the ad and the bridge/squeeze page.** The vendor's VSL / sales page closes the sale. Never turn the bridge into a full sales page or spoil the VSL's mechanism, price tiers, or reveal. Warm the visitor, answer immediate skepticism, and push the click.
2. **V1 is always an article; video is for V2 split tests.** Ship a fast text + 1–2 image bridge first (editorial advertorial or disclosed buying guide). Do not add explainer videos in V1. Only build a video-teaser bridge when split-testing against a live V1 baseline.
3. **Match the consensus layout, art style, AND core buyer pain points of the longest-running winners (never copy exact words).** Read `<product>/research/affiliate/funnels.md` (or `affiliate-research/funnels-master.json`) and inspect the 2–3 longest-running competitor ads and bridges for that offer (plus ad comments, reviews, or the vendor VSL for real buyer wording). When multiple long-running campaigns converge on a similar bridge/squeeze layout and pain angle, treat that as the proven low-friction pattern: closely match its **layout, pain-point-first opening, section pacing, and visual/art style** (color palette, typography weight, highlight treatment, CTA contrast, imagery style) to minimize friction and maximize Bridge CTR — while writing **100% original wording** (never copy exact copy), using original/newly sourced visuals, and keeping a clean neutral domain.
4. **Zero SEO & strict domain isolation.**
   - Use **one dedicated domain per offer** (do not stack unrelated offers as paths under the same domain), do not share the same Meta Pixel or GA ID across unrelated offers, and prefer wildcard SSL (`*.domain.com`) so `crt.sh` certificate logs do not expose subdomains.
   - Every bridge host and `go.` host ships both `<meta name="robots" content="noindex, nofollow">` in `<head>` AND `robots.txt` (`User-agent: *\nDisallow: /`) from [templates/robots.txt](templates/robots.txt). Never run keyword research or SEO passes on affiliate bridge pages.
5. **One ad angle = one bridge above-the-fold.** Keep the page skeleton reusable across variants; swap the headline, subheadline, and hero image so the first screen reads like the exact next sentence after the ad.
6. **Own the asset when possible.** Include a lightweight, non-blocking email opt-in (below the fold or on a squeeze variant) and your own Meta Pixel on the bridge, since affiliate networks do not share buyer contact data.

## Pick a Template (No Paid Design Drafts)

Read [references/templates-guide.md](references/templates-guide.md) and choose one of the two industry-standard DR skeletons:

- **Clean Guide** ([templates/clean-guide.html](templates/clean-guide.html)) — default, safest for Meta review. Disclosed 3-minute buying guide (modeled on Wellnook Health). Best for health, supplements, oral/sleep/wellness offers on fresh or strict ad accounts.
- **Classic Advertorial** ([templates/classic-advertorial.html](templates/classic-advertorial.html)) — stronger curiosity hook. Single-column editorial story with yellow-highlighted subheadline and teaser image (modeled on Peter Pete). Best for self-help, digital audio, VSL/mechanism offers, and curiosity-led hooks.

Skip `gpt-image-2.6` full-page design mockups. At most 1–2 lightweight WebP images per page (product image or editorial visual, `< 150 KB` each).

## Build Flow

1. **Read context:** `<product>/brief.md`, `<product>/state.json`, and the benchmark bridge in `<product>/research/affiliate/funnels.md` (or `affiliate-research/funnels-master.json`).
2. **Plan host & paths** in `<product>/funnel/funnel.md` (under 20 lines):
   - Presell host: neutral publication name (`en.<domain>`, `guide.<domain>`, never `offer.`, `deal.`, `promo.`, `buy.`, `aff.`).
   - Paths: one path per ad angle (`/a1`, `/a2`, …) sharing one CSS/layout skeleton.
   - Go host: `go.<domain>` using `ads-funnel-pages` → `templates/go.html` pointing to the tracker click URL or HopLink with `tid` passthrough.
3. **Write `<product>/funnel/pages/<angle>.md`:** benchmark reference, top buyer pain points & objections (from competitor ads, bridges, comments, or reviews), exact ad hook matched, pain-first headline, 3–4 short body blocks, CTA text, disclosures, and exact outbound target.
4. **Build in `<product>/sites/<host>/site/`:**
   - Copy the chosen HTML template + [templates/robots.txt](templates/robots.txt) + minimal legal pages (`privacy.html`, `terms.html`, `contact.html`).
   - Inline CSS (keep total HTML `< 25 KB`, zero external animation/UI frameworks, system font stack for instant mobile render).
   - Wire `data-track="presell_cta_click"` on every CTA and include the query-string passthrough script (`utm_*`, `tid`, `clickid`, `fbclid` forwarded to `go.` / tracker).
5. **Run the 6-Point DR Mobile QA (before showing or deploying):**
   Run [scripts/qa_bridge.py](scripts/qa_bridge.py) (uses local Playwright, 0 credits) and visually open every saved `390×844` screenshot:
   ```bash
   python3 scripts/qa_bridge.py --bridge-dir <product>/sites/en/site --paths /a1 /a2 /a3 --go-dir <product>/sites/go/site --out <product>/qa
   ```
   Confirm all 6 checks pass:
   - **Above-the-fold completeness (390px):** Advertisement/Advertorial label, hook-matched headline, hero image, and first high-contrast CTA button fit cleanly on mobile with zero horizontal overflow.
   - **Speed & weight:** Static HTML `< 25 KB`, zero GSAP/Lenis/heavy animation libraries, compressed WebP images.
   - **Single conversion goal:** No top nav menu, no distracting outbound links; every CTA routes to `go.` or the tracker.
   - **Parameter passthrough:** `?utm_source=meta&utm_content=qa_test&tid=qa123` survives on CTA links and through `go/index.html` to the final target URL.
   - **Compliance:** Top `Advertisement`/`Advertorial` label, affiliate & non-medical/financial footer disclaimers, working Privacy/Terms/Contact pages, zero cure/disease/guaranteed-result claims, **no FDA/government-style badges or logos**, **no deceptive quiz/button CTAs** (e.g. a "No, Not Needed" option hard-redirecting to a sales HopLink), and identical content for bots and humans (no cloaking).
   - **Search blocked:** `<meta name="robots" content="noindex, nofollow">` present AND `/robots.txt` returns `Disallow: /` on both bridge and `go.` hosts.
6. **Deploy & test live:** deploy with `votrix tools site deploy` (quote any paid credits first if applicable), verify events arrive via `votrix tools site track events`, and log the live URLs in `<product>/state.json` and `workspace/log.md`.

## Output Links

When handing over a preview or live URL, place the complete browser URL on its own line in a plain-text code block (or `file:///` URI for a local preview), and include the mobile screenshot paths checked.
