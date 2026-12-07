---
name: seo-page-writing
description: Outlining and writing a page that ranks on Google and gets cited by AI, and finding why an existing page doesn't rank and what to change. Read before an outline, a new page's copy, or a page update.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Page writing

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


## Before writing: read what ranks

- `google_results` for the target keyword (for a question, the closest fan-out search). Note People Also Ask and related searches.
- Read the top 3–5 pages in full. Note their headings, what they all cover, and what none of them has.
- Check our site (`sitemap.xml`, site search) for a page on the same topic. If one exists, update it instead of writing another.

## The outline

- **Match the type, format and angle of the top 10.**
  - Type: article, product page, landing page, comparison.
  - Format: list, guide, versus, tool.
  - Angle: what the top results stress.

  Get these wrong and nothing else saves the page.
- Cover the sub-topics most of the top results cover. Add questions from People Also Ask, related searches, AI fan-out and the Reddit or forum threads. Merge near-duplicates.
- Headings use the way people actually ask.
- Mark the special blocks: comparison table, key takeaways, FAQ, trust block, CTA. Mark where images go.
- List what only the user can give: their numbers, cases, prices, product details, the author and credentials.

## Writing

| Do | Why |
|---|---|
| Open each section with a direct answer of 30–60 words, then 2–3 short paragraphs | Featured snippets and AI take the direct answer at the top |
| Make every paragraph stand alone. No "as mentioned above", no "it" pointing to another paragraph | AI cuts pages into passages and quotes them one at a time |
| Put the target keyword in the title, H1 and first paragraph; variants in headings and body | The basic page signal |
| Put a trust block at the top: author and credentials, last updated, 1–2 sources, a 40–50 word summary | Google weighs experience, expertise, authority and trust (E-E-A-T) |
| Add a separate key-takeaways block | Easy to skim, easy to quote |
| Include what only we have: our data, cases, product specifics | Being as good as the others gives no reason to rank above them |
| Give exact numbers with source and year | Credibility. AI prefers to cite sourced facts |
| Use comparison tables with real criteria and a source for each fact | Comparison searches and AI answers lift tables |
| Use short sentences and common words, and explain a term the first time | A 12-year-old should follow it. Many readers are not native speakers |
| Never invent numbers, cases, customers, quotes or reviews | What isn't given or sourced stays out |

- **Title:** under about 60 characters, the keyword near the front, a reason to click.
- **Description:** about 150 characters, saying what the page answers.
- **Structured data:** choose by page type (Article, Product, FAQPage, LocalBusiness, Organization). It helps search engines and AI understand the page. Don't promise rich results: Google dropped HowTo rich results and shows FAQ rich results only for government and health sites.

## Updating a page that doesn't rank

1. Read the page (web fetch) and run `page_audit` on it.
2. Work out its target keyword from the title, H1 and body. Confirm it with the user. Get its variants with `keyword_tree`.
3. **Check intent first:** if the top 10 is clearly a different kind of page, rewriting won't help. Recommend another keyword or a new page instead.
4. Find the gaps, biggest first:

   | Gap | Look for |
   |---|---|
   | Content | Sub-topics the top results cover and we don't; PAA and fan-out questions; missing variants |
   | Quality | Original data, real cases, product detail, author; outdated facts and years |
   | Page signals | Keyword and variants in the title, H1, first paragraph and headings; a title that sums up the page |
   | Technical | What `page_audit` flags |

   If the site's authority is far below the top results, say so once. Copy alone may not be enough.
5. Write each change as what changes, why, and the new text. Then hand it over as a page brief (`seo-flow`).
