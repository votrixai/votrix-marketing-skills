---
name: seo-analytics
description: Measuring where a site stands and what changed. Visitor traffic and conversions, Google rankings (real from Search Console, or estimated), AI visibility, compared with earlier periods and charted as trends. Read when the user asks how the site is doing, at the start of work, and after pages go live.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Analytics

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: how many people come, from where, what they do, where we rank on Google, whether AI recommends us, and what changed since last time.

## Data

| What | Where from |
|---|---|
| Visits, sources, pages, devices, conversions | GA4 through `tools integrations` when connected: organic sessions by landing page, engagement, conversions. `site track events` and `funnel` for Votrix-hosted sites. With neither, say it can't be seen and offer to connect GA4 |
| Google clicks, impressions, CTR, position, top queries and pages | Search Console through `tools integrations`. This is real data, last 28 days, compared with the 28 days before |
| Ranking estimate when Search Console isn't connected | `domain_keywords` (sort by traffic): keywords ranked, position spread, estimated traffic, keywords with an AI Overview. `domain_pages`: top pages. `backlink_summary`: authority and referring domains |
| AI visibility | The latest run in `seo-ai-visibility`. If it is over 30 days old, offer a new one |

## Reading it

- Label every number as **measured** (site track, GA4, Search Console) or **estimated** (database). Never mix the two in one trend line.
- **Competitive difficulty:** the highest keyword difficulty among our keywords in the top 10. It is the ceiling `seo-keywords` filters against.
  - With no top-10 keyword yet, use 10.
  - Write it into `site.md` with its date and whether it is measured or estimated.
- High impressions with low CTR means the page ranks but the title and description don't win the click.
- Position 8–20 with real impressions is the cheapest gain: improve those pages first.
- A traffic drop on one page points to a ranking change; a drop on every page points to a technical problem or seasonality. Check before you explain it.
- GA4 and site track count visits differently. Pick one as the source for a trend and don't switch midway.
- For a single page after it goes live, compare its own visits, rankings and AI mentions before and after, not the whole site.

## Records and trends

- Save each measurement as `analytics/YYYY-MM-DD.md`. Never edit it afterwards.
- Append one row per metric to `history.csv`: `date,metric,value,kind(measured|estimated),source,note`.
- Chart the trends from `history.csv` in the report. Mark on the chart where the question set, competitors or tracking changed.

## Report

Write a single HTML report and return a clickable local file link. It contains:
- one line on traffic, Google and AI;
- the details;
- the change since last time, with trend charts;
- the two or three things most worth doing next.

Data you couldn't get is named as missing and left out of the conclusions.
