---
name: ads-affiliate-competitor-analysis
description: "Find and verify affiliate funnels that run on Meta (Facebook/Instagram) ads: an ad that sends traffic to an affiliate's own bridge or presell page whose call to action carries ClickBank affiliate tracking (HopLink, encrypted HopLink, or direct-tracking ?affiliate= link). Starts from the offers (ClickBank marketplace), searches the Meta Ad Library for active ads by exact product phrase, classifies each ad's real destination, reads the landing page's CTA links for affiliate evidence, ranks funnels by longevity, and reports confirmed, suspected and unverifiable funnels with the full chain ad → landing page → CTA → tracking link → sales page. Use when someone wants to spy on affiliate competitors, find proven bridge pages or angles for a ClickBank (or similar network) offer, or model a funnel on one that is already making money."
metadata:
  version: "0.1.0"
  updated: "2026-12-06"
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

1. **Pick offers.** Open the ClickBank marketplace (Top Offers, public, no login). Take offers whose description says they work on Facebook or Meta, with high rank and gravity. Note the product name, vendor ID, sales-page domain and affiliate page. Skip offers whose affiliate page forbids Facebook.
2. **Search the Ad Library by exact phrase.** Country US, all ads, active only, `search_type=keyword_exact_phrase`, the product name in quotes. Add the vendor's swipe headlines (from its affiliate page) as further phrases.
3. **Classify every ad by its real destination** (the `l.php?u=` target of the ad's link, not the display text). Keep only third-party destinations; record the vendor-page and direct-HopLink ads as variants.
4. **Read each candidate landing page.** List its outbound links and their query parameter names; find the CTA (the most repeated outbound link). Check for the evidence in What Counts. Read hrefs; don't click buy buttons, fill forms or open checkouts. Follow one HopLink per page only when you need to see which product it lands on.
5. **Rank.** Active now, days since the ad started, several ads or versions from the same page, the same bridge page across several ads. Treat longevity as a signal, not proof of profit.
6. **Report** (below).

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

Write `affiliate-research/<date>/funnels.md` (in an ads workspace, `<product>/research/affiliate/`):

1. **Confirmed** funnels, best first, one row each: Ad Library URL, page name, start date, days active, format, landing page URL, page type (review, advertorial, quiz, listicle), CTA text, CTA destination, tracking type (plain HopLink, encrypted HopLink, pay link with affiliate, direct tracking), vendor ID or product, evidence, angle in a few words, confidence.
2. **Variants**: vendor-page affiliates and direct-HopLink ads, in one short list.
3. **Suspected** and **unverifiable**, with the reason.
4. **What repeats**: angles, page types, CTA wording, offers that keep showing up. A few lines.

Every claim links to its source (Ad Library URL, landing page URL). Never fill a row you didn't observe. Say how many offers and ads you checked, so a short list reads as a finding, not a failure.
