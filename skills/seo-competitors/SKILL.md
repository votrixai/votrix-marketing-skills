---
name: seo-competitors
description: Finding the pages that bring competitors their search traffic, and which of them we could make too. Read when looking for topics from competitors, or when the user asks what competitors do better.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Competitors

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: which pages bring competitors their traffic, through which keywords, and which of those could we make?

## Data

- `search_competitors`: domains ranking for the same keywords as us, with shared keywords. Use it when the user doesn't know their search competitors. These often differ from their business competitors.
- `domain_pages`: a competitor's pages by traffic.
- `domain_keywords`: a competitor's keywords by traffic, each with the URL that ranks.
- `keyword_metrics`, `google_results`: for checking a keyword and what ranks for it.

## Reading it

- **Join keywords to pages by URL.** A page's traffic only means something once you see which keywords bring it.
- **Drop:**
  - marketplaces, media giants and directories (Amazon, Wikipedia, Reddit, YouTube): they rank for everything;
  - our own domain;
  - pages whose keywords our buyers don't search;
  - pages far above our competitive difficulty.
- **Pages held up by the competitor's brand name** (`<brand> pricing`, `<brand> login`) can't be copied. Turn them into a "<us> vs <them>" or "<them> alternatives" comparison page.
- **Page types that win repeatedly** across competitors (calculators, templates, comparison hubs, location pages) are patterns worth copying as a type, not one page at a time.
- Note what each kept page would become for us, and why we can do it as well or better (our data, cases, product).

## Records

Append to `pools/competitors.md`, one dated section per batch:
`competitor page | traffic | main keywords | volume | difficulty | what we'd make | picked`.
