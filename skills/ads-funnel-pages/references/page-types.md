# Page Types

What each funnel page must contain. Layout, style and motion still follow `website-builder` and the approved `work/design.md`.

## Presell / Advertorial (Bridge Page)

Warms a cold visitor from an ad before they see the offer: names their problem, explains the mechanism, makes the offer the obvious next step.

- **Look:** an editorial article or a personal story, not a store. Readable column (≈ 680–760 px), real headline, byline or publication-style header, images that illustrate the story.
- **Structure:**
  1. "Advertisement" label above the headline.
  2. Headline that continues the ad's hook (same angle, same promise; the click should feel like the next sentence).
  3. Lead: the reader's situation in their words.
  4. Why it happens / why the usual fixes fall short (the mechanism).
  5. The discovery or solution, then the product as one way to get it.
  6. What's inside / how it works, proof the user confirmed, guarantee if real.
  7. CTA to the go page, repeated at natural points (after the mechanism, after proof, at the end); a sticky mobile CTA is fine.
  8. Footer disclosures: advertising disclosure, affiliate disclosure if any, "not medical/financial advice" where relevant, non-affiliation with platforms named on the page, privacy, terms, contact.
- **One presell per angle.** A new audience pocket or angle from ad research gets its own presell (or its own headline and lead), not a word swap.
- **Indexing:** `noindex` unless it is real, original content meant to rank.
- **Events:** `presell_cta_click` on every CTA (`data-track`), optionally `scroll_50` via `window.votrix?.track?.()`.

## Go / Redirect Page

A neutral hop between the presell and the offer. It exists so the destination can change (new offer, split test, tracker rotation) without touching the presell or the ads, and so every outbound click is counted.

- Start from [../templates/go.html](../templates/go.html).
- `<meta name="robots" content="noindex, nofollow">`; not in any sitemap.
- Redirects every visitor the same way, after the tracking call, with a visible fallback link and a `<noscript>` link.
- Passes the incoming query string (UTM, `clickid`, `subid`) to the destination.
- Optional short "Taking you to the official page…" card with the product image; never content that differs from what the visitor saw in the ad.
- **Events:** the automatic `visit`, plus `go_redirect` right before leaving.
- With a tracker (BeMob, Voluum, RedTrack…), the destination is the tracker's click URL; see [tracking.md](tracking.md).

## Lead-Magnet Opt-In

Trades a free resource (guide, checklist, quiz result, discount) for an email, to feed the email funnels.

- Headline names the resource and the result; 3–6 bullets of what's inside; an image of the resource; testimonials only if confirmed.
- Form: email (name optional), a consent line saying what they will receive and how often, honeypot field. Provider per `website-builder` → `references/integrations.md` (an existing AWeber/Mailchimp/Brevo list is fine).
- On success: `window.votrix?.track?.("optin_submitted")`, then the thank-you page.
- Indexed if it is on the main domain and useful; otherwise `noindex`.

## Campaign Landing Page

One offer, one action, for one campaign: book a tour, start a trial, request pricing, buy.

- Above the fold: who it's for, the outcome of solving their top pain, the action, the product large.
- Then the pain points as icon cards, the solution matched to each pain, benefits as icon cards (for B2B, what it does for the buyer's business too), proof (a calculator, comparison or real numbers), features beside a product visual, real testimonials, the action again, and the form with an icon list of what happens next. Full order: `website-builder` → Conversion Page Pattern.
- Few words, big visuals: each section is an eyebrow, a short headline, one line and a visual, within `website-builder` → Word Budget. The pain block right after the hero is the most visible part of the page; every feature has a picture, clip or large icon.
- Form or booking embed on the page; phone link for local businesses.
- **Events:** `lead_cta_click` on CTAs, `lead_submitted` (or `booking_done`, `purchase_done`) on confirmed success.
- A link back to the main site in the footer is fine; no full nav.

## Thank-You Page

- Confirms what happened and what comes next (check your inbox, we'll call within 1 business day, download here).
- One next step: book a call, follow on social, see the offer, join the list.
- `noindex`. Fires the outcome event here only if the form itself could not.

## SEO Content Site

Earns organic traffic and sends it into the funnel. Built with the full `website-builder` flow and its SEO pass.

- Multi-page: topic hubs and articles answering what the buyer searches, each with a contextual CTA into the presell, opt-in or landing page.
- On the main domain or its own content domain; real authorship and useful content, not thin pages built for links.
- Keyword research with `votrix tools seo`; ongoing articles can go to the SEO specialist agent (`website-builder` → `references/delegation.md`).
- **Events:** `content_cta_click`, plus the destination page's events.
