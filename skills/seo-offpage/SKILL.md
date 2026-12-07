---
name: seo-offpage
description: Links and mentions. How our backlink profile compares with competitors, and which sites, lists, platforms and community threads are worth getting a link or mention from, for Google and for AI answers. Read when the user asks about backlinks, authority, or being listed and mentioned.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Offpage

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: how do our links compare with competitors, and where should we get linked or mentioned next?

## Data

- **`backlink_authority`:** rank score for us and the competitors side by side.
- **`backlink_summary`:** backlinks and referring domains for each.
- **`backlink_list`:** who links to us, from which page, with what anchor, where on the page.
- **`backlink_gap`:** domains linking to competitors and not to us.
- **Web search:**
  - unlinked mentions (`"<brand>" -site:<our domain>`);
  - "best <category>" lists and reviews;
  - review and directory platforms in the industry;
  - Reddit, Quora and forum threads asking for recommendations.
- **`google_results`:** for "best <category>", "<category> for <niche>" and "<competitor> alternatives", to find the lists that rank.
- **The latest `seo-ai-visibility` run:** the third-party pages AI cites most.

## Where to look

Choose with the user which of these to pursue:

| Kind | Worth pursuing | Not worth it |
|---|---|---|
| Mentions without a link | Our name in the body text, no link | Already linked |
| "Best of" lists and reviews | Lists several brands but not us, by a publisher that doesn't sell the same thing | A single-product page; a publisher that is a competitor |
| Review and directory platforms | Competitors are listed, we aren't | We're already there |
| Links to competitors, not to us | Link sits in the article body; a media, blog or review site links from few pages | Link in header, footer or sidebar; site-wide links (partners, clients, templates) |
| Community threads | Recent (within a year) threads asking for a recommendation | Closed or old threads |

- Pages AI cites often are worth more than their authority suggests: getting onto them moves AI answers directly.
- Check the lists that already include us for wrong prices, features or descriptions. AI repeats them.
- Toxic-looking links (high spam score) are usually ignored by Google. Don't build a disavow file unless the user has a manual action notice from Google.
- Pages you couldn't open or read are marked "not verified".

## Output

There is no score for links: report the rank scores and counts beside the competitors. Then give a target list, easiest first. For each target:
- the site or page;
- the evidence (who is listed, whether we are, whether there is a link);
- the action: register, ask for a link, ask to be added, correct a wrong fact, or answer the thread.

Save it as `reports/YYYY-MM-DD-offpage.html` and append our rank score and referring domains to `history.csv`.
