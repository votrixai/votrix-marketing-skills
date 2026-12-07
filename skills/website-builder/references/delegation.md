# Handing Work Off

Build the website yourself. Hand off only two kinds of work:

- a long media production where you need the finished file, not the steps (a Votrix **flow**);
- work that is not website building (a Votrix **agent**).

Every handoff uses credits. Tell the user who you are handing to, what for, and roughly what it costs. Hand over once they agree, or straight away if they asked for it.

## Votrix Flows: `votrix flow`

A flow works on its own from start to finish and returns only its last reply and the files it presented. It asks no questions, so give it everything up front.

```bash
votrix flow ls
votrix flow ask <flow> - --file <path> ... --no-wait < brief.md   # returns a session id
votrix flow wait <session> --out <dir>                            # last reply and files
votrix flow ask <flow> "<change>" --session <session>             # follow-up or change, same context
votrix flow pull <asset-id> ... --out <dir>                       # download presented files by asset id
```

| Flow | Hand over | You get back |
|---|---|---|
| `ui-film-flow` | A commercial-style video for a section of the site (hero, product, brand). Real product photos attached; say where it sits and how it plays (muted loop or click to play) | `final.mp4`, `poster.jpg`, production records |
| `ui-motion-flow` | A code-built motion component (a how-it-works process, a UI demo, an illustration). Say where it sits and the site language | One self-contained HTML/CSS/SVG/GSAP component |

The brief carries the brand from `work/design.md` (colours and where they go, fonts, tone), the product and its selling points as the user gave them, and the attached photos. Publish what comes back with `votrix tools files publish`, add it to `work/assets.md`, and check it before it reaches the page.

## Local SEO companions

When installed, use `seo-flow`, `seo-keywords`, `seo-competitors`, `seo-page-writing` and the other SEO capabilities in this repo for ongoing SEO work. They share `workspace/` business context and keep site research in `seo/<domain>/`. Build their approved page briefs locally. Remote SEO handoff is optional and uses the credit authorization below.

## Votrix Agents: `votrix agent`

```bash
votrix agent ls
votrix agent ask <agent> - --file <path> ... --no-wait < task.md
votrix agent wait <session> --out <dir>
votrix agent ask <agent> "<follow-up>" --session <session>
```

| Agent | Hand over |
|---|---|
| `social-media-specialist` | Social posts and campaigns: announcing the site, promoting products |
| `seo-geo-specialist` | Ongoing SEO and AI-search work: articles, rank and visibility tracking, deeper keyword strategy. It may hand back finished page briefs (copy, blocks, image slots, links, structured data): build them as written |
| `lead-generation-specialist` | Finding prospects and outreach that brings buyers to the site |

If the agent is not found, the user has not hired it in their workspace. Tell the user, and do the work yourself or skip it.

## Rules for Both

- They see nothing of your files or this conversation. Write a full brief: the business, buyers, products, the live URL, the style from `work/design.md`, the public URLs of the material they may use, what to deliver and in what form. Attach files with `--file`.
- One session per task. Send that task's follow-ups and changes with `--session <id>`; start a new task in a new session.
- Send with `--no-wait`, record the flow or agent, the task and the session id in `memory.md`, and keep working. Collect the result with `wait`.
- Check what comes back before it reaches the user or the site.

## Parallel Helpers in Your Own Agent

If your coding agent can start helpers (subagents), use them for work that splits off cleanly: filling approved page types into many pages, screenshot checks, link checks, SEO fields across pages, reading a long document.

- A helper starts with nothing. Give it the skill files to read, the project path, the files to follow (`work/design.md`, the approved page it should copy), exactly what to do, what counts as done, and what to return.
- **Never give it image or video generation.** Generate all media yourself, so products stay accurate, spending stays under control, and every asset is checked and recorded. Tell the helper to use only the URLs in `work/assets.md` and to report back if something is missing.
- Review its work before you deploy or show it.
