---
name: influencer-video-eval
description: "Evaluate early creator breakouts and series on TikTok or Instagram for audience fit, repeat viewing, attributable follows and long-term commercial relevance. Use for 起号爆款筛选、网红选片、千播涨粉、IP 复盘 and deciding which creator reference to remake."
metadata:
  version: "0.1.3"
  updated: "2026-12-27"
---

# Influencer Video Evaluation

Choose a reference that gives the intended viewer a reason to follow the next episode. Use `product-video-eval` for order-led ranking. For a supplied clip, evaluate it directly without forcing a new search.

## Screen early histories

Use `influencer-video-discovery` histories. Supply one platform per JSON array with `id`, `creator`, `published` (ISO timestamp with offset) and `views` (nonnegative integer or null). Use unique IDs, one observation per post. Keep all visible posts for indexing. Attach `traffic`, `format`, `window`, `series`, `shares`, `saves` and `attributed_follows` where available. Retain source URLs and history coverage for the final report.

```bash
python3 scripts/breakouts.py history.json --platform tiktok
python3 scripts/breakouts.py history.json --platform instagram --early 20 --min-prior 3 --multiple 10 --audience women=70:80
```

Run with Python 3 from this skill directory. The second example illustrates a women's fashion test. Install `video-audience-analysis` alongside this skill for optional `--audience` flags and coded comment summaries. Use that skill directly for a comments-only check. All thresholds are adjustable research hypotheses.

1. Read `visible_index` and `days_from_first_visible` by creator in chronological order. Pins do not change dates. A truncated history only establishes position in that sample. Distinguish the first visible post from account launch. Prefer positions 1–10 within the first 20 for a cold-start test when coverage supports it.
2. Compare views with the median of earlier posts by the same creator, platform, format, traffic and window. Posts with missing views keep their position and are excluded from the median. Zero views count. A zero median gives no ratio. Missing labels group as unknown traffic, unknown format and lifetime window. Check for mismatched ages or formats before trusting those comparisons.
3. `early_candidate_ids` is a screen for reach only. Defaults require ≥10× and at least three measured predecessors. Flag small denominators, unknown traffic and large age gaps. Review `insufficient_evidence` posts separately, especially the first few. Use independent similar launches as context. Keep `later_outlier` for mature-account inspiration.
4. Inspect `next_in_series` for up to three later comparable episodes against the same pre-breakout baseline. Report the weakest example, number of repeats and follow-up coverage. A single hit or an empty follow-up window cannot establish repeatability. Calculate view velocity only from timed snapshots of the same post.

Before weighting, run the first-three-seconds check in `video-audience-analysis` on each finalist. Distinguish the reason to stop from the reason to follow another episode. Carry the opening cue to preserve and any competing draw into the remix brief. Follow campaign-specific visual requirements. Leave unseen footage unverified.

## Decide what to remake

- Match IDs back to the source rows. Use `video-audience-analysis` before choosing by reach. Save the shared preselection entry for each finalist and platform. Derive any thresholds from the brief. Surface contrary post evidence even when the creator profile looks ideal. Distinguish direct matches, proxy matches, exploratory tests and mismatches.
- Watch the actual clip before recommending production. Record the opening action, audience decision in the first three seconds, dialogue or silence, emotional turn, payoff and reason to follow, all timed from one source. Compare a neighboring ordinary episode. Label inaccessible clips as research leads only.
- Compare the intents that support the campaign goal with plausible alternatives using deduplicated counts and shares. Treat uncoded intents as unknown. Separate interest in the topic from evidence about who actually watched.
- Compare attributable follows per 1k views when supplied by exact-post analytics. Keep current followers, dated account growth, profile visits and stated intent separate. Never infer gained followers from views, followers divided by post count or an account-wide increase. Public evidence often supports only a test.
- For equally covered cohorts, optional starting weights are audience fit 30%, spread 20%, follow yield 20%, product intent 10%, hook and emotional payoff 10%, repeatability 5% and production feasibility 5%. Use comparable percentiles and a stated rubric for qualitative measures. With missing dimensions, show evidence side by side and omit a total. The script does no weighted scoring.

Return up to three linked picks unless asked for more. Give position, days, prior sample and median, multiple, audience basis, follow evidence, repeat evidence and strongest objection. Select one primary reference for `video-remix` with timestamped beats, approved persona assets, constraints and one variable to test. Avoid inventing missing scripts or splicing unrelated references.

## After publication

Compare each dated forecast to its observed outcome without rewriting the forecast. Separate platforms, paid status and measurement windows. Compare viewer mix, retention at hook and payoff, shares, saves and 1,000 × attributed follows / views. Compare repeated episodes and track first-party return viewers when available. Investigate high reach with off-target viewers before repeating the hook. Hold persona, offer and duration stable while changing one element. Use `product-video-eval` for settled economics once sales are a goal.
