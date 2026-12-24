# Skill Versions

Current versions of all skills in `votrix-marketing-skills`. Agents can compare their locally installed `SKILL.md` (`metadata.version`) against this table to check whether an update is available.

| Skill | Version | Updated | Latest Change |
|---|---|---|---|
| [`product-video-marketing-orchestrator`](skills/product-video-marketing-orchestrator/) | `0.1.0` | 2026-12-24 | Coordinates discovery, evaluation and production with optional entry points and post-launch feedback. |
| [`product-video-discovery`](skills/product-video-discovery/) | `0.1.0` | 2026-12-24 | Collects comparable batches and records search context and public sources. |
| [`product-video-eval`](skills/product-video-eval/) | `0.1.0` | 2026-12-24 | Owns the offline shortlist script, commercial review and performance measurement. Sales attribution requires separate data. |
| [`product-video-remix`](skills/product-video-remix/) | `0.2.0` | 2026-12-24 | Focuses on reference breakdown, production and QA. Candidate ranking moved to product-video-eval. |
| [`ads-orchestrator`](skills/ads-orchestrator/) | `0.1.1` | 2026-12-06 | New: end-to-end ads funnel (competitor research via ads-affiliate-competitor-analysis, creatives, launch, KPI with Meta Ads account rules, email) |
| [`ads-affiliate-competitor-analysis`](skills/ads-affiliate-competitor-analysis/) | `0.2.2` | 2026-12-12 | Added `scripts/page_audit.py` to verify Facebook Page creation age (>=6m) + total active ad volume (>=10) + per-card non-low-impression ratio; filters `<100` impression zombies & throwaway pages |
| [`ads-affiliate-funnel-pages`](skills/ads-affiliate-funnel-pages/) | `0.1.4` | 2026-12-11 | Added strict offer-level domain/Pixel/GA isolation + wildcard SSL, and explicit bans on deceptive quiz CTAs and FDA-style badges |
| [`ads-funnel-pages`](skills/ads-funnel-pages/) | `0.1.2` | 2026-12-10 | Clarified scope for B2C, B2B, own-product & SEO funnels; routed paid affiliate bridges to ads-affiliate-funnel-pages |
| [`image-ecommerce-shot`](skills/image-ecommerce-shot/) | `0.5.1` | 2026-12-09 | Clarified count: supports 1 to any number of shots (defaults to 1 unless a multi-shot set is requested); removed `google-images` scraper step; powered by Seedream 5.5 |
| [`image-refine-generate`](skills/image-refine-generate/) | `0.3.1` | 2026-12-09 | Renamed to model-agnostic `image-refine-generate` (`image-refine-generate-flow`), powered by Seedream 5.5 |
| [`votrix-cli`](skills/votrix-cli/) | `0.1.0` | 2026-12-01 | Covers `media`, `ui`, `files` (incl. `publish-dir`), `site`, `seo`, `scraper`, `social` (incl. `connect`), and `integrations` |
| [`website-builder`](skills/website-builder/) | `0.1.2` | 2026-12-07 | Default website video to Gemini Omni Flash; consume approved local SEO page briefs |
| [`website-scroll-story`](skills/website-scroll-story/) | `0.4.0` | 2026-12-03 | Download every forward/return movie on initialization; retain files across chapters, bound live decoders, expose progress and retry |
| [`seo-flow`](skills/seo-flow/) | `0.1.0` | 2026-12-07 | Business context, topic selection, approved outlines and copy, page briefs, implementation and measurement. |
| [`seo-tools`](skills/seo-tools/) | `0.1.0` | 2026-12-07 | CLI datasets, Search Console and GA4 integrations, tracking, reports and cost controls. |
| [`seo-keywords`](skills/seo-keywords/) | `0.1.0` | 2026-12-07 | Seed expansion, search intent, difficulty, trends, SERP grouping and a reusable keyword pool. |
| [`seo-competitors`](skills/seo-competitors/) | `0.1.0` | 2026-12-07 | Competitor ranking pages joined to their keywords, filtered into page opportunities. |
| [`seo-ai-visibility`](skills/seo-ai-visibility/) | `0.1.0` | 2026-12-07 | Real buyer questions, versioned benchmarks, four-platform answers, citations and recommendation trends. |
| [`seo-page-writing`](skills/seo-page-writing/) | `0.1.0` | 2026-12-07 | SERP research, outlines, sourced copy, existing-page updates and implementation briefs. |
| [`seo-technical`](skills/seo-technical/) | `0.1.0` | 2026-12-07 | Crawlability, indexability, raw HTML, page/site audits and versioned diagnostic scores. |
| [`seo-analytics`](skills/seo-analytics/) | `0.1.0` | 2026-12-07 | Measured traffic and Search Console results, database estimates and dated performance trends. |
| [`seo-offpage`](skills/seo-offpage/) | `0.1.0` | 2026-12-07 | Backlink comparisons, unlinked mentions, review lists, directories and community opportunities. |
| [`seo-local`](skills/seo-local/) | `0.1.0` | 2026-12-07 | Google Business Profile, location-specific map samples, reviews and a versioned local score. |

## How to Update

```bash
npx skills update
# or reinstall from this repository
npx skills add votrixai/votrix-marketing-skills
```
