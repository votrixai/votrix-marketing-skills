# Affiliate Competitor Analysis Skill

Finds affiliate funnels that are running on Meta ads right now: **ad → the affiliate's own bridge page → CTA with ClickBank affiliate tracking → the offer's sales page**. Works from the offer to the ad, so every result maps to a known product and carries its evidence.

| Step | How |
|---|---|
| Pick offers | ClickBank marketplace Top Offers whose vendors say they work on Facebook |
| Find ads | Meta Ad Library, exact product phrase, US, active only (`scripts/ad_library_search.py`, headless; or Chrome, or the Votrix `facebook-ads` scraper) |
| Classify | Each ad's real destination: third-party page, vendor page, or direct HopLink |
| Verify | Read the landing page's CTA links: plain HopLink, encrypted HopLink, pay link or direct tracking with an affiliate ID (`scripts/cb_check.py` without a browser) |
| Rank | Active, long-running, several ads from the same page, sub-tracking in the CTA |
| Report | Confirmed, variants, suspected and unverifiable funnels with source links |

## Install

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-affiliate-competitor-analysis
pip install playwright && python3 -m playwright install chromium   # for the headless scripts
```

## Try

- *"Find 10 affiliate funnels on Facebook for ClickBank offers that are still running."*
- *"Who is running bridge pages for <offer> on Meta, and which one has run longest?"*
