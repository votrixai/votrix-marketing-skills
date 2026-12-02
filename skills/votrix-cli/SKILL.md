---
name: votrix-cli
description: "Use the Votrix CLI (`@votrix-ai/cli`) to run marketing and creative tools from the terminal: generate or edit images, multi-shot videos, and audio; design full-page or section UIs; upload and publish workspace files; deploy static websites with visitor/funnel analytics; query SEO datasets; scrape Reddit, X, and web sources; schedule or publish social posts; and execute connected-app actions. Use whenever a workflow calls `votrix` or needs one of these tools; pure local source-code editing alone does not require this skill."
metadata:
  version: "0.1.0"
  updated: "2026-12-01"
---

# Votrix CLI

Run the `votrix` CLI (`npm install -g @votrix-ai/cli`, or run without installing via `npx -y @votrix-ai/cli <command>`). Requires Node.js 18.17+.

## 1. Install and Authenticate

Verify identity and active workspace before running any tool:

```bash
votrix whoami
```

- **Not installed**: install globally with `npm install -g @votrix-ai/cli` or prefix commands with `npx -y @votrix-ai/cli`.
- **Not logged in**:
  - Local machine with browser: ask the user to run `votrix login` (opens Google sign-in via local callback on `127.0.0.1:8765`, saves one device key per workspace in `~/.config/votrix`).
  - Remote server / CI / headless machine: ask the user to create a workspace CLI key in the Votrix App and save it with `votrix login --key vtx_...` or set `VOTRIX_API_KEY`.
- **Multiple workspaces**: list with `votrix workspaces`, select a default with `votrix workspace use <workspace-id>`, or pass `--workspace <id>` per command.
- **Check credit balance**: `votrix credits`.
- **Secret hygiene**: never print, log, commit, or copy credential files or raw `vtx_...` key values into chat or project files.

## 2. Output and Execution Contract

- **stdout** is always a single JSON object, including errors:
  ```json
  {"error": {"type": "bad_input", "message": "...", "fix": "..."}}
  ```
  Read `error.fix` and act on it.
- **stderr** carries human-readable progress. Nothing ever prompts interactively.
- **Exit codes**: `0` succeeded, `1` failed, `2` bad CLI usage.
- **Error types**: `bad_input`, `not_found`, `unauthorized`, `forbidden`, `no_credits`, `busy`, `network`, `server`.
- **Parameter passing**:
  - Pass individual fields as `--<parameter> VALUE` (kebab-case maps to snake_case, e.g. `--image-url` → `image_url`; JSON literals are parsed; repeating a flag builds a list).
  - Pass a complete payload with `--input '{...}'` or `--input @request.json`.
  - Any local file path passed as an image/media value is uploaded automatically as `asset:<id>`.
  - Pass `--out <dir>` to download generated output files locally.
  - Pass `--max-credits <N>` to refuse runs estimated above `N` credits (or whose cost cannot be pre-estimated).

## 3. Universal Discovery Loop (`list` → `explore` → `run`)

Model names, modes, datasets, and pricing live on the backend catalog and evolve independently of the CLI binary. Never guess schemas from memory:

```bash
votrix tools <category> list
votrix tools <category> explore <name> [--mode <mode>]
votrix tools <category> run <name> [--mode <mode>] [--input @req.json] [--out ./out]
```

Always check `explore` first for exact parameter names, return fields, and `credits.at_defaults`.

### Recovering Interrupted Runs (`votrix tools runs`)

`run` waits until completion by default (`--no-wait` returns `run_id` immediately). If a shell command times out or disconnects, the backend job keeps running — **never resubmit blindly and pay twice**:

```bash
votrix tools runs list [--category media|ui|seo|scraper] [--limit 20]
votrix tools runs get <RUN_ID> --out ./out          # waits and downloads files
votrix tools runs get <RUN_ID> --no-wait            # inspect current status only
votrix tools runs stop <RUN_ID>
```

## 4. Tool Map (Read Reference Before Deep Usage)

Read the matching reference file in `references/` when working with a specific command group:

| Goal | Command Group | Reference |
|---|---|---|
| Generate/edit images, multi-shot video, audio | `votrix tools media` | [references/media.md](references/media.md) |
| Generate full-page, section, or component UI designs | `votrix tools ui` | [references/ui.md](references/ui.md) |
| Upload private assets, browse library, publish public URLs | `votrix tools files` | [references/files.md](references/files.md) |
| Deploy static sites (≤10 MB), domains, env vars, funnel tracking | `votrix tools site` | [references/site.md](references/site.md) |
| Query keyword, domain, and SERP SEO datasets | `votrix tools seo` | [references/seo.md](references/seo.md) |
| Scrape Reddit, X, and web sources | `votrix tools scraper` | [references/scraper.md](references/scraper.md) |
| Manage connected social accounts and draft/schedule posts | `votrix tools social` | [references/social.md](references/social.md) |
| Authorize and execute third-party app actions (Gmail, etc.) | `votrix tools integrations` | [references/integrations.md](references/integrations.md) |

## 5. Safety and Cost Guardrails

- Runs consume workspace credits. Quote expected credits from `explore` before expensive batch runs or long videos, and start with the shortest duration that validates the concept.
- Do not publish live social posts, mutate external apps, or deploy production sites beyond what the user explicitly asked for.
- After any uncertain write or network error, inspect state (`runs list`, `site status`, `social posts list`) before retrying.
