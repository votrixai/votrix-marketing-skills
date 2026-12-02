# Votrix CLI Skill

Gives your coding agent (Claude Code, OpenAI Codex, Cursor, Windsurf, Antigravity) clean, reliable command-line access to **`@votrix-ai/cli`** — one unified CLI for creative generation, UI design, static website deployment, visitor/funnel analytics, SEO data, web scraping, social publishing, and connected apps.

Instead of wiring up and maintaining five separate API keys and SDKs, install this skill once and every workflow skill in `votrix-marketing-skills` can invoke `votrix` reliably with live schema discovery (`list` → `explore` → `run`) and credit guardrails.

---

## What Your Agent Can Do With It

| Capability | Example Prompt to Your Agent | Underlying Command Group | Guide |
|---|---|---|---|
| **Image, Video & Audio** | *"Edit this product photo into 3 clean 16:9 keyframes, then render a 9s multi-shot product orbit video."* | `votrix tools media` | [references/media.md](references/media.md) |
| **UI Design** | *"Generate a full-page visual design reference for a flagship espresso machine homepage."* | `votrix tools ui` | [references/ui.md](references/ui.md) |
| **Workspace Files & CDN** | *"Publish these WebP posters to public URLs so I can embed them in my landing page."* | `votrix tools files` | [references/files.md](references/files.md) |
| **Static Site Deploy & Funnels** | *"Deploy `./site` as `launch-v1` and check the `visit → buy_click → waitlist_joined` funnel for Instagram traffic."* | `votrix tools site` | [references/site.md](references/site.md) |
| **SEO Datasets** | *"Look up keyword metrics for these 10 launch keywords."* | `votrix tools seo` | [references/seo.md](references/seo.md) |
| **Web & Social Scrapers** | *"Scrape top 20 Reddit posts from r/SEO about new sites not ranking."* | `votrix tools scraper` | [references/scraper.md](references/scraper.md) |
| **Social Publishing** | *"Create a YouTube draft with this launch video and thumbnail."* | `votrix tools social` | [references/social.md](references/social.md) |
| **Connected Apps** | *"Check my connected Gmail account and fetch unread customer replies."* | `votrix tools integrations` | [references/integrations.md](references/integrations.md) |

---

## Setup

Requires Node.js 18.17+. New to Votrix? Sign up at [votrix.ai](https://votrix.ai/get-started) (see [pricing & credits](https://votrix.ai/pricing)).

```bash
npm install -g @votrix-ai/cli     # or run via: npx -y @votrix-ai/cli <command>
votrix login                      # browser Google sign-in (or: votrix login --key vtx_...)
votrix whoami                     # verify active account and workspace
votrix workspace use <id>         # required once if you belong to multiple workspaces
votrix credits                    # check available credit balance
```

For servers or CI environments, create a workspace CLI key in the Votrix App and set `VOTRIX_API_KEY` or run `votrix login --key vtx_...`.

---

## Install This Skill

```bash
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
```

---

## Files in This Skill

- [SKILL.md](SKILL.md) — Agent entry point: auth checks, JSON output contract, `list → explore → run` pattern, interrupted-run recovery (`runs get`), and cost/safety guardrails
- [references/](references/) — Focused per-command-group guides loaded on demand (`media`, `ui`, `files`, `site`, `seo`, `scraper`, `social`, `integrations`)
