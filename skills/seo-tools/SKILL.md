---
name: seo-tools
description: Tools for SEO and GEO work through the Votrix CLI. SEO datasets, site tracking, Search Console and GA4 integrations, web research, reports, costs and optional remote website handoff. Read before the first SEO tool use in a session.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# SEO tools

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [votrix-cli](../votrix-cli/SKILL.md) for CLI setup. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


## Votrix CLI

Run `votrix` directly. Each command has `--help`, and output is JSON. Use `votrix credits` to check the balance.

```bash
votrix tools seo list                                   # every dataset, current
votrix tools seo explore <dataset>                      # inputs, outputs, credits at default settings
votrix tools seo run <dataset> --input @req.json [--max-credits N] [--no-wait]
votrix tools runs get <run-id>                          # a run that was cut off or sent with --no-wait
```

The table below describes the backend capabilities at migration time. Discover names with `list` first; do not assume every dataset is available in every environment. If one is unavailable, report the missing capability instead of inventing results. Always `explore` a dataset before its first run in a session. Pass `--max-credits` on large runs. Look up location and language codes with the `locations` dataset.

### The datasets by purpose

| Purpose | Datasets | What they give |
|---|---|---|
| Keywords | `keyword_metrics` | Volume, trend, difficulty, CPC, intent for given keywords |
| | `keyword_variants` | Long-tail keywords containing a seed |
| | `keyword_neighbors` | Same-topic keywords not containing the seeds |
| | `keyword_tree` | Related searches, level by level: synonyms and variants of a chosen keyword |
| Domains | `domain_keywords` | Keywords a domain ranks for, with position, volume, traffic; site-wide traffic estimate |
| | `domain_pages` | A domain's ranking pages, with keyword count and traffic |
| | `search_competitors` | Domains ranking for the same keywords, with shared keywords |
| Google results | `google_results` | Organic top N for a keyword, People Also Ask, related searches |
| | `google_maps` | Map results for a keyword at a location, with ratings and review counts |
| AI answers | `chatgpt_answers`, `claude_answers`, `perplexity_answers` | Each platform's web-search answer to up to 30 questions, the pages it cited, and (ChatGPT, Claude) the searches it ran (fan-out) |
| | `ai_overview` | Google's AI Overview for up to 30 questions and the pages it cites, or that none was shown |
| | `ai_models` | The models the answer datasets accept |
| Audits | `page_audit` | One page in depth: status, title, description, canonical, word count, links, LCP, CLS, TTFB, on-page score, failed checks |
| | `site_audit_start` → `site_audit_result` | A whole-site crawl. Large sites take a while (546 pages took about 19 minutes): start it, work on, then collect |
| Backlinks | `backlink_summary` | A domain's or page's backlink overview |
| | `backlink_authority` | Rank score for up to 1000 domains or pages, for comparing |
| | `backlink_list` | The individual backlinks: linking page, anchor, where on the page |
| | `backlink_gap` | Domains linking to competitors but not to us |
| Local | `business_profile` | A Google Business Profile: claimed or not, status, categories, hours, photos |
| | `business_reviews` | Google reviews of a business, about 30 seconds |

Database numbers (volume, difficulty, traffic, rank score) are estimates. Say so whenever you report them.

### Visitor tracking: `votrix tools site track`

This is for sites hosted on Votrix:

```bash
votrix tools site list
votrix tools site track events <site> [--period 7d|30d|90d] [--by source|page|device|country|day|...] [--where page=/x] [--event NAME]
votrix tools site track funnel <site> --steps visit,inquiry_click,inquiry_submitted [--by source]
```

### Google Search Console and Google Analytics 4: `votrix tools integrations`

- **Search Console** (`google_search_console`): real Google clicks, impressions, CTR and positions, by query and page.
- **GA4** (`google_analytics`): the site's real visits, sources, landing pages, engagement and conversions, for any site that has GA4, including sites not hosted on Votrix.

```bash
votrix tools integrations connections                         # is it connected?
votrix tools integrations link google_search_console --no-browser --no-wait   # an OAuth URL for the user to open
votrix tools integrations link google_analytics --no-browser --no-wait
votrix tools integrations search "search console query" --toolkit google_search_console
votrix tools integrations search "run a GA4 report" --toolkit google_analytics
votrix tools integrations execute <ACTION> --get-schema
votrix tools integrations execute <ACTION> --data '{...}'
```

If neither is connected, use `site track` (Votrix sites) or the database estimates, and offer to connect them.

### Optional remote website builder: `votrix agent`

```bash
votrix agent ask website-builder - --file <brief.md> --no-wait < task.md    # returns a session id
votrix agent wait <session> --out <dir>
votrix agent ask website-builder "<changes>" --session <session>
```

Default to the local companion `website-builder` when editable site source is available. Use this remote handoff only when the user requests or approves it, after checking `votrix agent ls` and explaining the credit cost. If it is unavailable, deliver the brief locally.

Each `ask` without `--session` opens a new conversation. Use one session per page or task, and record it in `memory.md`.

## Web search and fetch

- **Web search:** competitors, Reddit and forum threads (`site:reddit.com <topic>`, `site:quora.com …`, industry forums), review platforms, mentions of the brand.
- **Web fetch:** use the host's available fetch or browser tools. For technical checks, fetch actual raw HTML (for example with `curl -L`) plus `robots.txt` and `sitemap.xml`; a Markdown extraction may omit metadata and JSON-LD. Inspect rendered HTML when checking JavaScript-injected content. A failed fetch or stripped result is not proof that a tag is missing.

## Reports and charts

- Write reports as single HTML files and return clickable local file links. Use a host file-preview tool only if it exists.
- Draw charts inline (SVG or a small chart library) from `history.csv`.

## Subagents

When the host supports helpers and delegation is authorized, helpers can read large result files in parallel (for example, one AI-answer file each). They start with nothing. Give each one:
- the file path;
- what is in it;
- what to extract, as an exact table;
- where to write it.

Without helpers, read the files locally in chunks. Do not require a particular helper type. Do not have helpers run paid datasets. You run and pay for the data yourself.
