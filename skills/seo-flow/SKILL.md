---
name: seo-flow
description: The SEO and GEO workflow in your own repo. Know the business, find topics from keywords, buyer questions and competitor pages, outline and write with the user, implement approved page briefs with website-builder, then measure. Read before topic work, a page, or a handover.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# SEO flow

This is the order of work and the bar each step must reach. How to reach it is up to you. The data for each step is described in the capability skills, and the commands in `seo-tools`.


## Project state

Use the current website project if there is one. Resolve the active domain before reading or writing. Keep each domain's SEO data in `<project>/seo/<domain>/` and never combine sites. Read `site.md` and `memory.md` at session start; create them from verified facts when missing.

```text
site.md           domain, region, language, search competitors, difficulty heuristic and dated current state
memory.md         user decisions, approvals, open work, source project, remote sessions and next steps
pools/            keywords.md, questions.md, competitors.md; picked topics marked with date
ai-visibility/    questions-vN.md and dated JSON/HTML runs
analytics/        dated measurements
reports/          dated technical, local and offpage HTML reports
briefs/           approved page briefs
history.csv       date,metric,value,kind,source,note
```

Find the nearest existing `workspace/` in the working directory or its ancestors, as `website-builder` does. Read `business.md` and `log.md` there. If absent, create `workspace/` at the project root, with verified business facts and an append-only log. Update only the relevant section; keep credentials and personal contact details out. Log completed briefs, live pages and measurements with links.

These are ordinary project files: keep them in the user's persistent checkout, not a temporary sandbox. All relative record paths in these skills resolve under the active domain's SEO folder; the shared `business.md` resolves under `workspace/`. Update `memory.md` after decisions and handoffs. Never overwrite dated measurements; for a same-day rerun use a timestamp suffix and record it in history. Keep raw data and report links together.

Use only the capabilities the task needs. Missing analytics or integrations do not block keyword research or writing: label estimates and missing evidence. Difficulty thresholds are planning heuristics, not guarantees. Diagnostic scores in `seo-technical` and `seo-local` use this toolkit's own rules, not scores from Google or an AI platform. Preserve version and methodology changes in comparisons; separate incompatible measured/estimated series.

Read [seo-tools](../seo-tools/SKILL.md) before the first tool call. For extensive paid research, explain the scope and cost before running it. Reports are single HTML files linked in the reply; briefs are Markdown. Never invent facts. Topic, outline and copy checkpoints may use approvals already granted by the user; explicit autonomous execution does not require repeated confirmations.

## 0. Know the business and where it stands

- Read the shared `business.md` and the site's `site.md`. If what you need is missing, read the site (home and main product pages) and ask the user what you can't see:
  - what they sell;
  - to whom;
  - in which region and language;
  - who the competitors are.

  Write the business facts into the shared `business.md`, and the site's SEO picture into `site.md`.
- If the site is the user's own, check `votrix tools integrations connections`. If Google Search Console or GA4 isn't connected, recommend connecting whichever they have: it gives real clicks, rankings and visits instead of estimates. Send the link from `tools integrations link` (see `seo-tools`). If they have neither, or would rather not, go on with estimates and say so.
- If there is no recent measurement, offer one (`seo-analytics`): traffic, rankings, AI visibility. Add a health check (`seo-technical`, and `seo-local` for a business with a storefront) when it helps.

## 1. Find topics

Use any of three sources, alone or together:

| Source | What it finds | Skill |
|---|---|---|
| Keywords | Searches with enough volume at a difficulty this site can win | `seo-keywords` |
| Questions people ask AI | Real questions, from Reddit, forums and AI answers, and whether AI recommends us for them | `seo-ai-visibility` |
| Competitor pages | Pages that bring competitors traffic and that we could make too | `seo-competitors` |

- Merge keywords and questions that mean the same thing into one topic. One topic is one page.
- Give each candidate a title, the data it comes from, and a reason that rests on that data, not "this is valuable".
- Check the site for an existing page on the topic. If there is one, the topic becomes an update to that page.
- **Checkpoint:** the user picks the topics. Mark them as picked in the pool files with the date.

## 2. Outline with the user

Follow `seo-page-writing`. The outline names:
- the target keyword or question, and the page type;
- each section and what it says, with the data or example each one uses;
- the special blocks (see the brief below);
- what you need from the user: their own numbers, cases, prices, the author and their credentials.

**Checkpoint:** the user agrees on the outline and sends what you asked for.

## 3. Write the full copy

Write it by `seo-page-writing`. Never invent numbers, cases, customers or quotes. What neither the user nor a source you can cite gives you stays out.

**Checkpoint:** the user approves the copy.

## 4. Hand over the page brief

Write the brief to `briefs/<slug>.md` in the site's SEO folder. The website builder implements it without guessing:

```markdown
# <page title>

## Page
- URL: /<path>      Page type: blog | comparison | product | landing | FAQ
- Where it lives: nav / footer / under <page>
- Target: <keyword or question>, plus variants
- New page, or update of <URL>

## Meta
- title: …
- description: …
- H1: …
- Open Graph title, description

## Copy
<the full approved copy, section by section, with H2/H3 marked>

## Blocks (place each where it is marked in the copy)
- [COMPARISON TABLE] us vs <A> vs <B>: rows <criteria>, each cell's content, source of each fact
- [KEY TAKEAWAYS] the 3–5 points
- [FAQ] question and answer pairs
- [TRUST] author, credentials, last updated, sources
- [CTA] button text and where it goes

## Images
| After section | What it shows | Why it is there | alt text | Source: user's file <name>, or "generate" |

## Links
- Out from this page: <anchor> → <URL>
- Into this page: add a link from <existing page> with anchor <text>

## Structured data
Article | Product | FAQPage | LocalBusiness | Organization, with the fields to fill
```

- **Editable site source is available locally:** read the companion [website-builder](../website-builder/SKILL.md) and implement the brief in that project. Preserve the approved copy, blocks, forms and tracking; reuse the existing page design when it fits. Record the brief and result in `memory.md`. A brief does not itself authorize deployment; follow the user's existing publication authorization.
- **The user requests a remote Votrix builder:** use the optional handoff in [seo-tools](../seo-tools/SKILL.md), checking availability and credit authorization first. Include the target site, source/version and page, attach the final brief, record the session and collect the result.
- **No editable source or builder access:** give the user a clickable local link to the brief.

Health-check findings follow the same routing, as a change list per URL.

## 5. Check and measure

- When the page is live, open it and check:
  - title, description and H1;
  - the blocks and images;
  - structured data;
  - links in and out;
  - that it is in `sitemap.xml`.

  Apply fixes to the same local project, or send them back in the same remote session when one was used.
- Measure later with `seo-analytics`. Look at this page's visits and conversions, its rankings, and the AI answers for its questions. Compare with the earlier periods and add the results to `history.csv`.

## Measurements are records

Every measurement (analytics, AI visibility, technical score, local score) is saved twice:
- as a dated file that is never edited afterwards;
- as rows in `history.csv`, so trends can be charted over time.

When the question set, competitor list or scoring rules change, chart the trend anyway, and mark the change on the chart.
