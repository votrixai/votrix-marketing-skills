---
name: product-video-eval
description: "Rank TikTok and Instagram product video candidates, compare creator baselines, assess comment intent and affiliate demand, or evaluate published creative results. Use for 爆款筛选、受众画像与 ICP 匹配、带货数据分析、选品评估、评论询盘 and post-launch measurement."
metadata:
  version: "0.2.2"
  updated: "2026-12-27"
---

# Product Video Evaluation

Decide which story merits attention and which product merits a commercial test. Rank them separately when the evidence differs. A request to evaluate ends with a recommendation and its supporting data.

## Before production

1. Start with the supplied candidate set, links or discovery export. Identify the objective, platform, target market, exposure window, format and traffic type. Separate known paid, known organic and unknown traffic. Use [selection and measurement](references/selection.md) for schema, metrics, comment sampling and optional scoring weights.
   Install `video-audience-analysis` alongside this skill for `--audience`. Use its comment coding guide and offline helper for distinct inquirer counts. For a demographic or ICP brief, apply the [audience check](references/selection.md#audience-check) to the whole eligible pool before choosing by engagement. Keep post viewers, account viewers and followers distinct. Report estimated, missing and conflicting evidence. Save the shared preselection entry for finalists. Choose buyer-intent and competing tags from the brief.
2. For one comparable JSON array, run the Python 3 helper from this skill directory using paths in the campaign workspace.

   ```bash
   python3 scripts/shortlist.py /path/to/posts.json --platform tiktok --top 3
   ```

   Pass `--audience KEY=MIN[:PREFERRED]` only for explicit campaign thresholds. Review `audience_review` first when configured. For behavioral ICPs compare the evidence for the buyer problem directly. Keep separate lists for supported picks, uncertain tests and mismatches. A high share rank alone cannot override poor audience fit. If all profiles are missing, return provisional picks with the gap visible.

   Use `--platform instagram` for an Instagram batch. Inspect the union of share and save leaders and report coverage. Missing counters are unknown. If neither list can be built, review the other eligible posts using creator context and product fit.
3. Run the first-three-seconds check in `video-audience-analysis` on each finalist. Record whether the curiosity at the opening leads to the buyer problem or ends when the product appears. Check independent examples, creator outliers, spontaneous buying questions, listing availability, commission and attributable sales where available. When using Votrix for deeper checks, explore the live creator or comment source before a scoped run, e.g. `votrix tools scraper explore tiktok-comments`. Avoid collecting a new candidate pool unless requested.
4. Report sample and exclusions, then linked recommendations with views, shares and saves per thousand, audience evidence (population, source, date and confidence), key uncertainties and one next check. Quote denominators and distinguish estimates from direct observations. For a production handoff include the chosen SKU or concept, creative reference URL or asset ID, the visual cue to preserve, a competing draw to reduce, verified factual constraints and one experimental variable. Match the chosen ID back to the original row for details the ranker omits.

## After publication

Use the measurement section of [selection and measurement](references/selection.md) directly. Compare matched windows separately by platform and paid status. Diagnose drop-off at hook and reveal, assess attributed follows or settled contribution per thousand views as appropriate, and recommend one controlled change. Check actual per-post viewer demographics against the intended audience where available. Track product inquiries and attributable follows separately. Do not infer post-level sales, followers or viewer demographics from an account total.
