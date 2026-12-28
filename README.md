# Votrix Marketing Skills

Open-source Agent Skills for building high-craft marketing websites, creative assets, and SEO/growth workflows — built for Claude Code, OpenAI Codex, Cursor, Windsurf, Antigravity, and any agent supporting the [Agent Skills spec](https://agentskills.io).

Every workflow pairs cleanly with **`@votrix-ai/cli`** (`v0.2.10+`) so your coding agent can edit keyframes, generate multi-shot videos, publish frame folders, research SEO data, scrape web sources, and deploy static sites from one unified CLI instead of juggling five separate APIs.

---

## Quick Start

```bash
# 1. Install all skills
npx skills add votrixai/votrix-marketing-skills

# 2. Install & sign in to the Votrix CLI (Node.js 18.17+)
npm install -g @votrix-ai/cli
votrix login
votrix whoami
# If you belong to multiple workspaces, select a default once:
votrix workspace use <workspace-id>
```

- **New to Votrix?** Sign up at [votrix.ai](https://votrix.ai/get-started) and view plans/credits at [votrix.ai/pricing](https://votrix.ai/pricing).
- **Remote servers or CI**: generate a workspace CLI key in the Votrix App and run `votrix login --key vtx_...` (or export `VOTRIX_API_KEY`).
- **Bring your own stack**: prefer your own image, video, or hosting providers? Every workflow skill can be swapped to your own stack.

---

## Skills Showcase

### Website Building

#### [`website-builder`](skills/website-builder/README.md) — Business Websites, Landing Pages & Stores
Maya's full website workflow in your own repo: intake with prefilled answers, sitemap and page types, a visual reference per page type, product-accurate media published to public URLs, plain HTML/CSS/JS build, screenshot and link checks, deploy with click/outcome tracking via `votrix tools site`, integrations (forms, booking, payment, newsletter, GA4) and an SEO pass with `votrix tools seo`.

- **Try this prompt**:
  > `"Use website-builder to make a landing page for my product. Goal: book a demo. Photos are in ./assets"`
- **Install only this skill**:
  ```bash
  npx skills add votrixai/votrix-marketing-skills --skill website-builder
  ```
- **Details & pipeline**: [Read the full skill guide →](skills/website-builder/README.md)

#### [`image-refine-generate`](skills/image-refine-generate/SKILL.md) — Finished Images for Posts, Ads and Pages
Seedream 5.5 makes high-craft, product-accurate images (supporting multi-image references and crisp English/Chinese text), the agent checks each one (text, typography, product, people, compliance), and targeted edits fix only what failed. Ratios for social posts, ads and web pages. Or run the whole loop with `votrix flow ask image-refine-generate-flow`.

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill image-refine-generate`

#### [`image-ecommerce-shot`](skills/image-ecommerce-shot/SKILL.md) — Commercial Product Photography
Sets editorial visual direction directly from the product and brand (with optional web fetch only if you name a specific benchmark brand) and builds brand-store/lookbook-quality product images — 1 shot or a full multi-shot set — with Seedream 5.5 using the seller's real product photos (keeping the product exact and the model consistent across multiple shots).

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill image-ecommerce-shot`

#### [`website-scroll-story`](skills/website-scroll-story/README.md) — Scroll-Triggered Chapter Website

Plan connected keyframes, generate short videos between neighboring views (3 seconds preferred, 4 when needed, subject to model limits), then build native-video chapter playback triggered by scroll thresholds. Review keyframes and videos before player implementation; retain original quality and reuse cloud assets.

```bash
npx skills add votrixai/votrix-marketing-skills --skill website-scroll-story
```

[Read the workflow →](skills/website-scroll-story/README.md)

---

### Social Commerce and Creator Growth

Choose the coordinator by what the audience should return for. Run a specialist directly for a narrower request.

| Goal | Coordinator | Find references | Evaluate |
|---|---|---|---|
| Grow a recurring creator or persona, e.g. Paloma Vega | [`influencer-video-marketing-orchestrator`](skills/influencer-video-marketing-orchestrator/SKILL.md) | [`influencer-video-discovery`](skills/influencer-video-discovery/SKILL.md) | [`influencer-video-eval`](skills/influencer-video-eval/SKILL.md) |
| Test products, offers and sales, e.g. Pawket Finds | [`product-video-marketing-orchestrator`](skills/product-video-marketing-orchestrator/SKILL.md) | [`product-video-discovery`](skills/product-video-discovery/SKILL.md) | [`product-video-eval`](skills/product-video-eval/SKILL.md) |

Both routes use [`video-audience-analysis`](skills/video-audience-analysis/SKILL.md) for audience evidence and comment intent, and [`video-remix`](skills/video-remix/SKILL.md) for a chosen reference, timed breakdown, prompt or reshoot. The creator screen uses prior post histories. The product screen ranks comparable shorts by sharing and saving and evaluates commercial evidence separately.

Install either route with both shared skills. The Python 3 helpers work offline. Keep `video-audience-analysis` alongside the evaluation skills to enable `--audience`.

```bash
npx skills add votrixai/votrix-marketing-skills --skill influencer-video-marketing-orchestrator influencer-video-discovery influencer-video-eval video-audience-analysis video-remix
npx skills add votrixai/votrix-marketing-skills --skill product-video-marketing-orchestrator product-video-discovery product-video-eval video-audience-analysis video-remix
```

---

### Ads & Funnels

#### [`ads-orchestrator`](skills/ads-orchestrator/README.md) — End-to-End Paid-Ads Funnel
Runs one offer through funnel pages → competitor ad research → creatives (image ads, AI UGC) → launch → KPI analysis → email funnels, with one state file, approval gates before spend, and hand-offs to Votrix flows (`content-finder-flow`, `ugc-clone-flow`, `ui-film-flow`).

- **Install**: it works with `ads-funnel-pages`, `website-builder` and `votrix-cli`; install all four into your ads folder: [setup guide →](skills/ads-orchestrator/README.md#set-up-an-ads-workspace)
- **Details**: [Read the skill guide →](skills/ads-orchestrator/README.md)

#### [`ads-affiliate-competitor-analysis`](skills/ads-affiliate-competitor-analysis/README.md) — Affiliate Funnel Spy for Meta Ads
Finds affiliates running Meta ads to their own bridge pages for ClickBank offers: offer-first search of the Ad Library, CTA evidence (HopLinks, encrypted HopLinks, direct tracking), ranked by how long each funnel has run.

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill ads-affiliate-competitor-analysis`
- **Details**: [Read the skill guide →](skills/ads-affiliate-competitor-analysis/README.md)

#### [`ads-affiliate-funnel-pages`](skills/ads-affiliate-funnel-pages/README.md) — Fast DR Affiliate Bridge Pages
Builds plain, fast-loading (<25 KB), compliant affiliate bridge pages (Clean Guide or Classic Advertorial) and `go.` redirect hops without `website-builder` brand-site overhead: V1 article-first, `robots.txt` + `noindex`, `tid`/UTM passthrough, and automated 390px mobile QA (`scripts/qa_bridge.py`).

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill ads-affiliate-funnel-pages ads-funnel-pages votrix-cli`
- **Details**: [Read the skill guide →](skills/ads-affiliate-funnel-pages/README.md)

#### [`ads-funnel-pages`](skills/ads-funnel-pages/README.md) — B2C, B2B, Own-Product & SEO Funnel Pages
Plans the funnel's hosts and pages (presell on `en.`, noindex redirect on `go.`, opt-in on the root), builds each through `website-builder`, wires tracking with UTM/click-ID passthrough (Votrix tracking or an affiliate tracker), and tests the full click path.

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill ads-funnel-pages`
- **Details**: [Read the skill guide →](skills/ads-funnel-pages/README.md)

---

### SEO & GEO

Votrix's current SEO workflow, adapted for your own repo: business context → keyword, buyer-question and competitor research → topic selection → outline and copy → local website implementation → measurement. Start with [`seo-flow`](skills/seo-flow/README.md); [`seo-tools`](skills/seo-tools/README.md) documents CLI datasets, integrations and reports.

| Skill | What it does |
|---|---|
| [`seo-flow`](skills/seo-flow/README.md) | Business context, topic selection, approved outlines and copy, page briefs, implementation and measurement. |
| [`seo-tools`](skills/seo-tools/README.md) | CLI datasets, Search Console and GA4 integrations, tracking, reports and cost controls. |
| [`seo-keywords`](skills/seo-keywords/README.md) | Seed expansion, search intent, difficulty, trends, SERP grouping and a reusable keyword pool. |
| [`seo-competitors`](skills/seo-competitors/README.md) | Competitor ranking pages joined to their keywords, filtered into page opportunities. |
| [`seo-ai-visibility`](skills/seo-ai-visibility/README.md) | Real buyer questions, versioned benchmarks, four-platform answers, citations and recommendation trends. |
| [`seo-page-writing`](skills/seo-page-writing/README.md) | SERP research, outlines, sourced copy, existing-page updates and implementation briefs. |
| [`seo-technical`](skills/seo-technical/README.md) | Crawlability, indexability, raw HTML, page/site audits and versioned diagnostic scores. |
| [`seo-analytics`](skills/seo-analytics/README.md) | Measured traffic and Search Console results, database estimates and dated performance trends. |
| [`seo-offpage`](skills/seo-offpage/README.md) | Backlink comparisons, unlinked mentions, review lists, directories and community opportunities. |
| [`seo-local`](skills/seo-local/README.md) | Google Business Profile, location-specific map samples, reviews and a versioned local score. |

- **Try**: "Use seo-keywords to find search opportunities for our product in the US; use our existing business context."
- **Full workflow**: "Use seo-flow to research topics and prepare a page brief for website-builder."
- **Install the SEO suite**:
  ```bash
  npx skills add votrixai/votrix-marketing-skills --skill seo-flow seo-tools seo-keywords seo-competitors seo-ai-visibility seo-page-writing seo-technical seo-analytics seo-offpage seo-local votrix-cli
  ```
- Add `website-builder` for implementation in your local site. Shared context stays in `workspace/`; each site's pools, briefs, dated reports and history stay under `seo/<domain>/`.

---

### Core Tooling

#### [`votrix-cli`](skills/votrix-cli/README.md) — Unified Marketing & Creative CLI Foundation
Gives your coding agent one reliable command-line interface for image/video/audio generation, UI design, file & directory publishing (`publish-dir`), static site deploy + funnel tracking, SEO datasets, web/social scraping, social publishing, and connected apps.

- **Try this prompt**:
  > `"Use votrix-cli to check keyword metrics for 'smart cat litter box' and publish ./frames/desktop with files publish-dir."`
- **Install only this skill**:
  ```bash
  npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
  ```
- **Details & tool catalog**: [Read the full CLI guide →](skills/votrix-cli/README.md)

---

## Keep Updated

```bash
npx skills update
# or re-run install to pull the latest version
npx skills add votrixai/votrix-marketing-skills
```

Check [VERSIONS.md](VERSIONS.md) for current skill versions and latest changes.

---

## Repository Layout

```text
votrix-marketing-skills/
├── README.md                          # Overview & showcase
├── VERSIONS.md                        # Lightweight version table for humans & agents
├── LICENSE                            # MIT
└── skills/
    ├── votrix-cli/                    # CLI foundation and per-command guides
    ├── website-builder/               # Local website build, checks and deployment
    ├── website-scroll-story/          # Scroll-triggered native-video chapters
    ├── influencer-video-marketing-orchestrator/  # Creator growth campaigns
    ├── influencer-video-discovery/    # Creator and early post research
    ├── influencer-video-eval/         # Breakouts and follow yield
    ├── video-audience-analysis/       # Demographics and comment intent
    ├── product-video-marketing-orchestrator/  # Multi-stage product video briefs
    ├── product-video-discovery/       # Product and reference sourcing
    ├── product-video-eval/            # Shortlisting and outcome measurement
    ├── video-remix/                   # Product and creator video production
    ├── ads-orchestrator/              # Ads workflow and workspace templates
    ├── ads-affiliate-competitor-analysis/
    ├── ads-affiliate-funnel-pages/
    ├── ads-funnel-pages/
    ├── seo-flow/                      # Context, topics, briefs and implementation
    ├── seo-tools/                     # Datasets, integrations and reports
    ├── seo-keywords/
    ├── seo-competitors/
    ├── seo-ai-visibility/
    ├── seo-page-writing/
    ├── seo-technical/
    ├── seo-analytics/
    ├── seo-offpage/
    └── seo-local/
```

## License

MIT — see [LICENSE](LICENSE).
