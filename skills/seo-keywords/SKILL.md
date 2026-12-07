---
name: seo-keywords
description: Finding Google keywords worth a page. Searches with real volume at a difficulty this site can win, expanded into variants. Read when looking for topics from search demand.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Keywords

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: what do our buyers search on Google that we could rank for?

## Data

- `keyword_variants`: long-tail searches that contain a seed.
- `keyword_neighbors`: same-topic searches that don't contain it, often the wording buyers really use.
- `keyword_metrics`: volume, trend, difficulty, intent for a list.
- `keyword_tree`: the synonyms and variants of a chosen keyword, which the page should also cover.
- `google_results`: what kind of page ranks for it now.

## Reading it

- **Seeds:**
  - Start from the product, 2–3 words, specific (`commercial dishwasher rental`, not `kitchen`).
  - A broad industry word returns noise.
  - Use the market's language and location codes.
- **Difficulty:**
  - Keep keywords at or a little above the site's competitive difficulty (`seo-analytics`).
  - A new site with no rankings wins only low-difficulty long-tail searches. Say so plainly rather than offering famous keywords it can't win.
- **Intent decides the page:**
  - informational → article or guide;
  - commercial ("best", "vs", "review") → comparison or list;
  - transactional → product or landing page.

  A keyword whose intent we can't serve is dropped.
- **Trend:** rising trends beat flat ones at the same volume. Seasonal keywords need the page live before the season.
- **Merge:** keywords whose top-10 results are mostly the same pages are one topic and get one page.
- Drop keywords already in the pool or already ranked well by an existing page.
- Show what you dropped and why, in one short list.

## Records

Append new keywords to `pools/keywords.md`, one dated section per batch:
`keyword | volume | difficulty | intent | trend | variants | picked`.
Fill "picked" (date and topic) when the user picks it.
