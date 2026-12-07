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

#### [`website-scroll-story`](skills/website-scroll-story/README.md) — Scroll-Driven Video Website
Build a website where vertical scroll scrubs a pinned full-screen video (4–6 beats, 15–30 s) forward and backward, pausing at each beat to reveal overlaid section titles, descriptions, and CTAs — with 3 user approval gates (script → keyframes → video) and one-command frame publishing via `votrix tools files publish-dir`.

> **Preview / Live Demo**: *(Add a 10-second scroll-capture GIF and live demo URL here)*

- **Try this prompt**:
  > `"Use website-scroll-story to build a 5-beat (20s) scroll-story website for my product using ./assets/product.jpg"`
- **Install only this skill**:
  ```bash
  npx skills add votrixai/votrix-marketing-skills --skill website-scroll-story
  ```
- **Details & pipeline**: [Read the full skill guide →](skills/website-scroll-story/README.md)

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

#### [`ads-funnel-pages`](skills/ads-funnel-pages/README.md) — Presell, Go/Redirect, Opt-In & Landing Pages
Plans the funnel's hosts and pages (presell on `en.`, noindex redirect on `go.`, opt-in on the root), builds each through `website-builder`, wires tracking with UTM/click-ID passthrough (Votrix tracking or an affiliate tracker), and tests the full click path.

- **Install**: `npx skills add votrixai/votrix-marketing-skills --skill ads-funnel-pages`
- **Details**: [Read the skill guide →](skills/ads-funnel-pages/README.md)

---

### SEO & GEO *(Coming Next)*

Planned open-source skills built on `votrix tools seo`, `votrix tools scraper`, and `votrix tools site track`:
- Keyword & competitor research workflows
- Technical SEO & AI search (GEO/AEO) site audits
- Conversion funnel analysis for deployed marketing sites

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
    ├── votrix-cli/
    │   ├── README.md                  # Human guide & capability examples
    │   ├── SKILL.md                   # Agent instructions
    │   └── references/                # Per-command-group guides
    └── website-scroll-story/
        ├── README.md                  # Human guide & prompt example
        ├── SKILL.md                   # Lean 6-step workflow with 3 user approval gates
        ├── references/                # Keyframes/video, frames/publish-dir, player/deploy
        ├── templates/                 # Script, video-request.json, sticky HTML/JS player
        └── scripts/                   # ffmpeg QA & dual-device WebP extractors
```

## License

MIT — see [LICENSE](LICENSE).
