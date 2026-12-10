# Affiliate Competitor Analysis Skill

Finds affiliate funnels that are running on Meta ads right now: **ad → the affiliate's own bridge page → CTA with ClickBank affiliate tracking → the offer's sales page**. Works from the offer to the ad, so every result maps to a known product and carries its evidence.

| Step | How |
|---|---|
| Pick offers | ClickBank marketplace Top Offers whose vendors say they work on Facebook, recording public EPC |
| Find ads | Meta Ad Library, exact product phrase, US, active only (`scripts/ad_library_search.py`, headless; or Chrome, or the Votrix `facebook-ads` scraper) |
| Classify | Each ad's real destination: third-party page, vendor page, or direct HopLink |
| Verify | Read CTA links, final redirect `hopId=`, custom tracker `/click` redirects, and JS postback CTA signals (`scripts/cb_check.py --follow`) |
| Score & Tier | 3-Filter Matrix: longevity & volume × front-end EPC break-even CPC (`EPC × 0.30`) × Meta fresh-account safety → Tier 1 / Tier 2 / Skip |
| Report | Tiered V1 shortlist, confirmed funnels, variants, suspected/unverifiable, and cumulative `funnels-master.json` + `funnels-master.csv` |

## Install

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-affiliate-competitor-analysis
pip install playwright && python3 -m playwright install chromium   # for the headless scripts
```

## Try

- *"Find 10 affiliate funnels on Facebook for ClickBank offers that are still running."*
- *"Who is running bridge pages for <offer> on Meta, and which one has run longest?"*
