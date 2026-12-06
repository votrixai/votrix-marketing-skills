# Step 2 — Ad Research

Find what already works for this offer's buyers, see how competitors' funnels are built, then turn it into genuinely different angles.

| Source | How | Gives |
|---|---|---|
| **Meta Ad Library (main)** | `votrix tools scraper run facebook-ads`, then [scripts/meta_ads.py](../scripts/meta_ads.py) | Every ad a competitor runs: start date, still running, number of versions, copy, landing URL, video or image |
| Competitor funnels | [scripts/funnel_walk.py](../scripts/funnel_walk.py) (Playwright) on the landing URLs | The path behind the ad: presell, redirect, offer, and which network or checkout |
| Organic short video | `content-finder-flow` | TikTok and Instagram videos ranked by performance, with script breakdowns |

Use the scraper, not the official Meta Ad Library API: the API returns non-EU commercial ads only if they reached the EU, and has no landing URL, video file or version count.

Outputs, all in `<product>/research/`:

```text
sources.csv          competitor pages and keywords to sweep
raw/<date>/meta/     scraper output as returned
raw/<date>/funnels/  funnel-walk screenshots and JSON
ads.csv              one row per ad (versions grouped), scored, with status since the last sweep
angle-map.md         hook clusters across advertisers
funnels.md           how each competitor funnel is built
angles.md            the angles to test
```

## 1. List the sources

Write `<product>/research/sources.csv` (from [templates/sources.csv](../templates/sources.csv)):

```csv
type,value,country,note
page,https://www.facebook.com/<competitor-page>,US,main competitor
keyword,sleep gummies,US,category search
```

- **Pages first.** A competitor's page gives every ad that page runs and nothing else. Find pages from the user, from searching the category in the Ad Library, and from keyword sweeps.
- **Keywords fill the gaps:** use the words buyers and advertisers use. Keyword results are noisy; promote advertisers that keep appearing to `page` rows.
- Country: where the offer is sold (`US`, `GB`, `DE`… or `ALL`).

## 2. Sweep

```bash
d=<product>/research/raw/$(date +%F)/meta
python3 scripts/meta_ads.py input <product>/research/sources.csv --limit 50 --active > /tmp/fb-input.json
votrix tools scraper explore facebook-ads                       # check price and fields
votrix tools scraper run facebook-ads --input @/tmp/fb-input.json --max-credits <quote+margin> --out "$d"
python3 scripts/meta_ads.py table <product>/research/raw --out <product>/research/ads.csv
```

Cost, to quote before every run:
- 0.113 credits per ad returned plus 0.0075 per run. `--limit` is per source and may be exceeded by up to ~30, so quote `sources × (limit + 30) × 0.113` as the ceiling.
- The run holds a cap from the balance while it works, at least 150 credits; only actual use is charged. The balance must cover the cap.
- First sweep: up to ~50 per page, 200 ads in total (~23 credits) is plenty.

`--active` keeps only ads still running. Use `--period last7d|last14d|last30d` to fetch only recently started ads (page sources; keyword searches ignore it). Add `--details` for EU reach on ads delivered to the EU (slower).

## 3. Read the table

`ads.csv` has one row per ad, with its versions grouped (`collation_id`). Columns: page, start, days running, active, versions, platforms, countries, format, CTA, title, body, landing URL and domain, video and image URL, Ad Library link, first and last seen, status, score.

What counts:
- **Days running** while still active. Advertisers kill losing ads within days, so an ad running for weeks is paying for itself. Under 7 days proves nothing yet.
- **Versions.** Many versions of one ad means the advertiser keeps investing in it and testing variations of it.
- **The same idea from several advertisers.** One page's long-running ad can be a cheap ad nobody turned off; the same hook run by three advertisers is proven by the market.

Ignore likes, comments and views: the Ad Library has none for ads, and engagement doesn't predict sales. Spend, impressions and reach are empty for commercial ads (reach exists only for ads delivered to the EU, with `--details`); never score on them.

`score` combines days running (capped) and versions with the weights in `research-weights.json` (product folder first, then the ads workspace). It ranks, it doesn't decide.

**Video and image URLs expire** (signed Meta CDN links, typically within days). Download the ones you will study or reuse right away:

```bash
python3 scripts/meta_ads.py download <product>/research/ads.csv --top 15 --out <product>/research/raw/$(date +%F)/media
```

## 4. Map the hooks

Read the top ads (body, title, first lines; watch the top videos' first 3 seconds) and group them by **idea**, not wording: the pain called out, the promise, the mechanism, the proof, the hook type. Write `<product>/research/angle-map.md`, one section per cluster:

```markdown
## C03 — "3 AM waking" call-out
Advertisers: 4 (BrandA, BrandB, …)    Ads: 11    Longest running: 63 d    Most versions: 9
Hook type: direct call-out           Pocket: wakes at 3 AM, can't fall back asleep
Offers it sends to: brand-a.com, offer-network.example
Examples: <ad_archive_id> (63 d, 9 versions), …
Notes: all open on a close-up of a phone clock
```

Rank clusters by advertisers × days running. A big cluster is a proven angle (compete with a sharper hook or a different pocket); an angle nobody runs is a gap or a dead end, and only a test tells which.

## 5. Walk the competitor funnels

For the top landing domains, follow the click path:

```bash
python3 scripts/funnel_walk.py --from-csv <product>/research/ads.csv --top 10 \
  --out <product>/research/raw/$(date +%F)/funnels
```

It opens each landing URL on a phone viewport, records every redirect (JavaScript ones too), takes a full-page screenshot, lists the page's outbound links, and follows the main CTA one step (`--depth 2` by default). It records checkout links without opening them and never fills forms.

Write `<product>/research/funnels.md`, one entry per competitor: the chain (ad → presell → go → offer), the page type and angle at each step, the offer domain or affiliate network, the price and guarantee shown, and what the presell does that ours should match or beat. Feed it to `ads-funnel-pages`.

## 6. Organic videos and breakdowns

Run `content-finder-flow` for organic TikTok and Instagram videos in the category; it searches, ranks by performance, downloads, transcribes and breaks down each video.

```bash
cat > <product>/research/flow-brief.md <<'EOF'
Category or competitors: <search terms buyers use, competitor brands/accounts>
Market: US        Platforms: tiktok, instagram        Count: 20
Length: 8-75 s    Formats: any
Notes: <product, what to avoid>
EOF
votrix flow ask content-finder-flow - --no-wait < <product>/research/flow-brief.md     # record the session id in state
votrix flow wait <session> --out <product>/research/raw/$(date +%F)/organic
```

Organic shows what the audience watches; ads show what sells. A hook that is both in a big ad cluster and among top organic videos is the strongest signal. For a Meta ad picked as a reference video, ask the same session for its breakdown, attaching the downloaded file with `--file`.

Reference videos for `ugc-clone-flow`: prefer long-running ads with many versions (proven to sell), then top organic videos. Keep the structure and pacing; rewrite the script for our product and pocket, and never reuse the competitor's words, people or footage.

## 7. Turn them into angles

Most "tests" are one ad with different words ("If you can't sleep, watch this" / "Struggling to sleep? You need this"). Real tests change **who** the ad is for and **how** it opens.

1. List the **audience pockets** the research shows: a specific situation, not a demographic alone. For a sleep product: wakes at 3 AM; women over 40 whose sleep changed; tried melatonin and wakes up groggy; lies awake with a racing mind.
2. For each pocket, pick **hook types** to test: first-person confession, direct call-out, authority introduction, myth-busting, before/after story, demonstration, us-vs-them.
3. Pick the reference ad or video whose structure fits each pocket × hook.
4. Write `<product>/research/angles.md`: one row per angle — id (`A01`…), pocket, hook type, first line, the belief the ad must create, the proof it can use, the evidence (cluster ids, ad ids, organic videos), the reference video, the page it should land on.

## 8. Check they are really different

Before briefs go to creatives, review the whole set as an outsider: are the hooks genuinely different, or the same idea reworded? Do they reach different pockets and avatars? Mark pairs that are too close and change one (new pocket or new hook type), not just new words. Use your own judgement over any single rule.

**Checkpoint:** the user approves `angles.md`. Each approved angle gets a row in `<product>/hypotheses.csv` (prediction, metric, threshold) before launch.

## Refresh

Competitors change their ads every week. Re-sweep the same `sources.csv` on a schedule the user picks (weekly is typical) with their own scheduler:
- **Full active sweep** (`--active`): `table` compares it with the previous sweep and marks each ad `new`, `running`, `stopped` (now inactive) or `missing` (not returned; it stopped, or fell past `--limit`). What stopped failed; what keeps running is proven; what is new is what competitors are testing now.
- **Cheaper, new ads only** (`--period last7d`): shows what competitors started testing, but not what stopped.

Add new clusters to `angle-map.md` and note the date. Never copy a competitor's ad; use what it proves.
