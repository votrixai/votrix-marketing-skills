---
name: product-video-eval
description: "Rank TikTok and Instagram product video candidates, compare creator baselines, assess comment intent and affiliate demand, or evaluate published creative results. Use for 爆款筛选、带货数据分析、选品评估、评论询盘 and post-launch measurement."
metadata:
  version: "0.1.0"
  updated: "2026-12-24"
---

# Product Video Evaluation

Decide which story merits attention and which product merits a commercial test. Rank them separately when the evidence differs. A request to evaluate ends with a recommendation and its supporting data.

## Before production

1. Start with the supplied candidate set, links or discovery export. Identify the objective, platform, target market, exposure window, format and traffic type. Separate known paid, known organic and unknown traffic. Use [selection and measurement](references/selection.md) for schema, metrics, comment sampling and optional scoring weights.
2. For one comparable JSON array, run the Python 3 helper from this skill directory using paths in the campaign workspace.

   ```bash
   python3 scripts/shortlist.py /path/to/posts.json --platform tiktok --top 3
   ```

   Use `--platform instagram` for an Instagram batch. Inspect the union of share and save leaders and report coverage. Missing counters are unknown. If neither list can be built, review the other eligible posts using creator context and product fit.
3. Check footage, independent examples, creator outliers, spontaneous buying questions, listing availability, commission and attributable sales where available. When using Votrix for deeper checks, explore the live creator or comment source before a scoped run, e.g. `votrix tools scraper explore tiktok-comments`. Avoid collecting a new candidate pool unless requested.
4. Report sample and exclusions, then linked recommendations with views, shares and saves per thousand, key uncertainties and one next check. Quote denominators and distinguish estimates from direct observations. For a production handoff include the chosen SKU or concept, creative reference URL or asset ID, the hook worth testing, verified factual constraints and one experimental variable. Match the chosen ID back to the original row for details the ranker omits.

## After publication

Use the measurement section of [selection and measurement](references/selection.md) directly. Compare matched windows separately by platform and paid status. Diagnose drop-off at hook and reveal, assess attributed follows or settled contribution per thousand views as appropriate, and recommend one controlled change. Do not infer post-level sales or followers from an account total.
