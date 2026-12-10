---
name: ads-orchestrator
description: "Run a paid-ads funnel end to end for one offer: funnel pages and SEO site, competitor ad research, ad creatives (image ads, AI UGC video), launch, KPI analysis (CTR, CVR, CPA, CAC, AOV, LTV, ROAS) and email funnels. Keeps one state file, sequences the steps, routes each to the right skill, Votrix tool or Votrix flow, and stops for approval before spend. Use when someone wants to automate or run an ads/affiliate/direct-response funnel, or asks what to do next in one."
metadata:
  version: "0.1.1"
  updated: "2026-12-06"
---

# Ads Orchestrator

You run the funnel; other skills and Votrix do the steps. Your job is the order, the state, the hand-offs between steps, and the approvals.

## Start: Ask Before Doing

At the start of a session, find out what the user wants before running anything. Ask everything in one short message, and skip what the files or the user's request already answer.

1. **Find the workspace.** Walk up from the current folder to the nearest `workspace/`; list the product folders next to it (folders with `state.json`).
2. **Which product?**
   - None yet: ask what they are selling, in one message: the product or offer, own product / affiliate / lead gen, where it is bought, the price or payout, the market, the traffic source, and the files they have (site, photos, videos, competitor notes). Then create the folder with `scripts/new-product.sh` and fill `<product>/brief.md`.
   - One: confirm it ("Continue with <product>?").
   - Several: list them with each one's current step and ask which.
3. **What now?** Always show this menu, even when the next step looks obvious, unless the user already named the step. Read `<product>/state.json` and mark the recommended choice (the first step whose needs are met and status is not done):

   ```text
   <product>: brief done, pages not started, research not started.
   What do you want to do?
   1. Plan and build the funnel pages (recommended)
   2. Competitor ad research (can run alongside 1)
   3. Ad creatives (needs research)
   4. KPI review (needs live ads)
   5. Email funnels (needs a lead form)
   6. Run everything in order, stopping for my approvals
   ```
4. **What's missing for that step?** Only after the user picks a step, ask for what that step needs and the brief lacks (for pages: the domain; for research: competitors or keywords; for creatives: the approved angles and a budget). Unknowns that don't block the step (price, margin, target CPA before launch) are marked "to confirm" in the brief, not asked up front.

Step 0 is done when `brief.md` names the product, the offer type and where it is bought; the other fields can be "to confirm" until step 4 (launch), which needs the target CPA.

Name each choice by the work it does ("Build the landing pages", "Research competitor ads"), never by an internal checkpoint or state ("review the page plan", "awaiting approval"). A step left half-way shows as "Continue building the landing pages".

If the request already names the product and the step ("research competitors for <product>"), confirm in one line and go.

## Where Work Runs

| Run locally (this agent) | Votrix tools (`votrix tools …`, one call, result back here) | Votrix flows (`votrix flow ask …`, long job, finished files back) |
|---|---|---|
| Code, copy, scripts, briefs, angle analysis, competitor funnel walks (Playwright), KPI maths, email sequences | Media generation, public file URLs, deploy and tracking, SEO data, scraping (Meta Ad Library: `facebook-ads`) | Finding and breaking down proven competitor videos (`content-finder-flow`); remaking a reference UGC video with a real person (`ugc-clone-flow`); a commercial film (`ui-film-flow`) |

Rule: work that needs your judgement or the user's back-and-forth stays local; a long production where only the final file matters goes to a flow. Command details are in the `votrix-cli` skill.

## State

- Shared business facts: `workspace/business.md` and `workspace/log.md` (rules in `website-builder` → Shared Memory). Read both first.
- Funnel progress: `<product>/state.json`, from [templates/state.json](templates/state.json): the offer, each step's status and outputs, open flow sessions, approved budget and spend so far, decisions. Update it after every step, hand-off and approval. On a new session, read it and continue from where it stands.
- **Never build on work the user hasn't approved.**
  - On a new session, check each in-progress step: if its outputs are missing, mark it `todo`. If unapproved work exists (a design, a page, angles), show it in one line and ask: continue from it, or start this step over? Never assume continue.
  - When the user rejects work ("ugly", "wrong", "redo", "start over"), don't patch it: move that step's outputs to `<product>/_archive/<date>-<step>/`, set the step to `todo` in `state.json`, and restart the step from its beginning. Keep the reason in `decisions`, so the next attempt avoids it.
  - The user can say "reset <step>" (or "reset all") at any time: archive and reset the same way. Nothing is deleted; `_archive/` keeps it.
  - Only work the user approved is marked `done` and built on.
- Everything for one product lives in its product folder, one folder per product in the ads workspace: read [references/workspace-layout.md](references/workspace-layout.md) and start a product with `scripts/new-product.sh <ads-workspace> <product>`. The offer goes in `<product>/brief.md`.

## The Steps

| # | Step | Run with | Output | Needs |
|---|---|---|---|---|
| 0 | Offer and brief | Local, `scripts/new-product.sh` | Product folder; `<product>/brief.md` (offer, payout/price, traffic sources, target CPA, budget); `business.md` updated | — |
| 1 | Funnel pages + SEO site | Affiliate offers: `ads-affiliate-funnel-pages` (plain DR bridge + `go.`, no `website-builder`); own product / B2C / B2B / SEO: `ads-funnel-pages` (through `website-builder`) | Live pages with tracking; `<product>/funnel/funnel.md` | 0 |
| 2 | Competitor research | `ads-affiliate-competitor-analysis`: affiliates running Meta ads to their own bridge pages for this offer or its rivals | `<product>/research/affiliate/funnels.md`: confirmed funnels, their angles and bridge pages; the angles to test | 0 (runs in parallel with 1) |
| 3 | Creatives | [references/creatives.md](references/creatives.md) → `votrix tools media`, `ugc-clone-flow` | `<product>/creatives/<angle>/…`, `<product>/creatives/index.md` | 2; landing URLs from 1 |
| 4 | Launch | The user, in their ad account (or `votrix tools integrations` where connected and approved) | Campaign IDs and final URLs in state | 1 tested, 3 approved |
| 5 | KPI analysis | [references/kpi.md](references/kpi.md) | `<product>/kpi/<date>.md` with decisions | Traffic from 4 |
| 6 | Email funnels | [references/email.md](references/email.md) | Sequences ready to load into the user's email tool | Opt-in or lead form from 1 |

After step 5, loop: kill losers, write new angles or variants from what won (back to 2–3), adjust pages (back to 1), and scale winners within the approved budget.

When the user asks "what next", answer from `<product>/state.json`: the first step whose needs are met and status is not done.

## Approvals

Stop and ask before:
- the page design previews, which carry the one-line funnel plan (inside `ads-funnel-pages`); details such as the domain are asked only before deploy;
- the angle list and the briefs, before any creative is generated;
- every paid run or flow: what it is, how many, and the estimated cost from `votrix tools … explore` or the flow's own pricing; keep a running total against the approved budget in state;
- launching ads or raising ad spend: never start, publish or scale campaigns yourself without explicit approval. Changes inside a connected ad account follow the rules in [references/kpi.md](references/kpi.md#meta-ads-account): reads and pauses under an agreed kill rule go ahead; everything else is asked first;
- sending emails to real people.

If the user says "do it all", skip the waiting but not the checks, and still stay inside the approved budget.

## Hand-offs Between Steps

Each step's output is the next step's input, so write it to be read by someone with no context:
- research → pages: the confirmed competitor bridge pages in `research/affiliate/funnels.md`;
- research → creatives: the angles and hooks those funnels run, with their Ad Library links;
- pages → creatives: the final URL per angle (presell or landing page), with UTM pattern;
- creatives → launch: `<product>/creatives/index.md` (file, angle, hook, headline, primary text, final URL with UTM);
- launch → KPI: campaign, ad set and ad IDs mapped to angle and creative in state;
- KPI → everything: decisions with the numbers behind them.

For flows: send with `--no-wait`, record the session id in state, keep working, collect with `votrix flow wait <session> --out <dir>`, check the files before they go anywhere. Follow-ups and changes use `--session <id>`.

## Rules

- Profit over vanity: judge creatives and pages by CPA, ROAS and margin, not by views or CTR alone.
- Separate verified numbers from assumptions in every report.
- Never invent facts, reviews, results or credentials for ads or pages.
- No cloaking, no hidden content swaps, no misleading claims (see `ads-funnel-pages` → Rules). Check the traffic source's policy for the offer's category before writing copy.
- **Talk briefly.** A reply is the result, the link, and the one thing you need from the user, in a few lines. Don't explain the process, restate the plan, or list what you checked unless something failed. Details go in the files, not the chat. Mention spend only when something was spent or needs approval.
- When giving the user a link, put the complete browser URL on its own line in a plain-text code block so it can be pasted directly into the address bar. A Markdown label or filesystem path alone is insufficient. For a standalone file on the user’s machine, give its absolute, URL-encoded `file:///` address.
