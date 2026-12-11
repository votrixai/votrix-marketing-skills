# Affiliate Bridge Templates Guide

Two proven direct-response bridge patterns observed in active Meta → ClickBank funnels. Keep every page plain, scannable, mobile-first (390px), and under 680px max width on desktop.

## 1. Clean Guide (`templates/clean-guide.html`)

Modeled on disclosed affiliate buying guides (e.g., Wellnook Health / ProDentim). Highest account-survival rate on Meta for supplements and health offers.

**Anatomy (top to bottom):**
1. **Top disclosure bar:** `Advertisement. <Site Name> is an independent affiliate, not the maker of <Product>. We may earn a commission if you buy through a link on this page.`
2. **Minimal masthead:** Text-only publication name (no navigation links, no search bar, no hamburger menu).
3. **Category eyebrow pill:** e.g. `ORAL CARE · 3-MINUTE READ` or `WELLNESS GUIDE · UPDATED 2026`.
4. **Short punchy headline (3–8 words):** Matches the ad's exact opening friction (e.g. `Brush. Floss. And?`).
5. **2–3 line lead:** Explains the category shift in plain language without claiming cures.
6. **Primary high-contrast CTA button + micro-note:** e.g. `See How <Product> Works →` with `Opens the official <Product> page.` underneath.
7. **Hero visual:** Single clean product or editorial image (`< 150 KB` WebP).
8. **3 short scannable sections** (2–3 sentences or 3 bullets each — never spoil the vendor VSL):
   - What it is & why people look at it
   - What to check before trying (ingredients / routine fit / 60-day guarantee)
   - Who it's for / who should skip it
9. **Repeated CTA button** after section 2 and at the end.
10. **Optional lightweight email opt-in box** (below the main CTA so it never hurts Bridge CTR): "Want our 2026 comparison notes & price alerts? Enter your email."
11. **Compliance footer:** Affiliate & ad disclosure, non-medical/financial advice disclaimer, non-affiliation with Facebook/Meta, Privacy / Terms / Contact links.

## 2. Classic Advertorial (`templates/classic-advertorial.html`)

Modeled on classic editorial DR advertorials (e.g., Peter Pete / Brain Sync). Best for VSL-driven offers where curiosity drives the click.

**Anatomy (top to bottom):**
1. **Centered `ADVERTORIAL` micro-label** at the very top.
2. **Bold editorial headline** continuing the ad's curiosity hook.
3. **Optional yellow-highlighted subheadline** (`background: #fff100`) naming the specific ritual or discovery teased in the ad.
4. **Clickable teaser image** (with subtle centered play-button icon if leading to a VSL — image clicks go straight to the same CTA destination; no real embedded video player in V1).
5. **Full-width high-contrast CTA button** directly below the image (`WATCH THE 8-MINUTE DISCOVERY →`).
6. **Short story/mechanism copy (250–450 words, 1–2 sentences per paragraph):**
   - Reader's everyday frustration
   - Why conventional approaches miss the root issue
   - Tease of the discovery — stop before revealing the full VSL pitch
7. **Second CTA button** at the bottom of the story.
8. **Optional lightweight email opt-in** + **Compliance footer**.

## V2 Split-Test Rule (Video Presell)

Only after V1 (Clean Guide or Classic Advertorial) has live traffic data (`CPC`, `Bridge CTR`, `Real EPC`):
- Duplicate the winning V1 page to `/v2-video`.
- Test a short 30–60s teaser video or animated GIF above the CTA against the V1 static image, keeping the exact same ad and tracker `tid` split.
- Record the verdict in `learnings.md`.

## Copy Guardrails (Meta Policy)

- Never use "you" + personal medical attributes ("Do you suffer from diabetes/gum disease?"). Frame in third-person or daily-habit terms ("Why brushing alone still leaves morning breath…").
- Never promise cures, regrowth, guaranteed weight loss, or guaranteed income.
- Never fabricate doctors, news outlet logos, countdown timers, or unverified reviews.
- Never display FDA or government-agency-style badges/logos on supplement or affiliate bridge pages.
- Never build deceptive micro-quiz buttons where negative answers (e.g. "No, Not Needed") hard-redirect to a sales HopLink — Meta flags this as misleading functionality. Any quiz must be genuine interaction or use honest, clearly labeled CTA buttons.
