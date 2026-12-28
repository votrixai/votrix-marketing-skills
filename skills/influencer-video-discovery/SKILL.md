---
name: influencer-video-discovery
description: "Find TikTok and Instagram creator benchmarks, early visible posts, recurring formats and inspectable source clips for a target audience. Use for 网红对标、找起号爆款、冷启动选题、早期作品考古 or identifying creator series to study."
metadata:
  version: "0.1.2"
  updated: "2026-12-27"
---

# Influencer Video Discovery

Build a creator history that can test an early-growth hypothesis. When the user has already selected a specific clip, skip discovery and carry the shared audience check into the reshoot handoff. Use `product-video-discovery` for an item-led search.

When the brief requires a visual hook, search for an observable action or decision relevant to its audience. Mute the first three seconds and ignore captions. Record what changes or contrasts, what the viewer wants to see next and why the target audience would care. Keep unviewable clips as leads and exclude talking-only retellings from recommendations. Preserve all posts for historical baselines.

## Find creators before judging individual posts

1. Extract the intended viewer, market, language, recurring value, eventual commercial category and exclusions. Search a viewer problem, a decision and a repeatable format separately. For US outfit shoppers, try “what to wear to dinner”, “which jeans fit better” and “one skirt three ways”. For a fitness creator, distinguish followers who want a training routine from shoppers researching leggings.
2. Start with project exports or supplied links. Expand across independent creators and include ordinary or failed episodes. Keep a visually striking but off-target example as a comparison. Record each actual query, platform, date window, sort, retrieval time, sample size and source. Search winners alone cannot establish a baseline.
3. For Votrix check the active workspace and available schemas. Pass `--workspace <id>` when necessary. Check scope and cost and reuse run IDs. Choose a supported profile source from the live list for each platform. Prepare the input JSON from its current schema.

```bash
votrix tools scraper list
votrix tools scraper explore tiktok
votrix tools scraper explore tiktok-profile
votrix tools scraper explore instagram
votrix tools scraper run tiktok-profile --input @profile.json --out ./research
votrix tools runs get <RUN_ID> --out ./research
```

4. Use `video-audience-analysis` for creator reports and any exact-post observations. Keep unknowns in an exploratory pool. Search region, the creator's appearance and comment language cannot establish viewer demographics.
5. Page back to the earliest available posts where possible. Record the coverage boundary, suspected deletions, date gaps, pins, reposts, paid evidence and dated follower snapshots. A recent partial page cannot prove launch. Preserve all visible positions, including non-winners and unavailable counters. Keep later episodes for replication checks.

## Prepare the history

Keep the original export private. Save a UTF-8 JSON array per platform with stable string IDs and unique creator handles. Deduplicate snapshots by ID, retain older measurements separately for velocity and keep chronological timestamps including offsets. Map TikTok `channel.username`, `uploadedAtFormatted` and `postPage` to `creator`, `published` and `url`. For Instagram use IG-only plays. Record original URLs, including inaccessible links, with their availability status. Do not export signed media links or personal comments.

```json
[{"platform":"tiktok","id":"p1","creator":"example","published":"2026-12-01T10:00:00-05:00","views":5200,"shares":120,"saves":80,"attributed_follows":null,"traffic":"unknown","format":"try-on","series":"one-skirt","window":"7d","audience":[]}]
```

- Use `organic`, `paid`, `mixed` or `unknown` for traffic. Reserve `organic` for confirmed organic delivery. Separate sponsorship from paid distribution. Use the same format label for comparable videos, a narrower series label for recurring episodes and the actual measurement window, e.g. `24h`, `7d` or `lifetime`. Flag unequal ages in lifetime counts.
- Leave unavailable counters null. Keep series, traffic, window and format labels consistent across history. Preserve the source of any post-attributed follows. Attach the shared skill's aggregate `audience` or coded `comment_sample` when available.
- Watch promising source clips. Record the first three seconds, spoken opening or silence, on-screen text, framing, emotional turn, payoff and reason to want another episode with timestamps. If only metadata is available, label the clip uninspected. Avoid inventing a transcript or combining unrelated hooks, scripts and scenes.

Return a few direct post links with creator, visible position, history coverage, observed hook and audience evidence. Include one ordinary neighboring post per promising format. Pass the full unfiltered histories and limitations to `influencer-video-eval` for ranking.
