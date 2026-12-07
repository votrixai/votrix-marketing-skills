# Website Builder Skill

Turns your coding agent (Claude Code, OpenAI Codex, Cursor, Windsurf, Antigravity) into a careful website builder for real businesses: brand sites, landing and sales pages, online stores and multi-page SEO sites. It is the workflow of **Maya**, the Votrix website-builder agent, ported to run in your own repo.

Your agent writes the code, copy and checks locally. **`@votrix-ai/cli`** does only what a laptop can't: product-accurate image and video generation, permanent public media URLs, deploys under 10 MB with visitor and funnel tracking, and SEO datasets.

---

## The Flow

intake → structure → visual reference → material → build → check → deploy with tracking → deliver → SEO pass

| Step | What happens | Checkpoint |
|---|---|---|
| Intake | One message of questions, answers prefilled from your material | You confirm |
| Structure | `work/brief.md`, `work/sitemap.md`, page types | |
| Visual reference | Screenshots of a site you like, or a `gpt-image-2.6` full-page design with your product photos | You pick a direction → `work/design.md` |
| Material | Your photos cleaned up; missing scenes and video generated; everything published to public URLs | |
| Build | Plain HTML/CSS/JS, desktop and mobile, tracking tags on key buttons and outcomes | Each page type previewed |
| Check | Screenshots at 1280/1440/390, every link clicked, sitemap kept in sync | |
| Deploy | `votrix tools site deploy`, tracking confirmed with live events | Before going live |
| SEO pass | Keyword data with `votrix tools seo`, titles, meta, headings, structured data | Keywords agreed |

Generated video defaults to **`gemini-omni-flash`**; image references retain their image models. `seedance-2.5` is an optional fallback after the user agrees to its quoted cost. Approved local SEO page briefs can be implemented directly with this skill.

Integrations (Resend forms, Cal.com, Stripe, Brevo/Mailchimp, GA4) keep secrets in site env vars and server functions only. A film or a motion component can be handed to the `ui-film-flow` / `ui-motion-flow` Votrix flows.

---

## Try These Prompts

- *"Use website-builder to make a landing page for our product. Goal: book a demo. Photos are in ./assets."*
- *"Use website-builder to redesign the home page in the style of https://example.com, keep our copy."*
- *"Use website-builder to run an SEO pass on ./site for the US market."*

---

## Setup

```bash
npm install -g @votrix-ai/cli && votrix login && votrix whoami
pip install playwright pillow && python3 -m playwright install chromium
```

Also needs `ffmpeg`, `zip` and Python 3.

## Install This Skill

```bash
npx skills add votrixai/votrix-marketing-skills --skill website-builder
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli   # companion
```

## Contents

| Path | What |
|---|---|
| `SKILL.md` | Rules, project folder, checkpoints |
| `references/flow.md` | The bar for each step, the SEO pass, where a change starts |
| `references/tools.md` | Local vs. Votrix CLI, the commands a site build uses |
| `references/integrations.md` | Forms, booking, payment, newsletter, GA4 |
| `references/delegation.md` | Votrix flows and agents, parallel helpers |
| `templates/` | project: `memory.md`, `brief.md`, `sitemap.md`, `design.md`, `assets.md`; shared: `business.md`, `log.md` |
| `scripts/` | `screenshot.py`, `check-links.py`, `serve.sh`, `vendor-fx.sh`, `deploy-size.sh` |
