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

`scripts/cb_check.py` does steps 3–4 for a list of URLs with Playwright, without a browser extension.

## 5. Rank

1. Active now and started 60+ days ago.
2. Several ads, or several versions, from the same page or to the same bridge page.
3. Sub-tracking in the CTA (`traffic_source`, `campaign`, `creative`, `ad`, `tid`): a working media-buying setup.
4. Newer funnels (under 30 days) go below, marked as "testing".

## 6. Next Round

Swipe headlines from the vendor's affiliate page often appear word for word in affiliate ads; search them as exact phrases too. Sibling ads from a confirmed page (open the page's other ads in the Ad Library) often reveal more bridge pages for other offers.
