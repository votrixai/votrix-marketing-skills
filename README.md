# Votrix Marketing Skills

Open-source Agent Skills for building high-craft marketing websites, creative assets, and growth workflows — designed for Claude Code, OpenAI Codex, Cursor, Windsurf, Antigravity, and any agent supporting the [Agent Skills spec](https://agentskills.io).

Each skill encodes a complete, battle-tested craft workflow (design direction, asset specs, prompt patterns, production code templates, and browser QA checklists) and pairs cleanly with **`@votrix-ai/cli`** so your coding agent can run UI design, image editing, multi-shot video generation, asset publishing, SEO research, web scraping, and site deployment from one unified CLI instead of wiring up half a dozen separate APIs.

---

## Quick Start

### 1. Install the skills

```bash
npx skills add votrixai/votrix-marketing-skills
```

Or install a single skill:

```bash
npx skills add votrixai/votrix-marketing-skills --skill scroll-story-website
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
```

### 2. Install & sign in to the Votrix CLI (Recommended)

Most creative, design, SEO, scraping, and deployment steps work out of the box with [`@votrix-ai/cli`](https://www.npmjs.com/package/@votrix-ai/cli) (Node.js 18.17+):

```bash
npm install -g @votrix-ai/cli
votrix login
votrix whoami
```

Running on a remote machine or CI? Create a workspace CLI key in the Votrix App and run `votrix login --key vtx_...` (or export `VOTRIX_API_KEY`).

> Prefer your own image, video, CDN, or hosting stack? Every workflow skill is transparent about its inputs and outputs, so you can swap in your own providers at any step.

---

## Available Skills

### Core Tooling

| Skill | Description |
|---|---|
| [`votrix-cli`](skills/votrix-cli/) | Unified CLI foundation for AI agents: media generation, UI design, workspace files, static site deploy & funnel analytics, SEO datasets, web/social scrapers, social publishing, and connected apps. |

### Website Building

| Skill | Description |
|---|---|
| [`scroll-story-website`](skills/scroll-story-website/) | Build an Apple-style scroll-driven product launch website: beat sheet planning, clean per-beat keyframes, multi-shot reference-to-video generation, dual-device WebP frame extraction, progressive-enhancement sticky `<canvas>` scrub player, and Playwright QA. |

### Coming Soon

- **Website Styles** — additional editorial, dynamic media-rich, and B2B website craft skills
- **SEO & GEO** — keyword research, technical/content audits, and AI search optimization powered by `votrix tools seo` and `votrix tools scraper`
- **Creative & Social** — product reels, launch campaigns, and multi-channel publishing workflows

---

## Repository Layout

```text
votrix-marketing-skills/
├── README.md
├── LICENSE
└── skills/
    ├── votrix-cli/
    │   ├── SKILL.md
    │   └── references/
    │       ├── media.md
    │       ├── ui.md
    │       ├── files.md
    │       ├── site.md
    │       ├── seo.md
    │       ├── scraper.md
    │       ├── social.md
    │       └── integrations.md
    └── scroll-story-website/
        ├── SKILL.md
        ├── references/
        │   ├── 01-planning-and-beats.md
        │   ├── 02-keyframes-and-video.md
        │   ├── 03-qa-and-frames.md
        │   └── 04-scroll-player-and-qa.md
        ├── templates/
        │   ├── beat-sheet.md
        │   ├── scroll-film.html
        │   ├── scroll-film.js
        │   └── video-request.json
        └── scripts/
            ├── qa-video.sh
            └── extract-frames.sh
```

---

## License

MIT — see [LICENSE](LICENSE).
