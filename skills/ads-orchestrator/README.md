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

## Set Up an Ads Workspace

Four skills work together; install all four. `ads-orchestrator` is the one you talk to, and it calls the others.

| Skill | What it does here |
|---|---|
| `ads-orchestrator` | Asks which product and step, keeps the state, runs research, creatives, KPI and email |
| `ads-funnel-pages` | Plans and builds the funnel pages (presell, redirect, landing, opt-in) |
| `website-builder` | Designs and builds each page or site |
| `votrix-cli` | How to call the Votrix tools (scraper, media, site deploy, integrations) |

**1. Make the workspace folder and install the skills into it** (project-level, so they load whenever your agent opens this folder):

```bash
mkdir my-ads && cd my-ads
npx skills add votrixai/votrix-marketing-skills \
  --skill ads-orchestrator --skill ads-funnel-pages --skill website-builder --skill votrix-cli \
  --agent codex --agent claude-code
```

Use only the `--agent` you run. Where they land:

| Agent | Skills folder | Instructions file |
|---|---|---|
| OpenAI Codex | `my-ads/.agents/skills/` | `my-ads/AGENTS.md` |
| Claude Code | `my-ads/.claude/skills/` | `my-ads/CLAUDE.md` (imports `AGENTS.md`) |

Add `-g` instead to install for every folder on your machine (`~/.agents/skills/`, `~/.claude/skills/`).

**2. Install the Votrix CLI and sign in:**

```bash
npm install -g @votrix-ai/cli && votrix login
```

**3. Create the first product.** This also writes `AGENTS.md`, `CLAUDE.md`, `.gitignore` and `workspace/` if they are missing:

```bash
.agents/skills/ads-orchestrator/scripts/new-product.sh . my-product    # or .claude/skills/...
```

Put the product's photos, videos and documents in `my-product/assets/inbox/`.

**4. Optional:**
- Competitor funnel walks: `pip install playwright && python3 -m playwright install chromium`.
- KPI from your Meta ad account: `votrix tools integrations link metaads`, then sign in to Facebook and pick the ad accounts.

**5. Open the folder in your agent and say** "start", or name a step ("build the landing pages", "research competitor ads").

## Try

- *"Use ads-orchestrator to set up a funnel for my nitric oxide supplement offer, Meta traffic, $300 test budget."*
- *"ads-orchestrator: what's next?"*
