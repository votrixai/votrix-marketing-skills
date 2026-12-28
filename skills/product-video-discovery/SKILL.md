---
name: product-video-discovery
description: "Find products and shoppable video references on TikTok and Instagram Reels from a niche, audience problem, SKU or example account. Use for 选品发现、按受众画像找对标账号、搜带货视频、竞品扩展 and collecting comparable post data for later evaluation."
metadata:
  version: "0.2.0"
  updated: "2026-12-27"
---

# Product Video Discovery

Build a traceable pool of product ideas and creative references. Return the pool when discovery is the entire request. For an existing dataset that needs ranking, use product-video-eval directly.

## Choose a search path

Use the requested market, language, platform, recency and goal. Keep an existing SKU fixed when the user wants new angles for it. For a new category, search both the shopper problem and the physical product. For an existing example, look for other sellers of the product and other products using the same narrative device. Keep those searches distinct.

### When the brief targets a specific audience

Use `video-audience-analysis` for the shared evidence format. Keep the target tied to the actual buyer problem. For example, Pawket Finds can compare pet owners asking about rain suit fit without imposing a recurring dog, a presenter or a women's fashion demographic threshold.

1. Define the buyer, age range, market and success signal from the brief. Start with creators whose audience fits, then inspect their early posts and nearby ordinary posts. Keep a separate exploratory pool when audience reports are unavailable. For a fixed SKU, search for suitable creators covering that item.
2. Look for authorized per-post insights first, then creator audience reports (e.g. TikTok One or Instagram Creator Marketplace), follower reports (e.g. FastMoss), or explicitly labelled third-party estimates. Check what each field measures. Keep the source, population, date, window and any sample limitations. Never infer demographics from appearance, names, comments, the creator's country or the search region. Continue with unknowns if access is missing.
3. For a cold start, order visible posts chronologically, account for pins and flag incomplete histories. Record the candidate's visible position, prior comparable median and results of later similar posts. Current audience and follower counts may have changed since the breakout.

## Collect one comparable batch

Start with the user's export or links. For fresh Votrix research, inspect the active workspace and live schemas. With multiple workspaces, pass the relevant `--workspace <id>` per command. Avoid changing the default. Check cost and scope before paid runs.

```bash
votrix tools scraper list
votrix tools scraper explore tiktok
votrix tools scraper explore tiktok-profile
votrix tools scraper explore instagram
```

For example, a TikTok keyword search can use this input if the current schema supports it.

```json
{"keywords":["dog products must haves"],"location":"US","dateRange":"LAST_THREE_MONTHS","maxItems":15}
```

```bash
votrix tools scraper run tiktok --input @search.json --out ./research
votrix tools runs get <RUN_ID> --out ./research
```

The second command recovers a run by ID if needed. Read the returned post rows. Keep the actual query, source, sort, market filter, date window, retrieval time and sample size. A search sorted by likes overrepresents successful videos. A location filter does not establish audience geography.

- Try product terms, pain points, emotional hooks and shopping language separately. For pets, compare “dog products must haves”, “muddy paws”, “dog moms need this” and “comment link dog”.
- Start small. Expand useful searches via related product names, distinct creators and neighboring posts. Keep reposts, compilations, older evergreen examples and young low-volume posts identifiable.
- Split platforms, comparable lengths, audience segments, time windows and traffic types before scoring. Keep unknown traffic separate. Label sponsorship and ad evidence independently. A commercial caption alone does not identify who paid for reach.

## Prepare the handoff

1. Keep the original export privately. Create one UTF-8 JSON array per comparable cohort. Preserve the source row shape or map a post to the example below. Pass public post URLs, needed counts and relevant aggregate audience evidence. Omit signed media links, email addresses and personal comment data.
2. Deduplicate by stable post ID or canonical permalink. Preserve the newest observation for ranking and save older snapshots separately for velocity. Mark copied footage across accounts and group products by verified SKU or tentative product family. Different handles alone do not prove independence.
3. Inspect enough frames to name the item and opening. Flag uncertain identifications. Leave unavailable fields null. Use Instagram-only play counts and duration in seconds. Keep per-video metrics separate from shop totals.
4. Give the user a small set of representative direct links with the item and hook, then report counts, collection time, search filters, exclusions, limitations and the paths of any requested exports.

A normalized row inside a batch might look like this.

```json
[{"platform":"tiktok","id":"p1","creator":"example","product":"rain suit","duration":15,"views":12000,"shares":240,"saves":60,"likes":800,"comments":37,"followers":900,"traffic":"unknown","hook":"A shopper drops a cup before the reveal."}]
```

For audience-led selection, attach an optional `audience` array to each post. Example with synthetic follower data:

```json
{"audience":[{"scope":"followers","method":"estimate","source":"sample creator report","as_of":"2026-12-20","percent":{"women":82,"age_18_34":61,"US":46}}]}
```

Keep each population separate (`post_viewers`, `account_viewers`, `followers`). Use `first_party` only for platform-reported aggregates with known provenance. Label modeled data `estimate`. Use 0–100 values or null, newest comparable observation first. Attach post viewers only to that exact post. Match account reports by platform and creator. Leave unverified fields unknown. Pass the intended audience criteria and evidence gaps to evaluation.

Include the actual public URL in `url` when known. Keep the query, retrieval time and exclusions with the batch. No ranking or paid generation is necessary for a discovery-only request.
