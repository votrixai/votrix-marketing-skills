---
name: seo-technical
description: Checking whether Google and AI can crawl, read and index the site, with a Google score and an AI-readability score that stay comparable over time. Read for a technical check or when traffic drops site-wide.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Technical

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: can Google crawl and index the site, and can AI crawlers read and cite it?

## Data

- **`robots.txt`** (web fetch): which crawlers are blocked. A 404 means everything is allowed.
- **`sitemap.xml`**: does it exist, how many URLs. Also check sitemap indexes, `.xml.gz` and `Sitemap:` lines in robots.txt.
- **Raw HTML of key pages** (web fetch, no JavaScript): is the body text and heading there, or only a script shell? Look for `noindex` and the canonical.
- **`site_audit_start` → `site_audit_result`**: a whole-site crawl, with broken links, duplicate titles, missing tags and failed checks across every page. Use it for sites beyond a handful of pages.
- **`page_audit`**: one page in depth (status, title, description, canonical, links, LCP, CLS, TTFB, failed checks). Use it for the home page and the key pages, or when the site is small.

## Reading it

- **AI crawlers that read pages for answers:** OAI-SearchBot and ChatGPT-User (OpenAI), Claude-SearchBot and Claude-User (Anthropic), PerplexityBot and Perplexity-User, Bingbot (Copilot, and a source for ChatGPT search). Blocking them means AI can't read or cite the site.
- **Training-only crawlers:** GPTBot, ClaudeBot, CCBot. Blocking them is a business choice, not an error. Mention it without counting it.
- **Google-Extended is not a crawler.** It is a control for Gemini training. Blocking it doesn't affect Google Search or AI Overviews, which use Googlebot.
- **Script-shell pages:** Google renders JavaScript, slowly. Most AI crawlers don't render it at all. A page whose text only appears after JavaScript is nearly invisible to AI.
- **A canonical pointing elsewhere** is often deliberate (variants, parameters). It is an error only when a page that should rank points away, or points to another domain or a 404.
- **Core Web Vitals:** LCP over 2.5 s or CLS over 0.1 is poor. It matters less than indexability, but it hurts on mobile.
- Pages that couldn't be fetched (403, 429, timeout) are listed as "not checked" and never scored.

## Scores (rules v2)

Both scores start at 100. Each issue type is deducted once, however many pages have it. An issue is **site-wide** when more than half the checked pages have it; otherwise it is **partial**.

**Google score**

| Severity | Issues | Site-wide | Partial |
|---|---|---|---|
| Critical | 4xx/5xx on pages that should rank; noindex on pages that should rank; blocked by robots for Googlebot; canonical to another domain or a dead URL | −20 | −10 |
| Important | Missing title or H1; duplicate titles; broken internal links; no sitemap; not HTTPS; poor Core Web Vitals | −8 | −3 |
| Minor | Missing description; title far too long or short; images without alt; no structured data | −2 | −1 |

Home page down, home page noindex, or the whole site blocked for Googlebot → 0.

**AI-readability score**

| Issue | Deduction |
|---|---|
| Each blocked answer crawler (listed above) | −20 |
| Script-shell pages: site-wide / partial | −50 / −20 |
| Key facts (prices, specs, contact) only in images or behind interaction | −10 |

Minimum 0. 90+ good, 70–89 fair, below 70 needs fixing. With fewer than 3 pages checked, list the issues without scores.

Show every deduction with the issue, the URL and the value you saw, so the score explains itself. If the rules change, raise the version and note it on the trend chart.

## Records and handover

- Save the report as `reports/YYYY-MM-DD-technical.html` and append both scores to `history.csv`.
- For each fix, list the URL, what is wrong, and what to change. Fixes go to the local website builder or an approved remote builder as one list (`seo-flow`).
