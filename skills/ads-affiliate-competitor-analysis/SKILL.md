---
name: ads-affiliate-competitor-analysis
description: "Find, verify, and tier profitable affiliate funnels running on Meta (Facebook/Instagram) ads: an ad sending traffic to an affiliate's own bridge or presell page whose CTA carries ClickBank (or similar network) affiliate tracking (HopLink, encrypted HopLink, JS postback / tracker redirect, or direct ?affiliate= link). Starts from ClickBank Top Offers (recording public EPC), searches the Meta Ad Library by exact product phrase, classifies each ad's real destination, verifies CTA & redirect-chain tracking evidence, scores offers across three filters (longevity & volume, front-end EPC break-even CPC headroom, and Meta fresh-account safety), and outputs a Tier 1 / Tier 2 / Skip V1 shortlist ready for `ads-affiliate-funnel-pages`. Use when spying on affiliate competitors, picking which affiliate offer to test first on paid traffic, or finding compliant long-running bridge pages to model."
metadata:
  version: "0.2.2"
  updated: "2026-12-12"
---

# Affiliate Competitor Analysis

Find affiliates who buy Meta ads, send the click to **their own bridge page**, and pass it to a ClickBank offer with **their affiliate ID** in the link. A funnel like that, still active after months, is the closest public signal that an angle, a page and an offer make money together.

Work **from the offer to the ad**, not from the ad to the offer. Searching ads by niche or by "clickbank" mostly finds noise or ads that link straight to a HopLink and die in days.

## What Counts

| Ad's destination | What it is | Counts? |
|---|---|---|
| A third-party page whose CTA goes to `hop.clickbank.net/?affiliate=…&vendor=…` | Affiliate bridge page, plain HopLink | **Confirmed** |
| A third-party page whose CTA goes to `<random>.hop.clickbank.net` | Affiliate bridge page, encrypted HopLink | **Confirmed** |
| A third-party page whose CTA goes to `<vendor>.pay.clickbank.net` with a filled `affiliate` parameter | Bridge page sending straight to the order form | **Confirmed** |
| A third-party page whose CTA goes to the vendor's site with `?affiliate=<id>` or `?hop=<id>` | Bridge page, ClickBank direct tracking | **Confirmed** |
| The vendor's own page (a presell such as `/text.php`) with `?affiliate=<id>` in the ad link | Affiliate using the vendor's page: no own bridge | Note it as a variant, not a bridge funnel |
| `hop.clickbank.net` directly in the ad | Direct linking: no bridge page | No |
| The vendor's site without an affiliate parameter | The vendor's own ad | No |
| A ClickBank checkout with no affiliate parameter, or another network (BuyGoods, Digistore24, MaxWeb) | Not evidence of a ClickBank affiliate | No |
| A tracker or cloaked redirect you cannot follow, a page that shows a different "safe" page | Can't see the CTA | **Unverifiable** |
| A third-party page that names the product but whose CTA you could not read | | **Suspected** |

A checkout page alone never proves an affiliate. The evidence is the affiliate ID or the HopLink in the CTA.

## Method

Full steps, search URLs and the page-reading snippets: [references/method.md](references/method.md).

1. **Pick offers (with EPC).** Open the ClickBank marketplace (Top Offers, public, no login). Take offers whose description says they work on Facebook or Meta, with high rank and gravity. Record the product name, vendor ID, **public EPC**, sales-page domain and affiliate page. Skip offers whose affiliate page forbids Facebook.
2. **Search the Ad Library by exact phrase.** Country US, all ads, active only, `search_type=keyword_exact_phrase`, the product name in quotes. Add the vendor's swipe headlines (from its affiliate page) as further phrases.
3. **Classify every ad by its real destination** (the `l.php?u=` target of the ad's link, not the display text). Keep only third-party destinations; record the vendor-page and direct-HopLink ads as variants.
4. **Read each candidate landing page (including redirect & dynamic CTAs).** List outbound links and query parameter names, check the **final URL after redirect** for `hopId=` / `hop=` / `affiliate=`, and check for the evidence in What Counts. Never submit personal data or open checkouts. For high-longevity (20+ days) or multi-ad candidates where static `a[href]` returns `none` or `suspected`, follow one informational CTA (custom tracker `/click` or JS postback button like `__doPostBack`) in headless Chromium — top media buyers frequently hide HopLinks behind trackers or JS buttons. Also note whether the bridge has an email opt-in.
5. **Score & tier offers using the 3-Filter Matrix (do NOT rank by days alone).** Longevity alone misleads: a 98-day funnel on a `$0.19` EPC offer only works via backend email lists or private payouts, and a 60-day funnel on a lookalike domain with medical cure claims will burn a fresh Meta account. Always cross-check all three filters before recommending what to test:
   - **Filter 1 — Longevity, Page Maturity & Real Impressions (excluding zombies):** active 20–60+ days, **zero `Low impression count` / `Impressions: <100` badge**, AND verified Page quality via [scripts/page_audit.py](scripts/page_audit.py): **Facebook Page created >= 6 months ago** (survived long-term Meta review) OR a newer page actively scaling **>= 10 active ads** with healthy non-low impressions. Do NOT treat a 2-week-old page running 1–5 mostly `<100`-impression ads as a proven winner. Also check real sub-tracking (`tid`, `traffic_source`, `campaign`, `creative`, `ad`).
   - **Filter 2 — Front-End EPC Headroom (`EPC × 0.30 > CPC`):** compute break-even CPC at a 30% Bridge CTR (`public EPC × 0.30`) and compare against typical Meta CPC (`$0.50–$1.50`). Flag low-EPC long-runners (e.g. `< $0.80` EPC / `< $0.25` break-even CPC) as backend-dependent — do not recommend them as a first cold-traffic test.
   - **Filter 3 — Meta Fresh-Account Safety:** inspect competitor domains and copy. Demote offers whose long-runners rely on **lookalike official domains** (e.g. `eng-us-<brand>.com`) or **high-risk medical/cure/weight-loss claims** (prostate, tinnitus, aggressive fat-loss). Prioritize digital/audio offers, physical household goods, or mild wellness offers that already have clean, disclosed buying-guide benchmarks.
6. **Report & hand off** (below). Feed Tier 1 picks and their benchmark bridge screenshots directly into `ads-affiliate-funnel-pages`.

When the offer has no candidates, move to the next offer rather than widening the search to the whole niche.

## The Best Example Pattern

The strongest result has all three:
- **Its own bridge page**: a review or "closer look" article on the affiliate's domain, with one CTA such as "Watch the official presentation".
- **Real affiliate tracking in the CTA**: an encrypted HopLink with the affiliate's own sub-tracking parameters (traffic source, campaign, creative, ad), so you know it is a working media-buying setup, not a test.
- **Long-running and still active**: started months ago and still running, often with sibling ads.

Example found while building this skill: an ad for an alternative-energy offer, running for over three months and still active, sends to a review-style page whose single CTA is an encrypted HopLink tagged with `traffic_source`, `campaign`, `creative` and `ad`. Lead every report with funnels like this one.

## What Didn't Work (don't repeat it)

- **Searching ads for "clickbank" or "hop.clickbank.net".** The Ad Library does match link URLs, but it returns ads that link straight to a HopLink, with no bridge page. Most stop within 1–20 days.
- **Starting from source-code search** (PublicWWW, urlscan.io for pages that load `hop.clickbank.net`). It finds affiliate pages, but they rarely map back to an ad: ads often go through a tracker or cloaked domain, and the Ad Library's keyword search is not exact on domains (`something.pages.dev` matches every `pages.dev` ad).
- **Niche-wide sweeps** ("weight loss", "manifestation") cost scraper credits for hundreds of irrelevant ads.

## Tools

- **Headless, in the background (default):** [scripts/ad_library_search.py](scripts/ad_library_search.py) searches the Ad Library by exact phrase in headless Chromium (no login, no visible browser) and lists each ad's real destination, classified; [scripts/cb_check.py](scripts/cb_check.py) then reads every candidate page's CTA and classifies the evidence. Free. Run both in the background for a round of offers, then review the confirmed rows by hand: drop any whose landing page is really the vendor's own site.
- **Chrome** (Claude in Chrome), for a few pages that need a closer look. Its page-scripting tool hides query-string values, so read parameter **names** and value **lengths** (an `affiliate` of 7 characters, not a placeholder), and `vendor` codes where shown.
- **Votrix `facebook-ads` scraper**, when headless pages are blocked: the same exact-phrase, active-only Ad Library URLs as input (quote the cost first; see the `votrix-cli` skill).
- Never bypass logins or bot checks, submit personal data, or start a purchase.

## Report

Write `affiliate-research/<date>/funnels.md` (in an ads workspace, `<product>/research/affiliate/`), and maintain a cumulative deduplicated master store (`affiliate-research/funnels-master.json` as the agent source of truth + flat `funnels-master.csv` exported from it for human review):

1. **V1 Test Recommendation (lead with the decision):** group offers into **Tier 1 (Best V1 Tests)**, **Tier 2 (Secondary)**, **Skip on Fresh Accounts (Low EPC or High Ban Risk)**, and **Too New (<20 days)** using the 3-Filter Matrix (longevity/volume, public EPC & 30%-CTR break-even CPC, Meta compliance/domain risk). Include a short ready-to-share summary explaining why the Tier 1 picks beat other long-running offers.
2. **Confirmed** funnels, best first, one row each: Ad Library URL, page name, start date, days active, ads to page, landing page URL, page type (buying guide, advertorial, video teaser, quiz), CTA text & mechanism (static href, tracker redirect, JS postback), tracking type, vendor ID / final offer (note any tracker offer-swap), public EPC, email opt-in (yes/no), angle, confidence.
3. **Variants**: tracker redirects to vendor (`hopId=` in final URL), vendor-page affiliates, direct-HopLink ads, and other-network bridges (BuyGoods, Digistore24).
4. **Suspected** and **unverifiable**, with the reason.
5. **What repeats**: angles, compliant vs risky hooks, page types, CTA wording, and benchmark bridge screenshots ready to pass to `ads-affiliate-funnel-pages`.

Every claim links to its source (Ad Library URL, landing page URL). Never fill a row you didn't observe. Say how many offers and ads you checked, so a short list reads as a finding, not a failure.
