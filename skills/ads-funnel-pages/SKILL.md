---
name: ads-funnel-pages
description: "Plan and build the pages of a paid-traffic funnel for own products, B2C/DTC ecommerce, B2B lead generation, and SEO content sites: campaign landing pages, lead-magnet opt-in pages, thank-you pages, noindex go/redirect hops, and SEO sites. Decides the funnel architecture and domain/subdomain plan, writes a brief per page, builds each page through `website-builder`, wires tracking end to end (`references/tracking.md` + `templates/go.html`), and tests the full click path. Use for B2C, B2B, own-product, or SEO funnels. For paid affiliate bridge pages (ClickBank, BuyGoods, Digistore24), use `ads-affiliate-funnel-pages` instead (which reuses this skill's `tracking.md` and `go.html` without `website-builder`)."
metadata:
  version: "0.1.2"
  updated: "2026-12-10"
---

# Ads Funnel Pages

This skill decides **which pages a funnel needs, where each lives and how they connect**. Building each page (references, material, code, checks, deploy) follows the `website-builder` skill: read its `SKILL.md` before the first page. Commands are in the `votrix-cli` skill.

> **Affiliate bridge pages (ClickBank, BuyGoods, Digistore24, etc.):** use the dedicated `ads-affiliate-funnel-pages` skill instead of routing through `website-builder`. It reuses this skill's `references/tracking.md` and `templates/go.html`, while applying fast, plain DR article templates, `robots.txt` + `noindex`, and affiliate QA.

Requires both companion skills installed:

```bash
npx skills add votrixai/votrix-marketing-skills --skill website-builder
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
```

## Start

1. Read the shared `workspace/business.md` and `workspace/log.md` (see `website-builder` → Shared Memory). Work inside the product folder (`ads-orchestrator` → `references/workspace-layout.md`): read `<product>/brief.md`, and if `<product>/state.json` exists, `ads-orchestrator` is running the funnel: read it too, and record your progress there. No product folder yet? Create one with `ads-orchestrator`'s `scripts/new-product.sh`.
2. If `<product>/research/affiliate/funnels.md` exists, read the competitors' confirmed bridge pages before planning.
3. Know the **offer** from the brief: what is sold, where it is bought, the price or payout, the traffic source. Ask only if the brief can't say what is sold or where it is bought; everything else defaults (US, English, Meta) and is noted as an open item.

## 1. Choose the Architecture

| Situation | Architecture |
|---|---|
| Selling someone else's offer (affiliate, CPA, CPL) or a direct-response product to cold paid traffic | **Offer funnel**: ad → presell page → go page → tracker → offer. A root-domain opt-in builds the email list |
| Own product or service, buyer decides on the page (ecommerce, SaaS, info product) | **Direct funnel**: ad → campaign landing page (or presell → landing) → checkout → thank-you |
| Local business or high-ticket service, the sale happens in a call or a visit | **Lead funnel**: ad → campaign landing page with form or booking → thank-you → email/SMS follow-up. Main site carries SEO |
| Organic traffic is the goal | **SEO content site**: many useful pages on one domain, each with a CTA into the funnel |

Funnels combine: an SEO content site can feed the same presell or opt-in pages that ads feed.

Rule of thumb: **B2C and affiliate offers use the presell** (cold traffic needs warming before it buys). **B2B** (quotes, demos, high-ticket equipment and services) **goes straight to the point**: ad → landing page with the form → thank-you. No presell for B2B by default. Consider one only when the data shows a problem it solves: good ad CTR but a low form conversion rate (visitors need convincing first), or enough leads but poor lead quality (visitors need filtering first). Then test it against the direct page.

## 2. Plan Domains and Pages

Write `<product>/funnel/funnel.md` from [templates/funnel.md](templates/funnel.md): one table (page, host and path, indexed, where the CTA goes, events), the path to test, and at most three open items. Keep it under 25 lines. Page content, form wiring, compliance and the test plan belong in the page briefs (§3) and the test (§5), not here.

One host, one job. Use these defaults unless the user already has hosts in place.

**Offer funnel**

| Host | Serves | Indexed |
|---|---|---|
| `en.example.com` | Presell / advertorial pages, one path per angle (`/a`, `/b`). The subdomain is the language: add `de.`, `fr.`, `es.` … when the funnel goes to other markets, one presell set per language | No: `noindex` (made for ads, thin or duplicated for search) |
| `go.example.com` | Go / redirect page, sending every click to the tracker or the offer | No: always `noindex, nofollow` |
| `example.com` | Lead-magnet opt-in, or the main or SEO content site | Yes, in `sitemap.xml` |
| `example.com/thank-you` | Thank-you pages | No |

**Direct and lead funnels**

| Host | Serves | Indexed |
|---|---|---|
| `example.com` | Main site; SEO is done here | Yes, in `sitemap.xml` |
| `go.example.com` | Campaign landing pages (book, trial, pricing), one path per campaign | Your call: `noindex` if it duplicates main-site pages |
| `example.com/thank-you` or `go.example.com/thank-you` | Thank-you pages | No |

`go.` means the redirect in an offer funnel and the campaign landers in a direct or lead funnel; a funnel uses it for one of the two, never both.

Naming rules:
- The presell host never sounds like an ad: no `offer.`, `deal.`, `promo.`, `buy.`, `track.`, `aff.`. Visitors and ad reviewers both read it.
- A tracker (BeMob, Voluum, RedTrack…) uses its own domain, or a custom tracking domain such as `trk.example.com`; never `go.`.
- No language plans at all? `en.` is still the default, so new markets need no renaming.
- SEO authority builds on the domain whose pages earn it. Put content meant to rank on the main domain (or its own content site), not on single-page presells.
- Each host is a separate Votrix site (`votrix tools site deploy … --name <site>`), connected to its subdomain with `votrix tools site domain add <site> <host>`. Each host is built as its own `website-builder` project in `<product>/sites/<host>/`; record its site name in that project's `memory.md` and in `<product>/state.json`.

**No checkpoint here.** Pick the defaults yourself and write `funnel.md` without asking. Don't ask for the domain, form IDs, booking links or other details before the design: build with placeholders, list them as open items, and ask for them only before deploy.

**The first thing the user sees is the design** (§3): 2–3 preview images of the main page plus one line of plan. One approval covers both:

```text
<page> → <next page> (<host>, indexed or not).
[3 preview images]
Pick 1, 2 or 3 (or say what to change), and I'll build it.
```

After the pick, build all pages on that host together (the main page plus its thank-you, privacy and terms) in the chosen style; only a new main page type, such as a presell on another host, gets its own previews.

## 3. Brief and Build Each Page

For each page, write `<product>/funnel/pages/<page>.md`: page type, goal, the one action, CTA destination, angle and hook if it comes from ad research, proof the user confirmed, required compliance elements, tracking events. Use the spec for its type in [references/page-types.md](references/page-types.md).

**Pain points and solutions** come first in every brief that sells or collects leads (presell, landing, opt-in):
- Take the pains from research: the hooks competitors keep running and what their bridge pages answer (`research/affiliate/funnels.md`), and the user's material (reviews, sales notes, FAQs). Rank them by how much they cost the buyer.
- Match each pain to this product's specific answer and the proof the user can back. The ad's angle decides which pain leads: the page opens on the pain the ad called out.
- Each pain, solution and benefit gets an icon idea; they become icon cards on the page (`website-builder` → rules 11–12).
The brief's pain/solution block becomes the page's `work/message.md`.

Then build it with the `website-builder` flow:
- Skip the intake checkpoint: `business.md`, the brief and the user's materials (`materials/`, `assets/inbox/` or wherever they put them) answer it. Ask nothing before the previews unless something blocks the design itself.
- Benchmark live pages before the previews (`website-builder` → Benchmark Live Pages First): a design leader close to the product (Apple for premium hardware, for example), category leaders, and the competitor bridge pages in `<product>/research/affiliate/funnels.md`. Screenshot them in a real browser and attach the best to the design prompts.
- Keep the visual-reference checkpoint for each new page type: never skip it to save a step. A landing page follows `website-builder` → Conversion Page Pattern unless its benchmarks show a better order. A presell looks like an editorial article, not like the brand's homepage.
- Use the user's material as `website-builder` → rule 8 says; the default page plan never overrides it.
- Build each host in `<product>/sites/<host>/` (its `site/` is what deploys). Media comes from `<product>/assets/assets.md`. Go pages start from [templates/go.html](templates/go.html).

## 4. Wire Tracking

Read [references/tracking.md](references/tracking.md). Use the same event names on every page so the KPI step (`ads-orchestrator` → `references/kpi.md`) and `votrix tools site track funnel` can read the whole path: `visit → presell_cta_click → go_redirect → <conversion>`. Carry UTM parameters and click IDs from the ad through every hop.

## 5. Test the Whole Path

Before any ad spend:
1. Open the ad's final URL with test UTM parameters, on desktop and on a phone width (`website-builder` → `scripts/screenshot.py`).
2. Click every CTA through to the offer or form; confirm parameters survive each hop and the redirect lands on the right destination.
3. Submit a real test lead or test purchase.
4. Confirm the events arrived (`votrix tools site track events <site>`, and the tracker's report if one is used).
5. Check indexing: `noindex` where planned, `sitemap.xml` and `robots.txt` only list indexed pages.

Report the path tested, the results, and each available preview or live URL. When giving the user a link, put the complete browser URL on its own line in a plain-text code block so it can be pasted directly into the address bar. A Markdown label or filesystem path alone is insufficient. For a standalone local preview, use its absolute, URL-encoded `file:///` address. Add the pages to `workspace/business.md` (websites and key pages) and a line to `workspace/log.md`.

## Rules

1. **Same page for everyone.** Never show ad reviewers, bots or certain locations different content from real visitors (cloaking), and never redirect by user agent or IP to hide a page. It breaks every ad platform's policy and gets accounts banned. `noindex` on a go page is fine; hiding what the visitor gets is not.
2. **Disclose.** A presell that reads like an article says it is an advertisement, near the top and in the footer. Affiliate links are disclosed. Testimonials and results are only those the user can prove.
3. **No claims the offer can't back.** No disease, cure or guaranteed-result claims, no fake scarcity, no invented doctors, reviews or news logos. Health, finance and adult offers have extra platform rules: check the traffic source's policy before writing copy.
4. **One page, one goal.** Every CTA serves the page's one conversion. Several entry points into it are fine.
Rules 2–3 govern what you write. For content the user supplied that may break them, follow `website-builder` → rule 8: say what you left out or changed and why, and let the user decide.
5. **Every page has privacy and terms links**, and a contact route; opt-in forms say what the visitor will receive.
