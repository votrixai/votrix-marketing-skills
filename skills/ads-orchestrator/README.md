# Ads Orchestrator Skill

Runs a paid-ads funnel end to end for one offer from your coding agent (Claude Code, OpenAI Codex, Cursor…): funnel pages and SEO site → competitor ad research → creatives (image ads, AI UGC) → launch → KPI analysis → email funnels. It keeps one state file, routes each step to the right skill, Votrix tool or Votrix flow, and stops for your approval before anything costs money or goes live.

| Step | Runs with |
|---|---|
| Funnel pages + SEO site | [`ads-funnel-pages`](../ads-funnel-pages/) → [`website-builder`](../website-builder/) |
| Ad research | Meta Ad Library via `votrix tools scraper` + `scripts/meta_ads.py`, competitor funnel walks (`scripts/funnel_walk.py`), `content-finder-flow` for organic video, local angle analysis |
| Creatives | `votrix tools media`, `ugc-clone-flow`, `ui-film-flow` |
| Launch | You, in your ad account |
| KPI analysis | Local scripts over ad exports + `votrix tools site track` |
| Email funnels | Local; load into your email tool |

## Workspace

One folder per product or offer, inside one ads workspace (see `references/workspace-layout.md`):

```bash
skills/ads-orchestrator/scripts/new-product.sh ./my-ads nitric-boost
```

```
my-ads/
  workspace/        shared memory (business.md, log.md)
  nitric-boost/     brief.md, state.json, assets/, research/, funnel/, sites/<host>/, creatives/, kpi/, email/
```

## Install

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-orchestrator
npx skills add votrixai/votrix-marketing-skills --skill ads-funnel-pages
npx skills add votrixai/votrix-marketing-skills --skill website-builder
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
npm install -g @votrix-ai/cli && votrix login
```

## Try

- *"Use ads-orchestrator to set up a funnel for my nitric oxide supplement offer, Meta traffic, $300 test budget."*
- *"ads-orchestrator: what's next?"*
