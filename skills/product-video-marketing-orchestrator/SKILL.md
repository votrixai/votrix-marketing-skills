---
name: product-video-marketing-orchestrator
description: "Coordinate multi-stage product video marketing on TikTok and Instagram Reels, from finding products and evaluating references to directing an original short and learning from published results. Use for 带货视频总调度、按目标受众选片、从选品到成片 and resuming a product video campaign across stages."
metadata:
  version: "0.2.0"
  updated: "2026-12-27"
---

# Product Video Marketing Orchestrator

Turn the brief into the shortest route to the requested deliverable. Keep the selected product and the selected story as separate decisions. A strong story can transfer to a different product when it still explains the benefit.

## Choose the entry and stopping points

| What the user has and wants | Route |
|---|---|
| Niche, target market or example account → candidates | product-video-discovery |
| Niche → ranked recommendations | product-video-discovery → product-video-eval |
| Posts or previous export → ranking, comments or commercial assessment | product-video-eval |
| SKU with no reference → finished video | product-video-discovery → product-video-eval → video-remix, holding the SKU fixed |
| Chosen clip → hook analysis, prompt or render | video-remix directly, ending at the requested output |
| Category → finished video | product-video-discovery → product-video-eval → video-remix |
| Performance data → learnings or next test | product-video-eval, then video-remix only if a new variant is requested |

Read the named skill's SKILL.md when entering a stage. Resolve by installed name or sibling folder in the repository. Install the three product skills with `video-audience-analysis` and `video-remix`. Use `influencer-video-marketing-orchestrator` when the primary goal is growing a recurring persona. If a companion is unavailable, identify the gap and use the handoff below for work the available tools can perform. Do not claim to have run a missing skill.

## Maintain continuity

Use `video-audience-analysis` for demographic checks and comment coding. When the brief specifies an ICP, carry the target demographics and thresholds from discovery through evaluation. Search for suitable creators before tracing breakout posts. Require the evaluation handoff to label actual post viewers, account-level proxies, estimates and unknowns. Compare the published post's own audience with the target when insights exist. Respect a preselected clip even if its audience is uncertain.

Carry the user’s goal, audience, platform, language, budget, exclusions, authorized scope and actual assets forward. Keep a short run note in the project work area for multi-stage work. Reuse existing notes or conversation state. Record paths and run IDs privately so interrupted jobs can resume. Never use the skill repository for campaign data.

| Stage | Deliver to the next stage | Decision |
|---|---|---|
| Discovery | Comparable post arrays, source links or IDs, search window, market, traffic and aggregate audience reports | Which batches are comparable? |
| Evaluation | Chosen SKU or concept, chosen story URL or clip, audience fit, evidence, exclusions, uncertain claims and one variable to test | What is worth making and why? |
| Remix | Beat sheet, verified SKU constraints, delivered file, settings, actual changes and QA findings | Does the reveal answer the hook and match the real product? |
| Measurement | Creative ID, window, exposure, viewer mix, spend, retention, attribution and settlement data when available | Keep, revise or retire the hypothesis |

- If the user already chose a clip or product, respect that choice. Avoid an unnecessary search, rank pass or separate character generation.
- If only the creative is supported, label it a concept. Do not invent missing sales, buyer intent, product capabilities or retail availability.
- A changed hook usually requires editing or remixing just that segment. A changed goal may require reranking the saved cohort. Refresh discovery when the market, candidate quality or time window actually changed.
- Keep generation, publication and ad spend within the user’s authorization. A request for a shortlist ends with evidence and recommendations. A request for a finished file ends with the checked file. Publishing requires separate authorization.
- Report the outcome in the user's language, including material assumptions, gaps and the next useful test. Do not imply that a good render has validated sales.
