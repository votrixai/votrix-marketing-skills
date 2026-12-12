# Method in Detail

## 1. Pick Offers

ClickBank marketplace, public: `https://accounts.clickbank.com/marketplace.htm` → **Top Offers** (sorted by rank). Each listing shows the description, gravity, average $ per conversion, CVR, EPC, and links to the affiliate page and sales page.

Take 3–5 offers per round:
- The description names Facebook, Meta or "cold traffic" ("crushes on Facebook", "scaling hard on Fb"). Those vendors expect Meta affiliates.
- High rank and gravity (many affiliates selling recently).
- Different niches, so one blocked niche doesn't empty the round.

Per offer, note: product name as written in ads, vendor ID (shown later in plain HopLinks as `vendor=`), sales-page domain, affiliate page URL (often `<domain>/affiliates` or `/aff`). On the affiliate page, look for swipe ad copy and headlines (exact phrases to search) and whether Facebook traffic is allowed.

## 2. Search the Ad Library

Active ads, US, exact phrase:

```text
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=%22<product name>%22&search_type=keyword_exact_phrase&media_type=all
```

Use `active_status=all` only to study history; the report leads with active ads. Results load as you scroll; scroll to the end before reading.

**In Chrome**, read every ad card's ID, page name, start date and real destination with this snippet (javascript tool on the results page):

```js
(() => {
  const out = [], seen = new Set();
  for (const n of [...document.querySelectorAll('div')].filter(d => /^Library ID: \d+$/.test((d.innerText || '').trim()))) {
    const id = n.innerText.trim().split(': ')[1];
    if (seen.has(id)) continue; seen.add(id);
    let card = n;
    for (let i = 0; i < 12 && card; i++) { card = card.parentElement; if (card && card.querySelector('a[href*="l.php"]')) break; }
    const t = (card || n).innerText, a = card && card.querySelector('a[href*="l.php"]');
    let dest = '', params = '', aff = 0;
    if (a) { try { const u = new URL(new URL(a.href).searchParams.get('u'));
      dest = u.hostname + u.pathname;
      params = [...u.searchParams.keys()].filter(k => k !== 'fbclid').join(',');
      aff = (u.searchParams.get('affiliate') || u.searchParams.get('hop') || '').length; } catch (e) {} }
    const L = t.split('\n').filter(x => x.trim()), i = L.indexOf('Sponsored');
    out.push({ id, start: (t.match(/Started running on ([^\n]+)/) || [])[1], page: L[i - 1], dest, params, aff });
  }
  return { count: (document.body.innerText.match(/~?[\d,]+ results?/) || ['none'])[0], ads: out };
})()
```

**Without a browser**, put the same URLs in the `facebook-ads` scraper input (`urls`, `scrapePageAds.activeStatus: "active"`, a `limitPerSource` of 30); each item's `snapshot.link_url` is the destination. Quote the cost first (about 0.11 credits per ad).

## 3. Classify Destinations

| `dest` host | Class |
|---|---|
| The vendor's sales domain, `aff` > 0 | Variant: affiliate on the vendor's page (direct tracking) |
| The vendor's sales domain, no affiliate parameter | The vendor's own ad: drop |
| `hop.clickbank.net` or `*.hop.clickbank.net` | Variant: direct HopLink, no bridge |
| `fb.me`, `facebook.com`, app stores, shops unrelated to the product | Drop |
| Anything else | **Candidate bridge page** |

## 4. Read a Landing Page

Open the candidate (as a visitor would; a phone viewport is closer to Meta traffic) and run:

```js
(() => {
  const c = {};
  [...document.querySelectorAll('a[href]')].forEach(a => { try {
    const u = new URL(a.href); if (u.hostname === location.hostname) return;
    const k = u.hostname + u.pathname;
    c[k] = c[k] || { n: 0, params: [...u.searchParams.keys()].join(','),
      aff: (u.searchParams.get('affiliate') || u.searchParams.get('hop') || '').length,
      vendor: u.searchParams.get('vendor'), text: (a.innerText || '').trim().slice(0, 30) };
    c[k].n++; } catch (e) {} });
  const html = document.documentElement.outerHTML;
  return { page: location.hostname + location.pathname, title: document.title.slice(0, 80),
    out: Object.entries(c).sort((a, b) => b[1].n - a[1].n).slice(0, 6),
    clickbankScript: [...document.scripts].some(s => /clickbank/.test(s.src)),
    mentions: { hop: /hop\.clickbank\.net/.test(html), clickbank: /clickbank/i.test(html),
      buygoods: /buygoods/i.test(html), digistore: /digistore/i.test(html) } };
})()
```

The top outbound link is usually the CTA. Then apply the table in SKILL.md → What Counts:
- `hop.clickbank.net` with `affiliate` and `vendor`: confirmed; the vendor code names the product.
- `<random>.hop.clickbank.net`: confirmed. To see the product, open that one link once; it redirects to the vendor's page with a `hopId`. Don't go further.
- `<vendor>.pay.clickbank.net` with `affiliate` filled (length > 0, not `none`, `xxxxx` or a `{token}`): confirmed.
- Only `scripts.clickbank.net/hop.min.js` on the page and no tracked link: suspected.
- BuyGoods, Digistore24 or other networks: not ClickBank; note and drop.

If the page shows nothing about the product (a cooking blog, a news front page), it may be cloaked: mark unverifiable.

`scripts/cb_check.py` does steps 3–4 for a list of URLs with Playwright, without a browser extension. With `--follow`, it also inspects `final` redirect URLs for `hopId=` / `hop=` / `affiliate=` and traces custom tracker click links (`/click`, `/go`, `/offers/`) plus flags JS postback CTAs (`__doPostBack` / button-only pages) so long-running media buyers are not misclassified as `none`.

For any high-priority candidate (running 20+ days or 3+ active ads) that still shows `js-cta-detected` or `none`, open it in headless Playwright, capture a `390×844` mobile screenshot, inspect rendered buttons/forms, and click one informational CTA (never submit personal data or enter checkout) to record the HTTP 302 / final vendor URL and compare the final offer title against the ad (catching tracker offer swaps).

## 5. Score & Tier for V1 Testing (3-Filter Matrix)

Never rank by days active alone. Combine three filters to separate offers you can actually profit on with a fresh Meta account from traps:

1. **Longevity, Page Maturity & Real Impressions (filter out `<100` zombies & throwaway pages):** active 20–60+ days with **no `Low impression count` / `Impressions: <100` label** (`ad_library_search.py` excludes `<100`-impression ads by default and records `creative_ads`), AND run `scripts/page_audit.py` on top candidates to verify **Facebook Page age >= 6 months** OR **>= 10 active ads on the Page** with healthy non-low impression cards. A 1–2 month old page running a few mostly `<100`-impression ads is a test/throwaway account, not a benchmark whale. Also record sub-tracking parameters (`tid`, `traffic_source`, `campaign`, `creative`, `ad`).
2. **Front-End EPC Headroom:** compute break-even CPC at a 30% Bridge CTR (`public EPC × 0.30`). Compare against realistic US Meta CPC (`$0.50–$1.50`).
   - Strong headroom: public EPC `>= $1.20` (break-even CPC `>= $0.36`, where a strong bridge beats public average).
   - Tight / backend-dependent: public EPC `< $0.80` (e.g., `$0.74` → `$0.22`, `$0.19` → `$0.06`). Long-running funnels here usually monetize via email backends or private CPA bumps, not cold front-end clicks.
3. **Meta Fresh-Account Safety:** inspect the winning competitors' domains and hooks.
   - **Green (best for V1):** non-ingestible digital/audio offers, physical household goods, or mild wellness offers already running clean, disclosed buying-guide bridges (`Advertisement` label, neutral review domain, no cure claims).
   - **Red (skip on fresh accounts):** offers whose long-running affiliates rely on lookalike official domains (`eng-us-<brand>.com`, `<brand>sale.com`) or high-risk medical/cure/weight-loss claims (prostate, tinnitus, aggressive fat loss).

Assign every checked offer to one bucket in the report:
- **Tier 1 (Launch V1 First):** passes longevity/volume + strong EPC headroom (or physical/zero-ban-risk backup) + clean compliant benchmark.
- **Tier 2 (Secondary):** long-running but tighter EPC or requires careful angle framing.
- **Skip on Fresh Accounts:** low front-end EPC math or lookalike/high-risk medical dependency.
- **Too New (<20 days):** watch only; insufficient longevity signal.

## 6. Next Round

Swipe headlines from the vendor's affiliate page often appear word for word in affiliate ads; search them as exact phrases too. Sibling ads from a confirmed page (open the page's other ads in the Ad Library) often reveal more bridge pages for other offers.
