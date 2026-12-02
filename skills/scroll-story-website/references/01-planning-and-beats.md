# Stage 1 — Qualification, Style Direction, and Beat Sheet

## 1. Qualification Gate (Should You Use This Style?)

Use a scroll-story hero **only** when all three conditions hold:

1. **Page role**: the page is a brand homepage or a flagship product launch page.
2. **Business type**: brand-led physical product (DTC hardware, audio, coffee, furniture, apparel hero piece), hospitality/architecture/travel space, portfolio showcase, or flagship event.
3. **Camera-visible value**: what makes the offering remarkable can be *seen* on camera (form, material, engineering detail, spatial atmosphere).

**Do not force scroll-scrubbing on**:
- Pure SaaS dashboards, developer tools, or consulting services (use crisp interactive demos or UI motion instead).
- Multi-SKU catalogs, pricing tables, FAQ, contact, or blog pages (visitors need fast scanning, not scrubbed video).
- More than **1–2 page types** per website.

If a client asks for a "cinematic" look on a non-qualifying business (e.g. an industrial B2B factory or SaaS app), deliver dramatic typography, lighting, and a standard autoplaying film/motion hero — **not** scroll-scrubbed frames — and explain why in one sentence.

---

## 2. Anti-Template Visual Direction

Before designing or writing CSS, make concrete decisions anchored in the actual business. Replace vague adjectives ("modern", "premium", "minimal") with visible nouns and origins.

Document these five choices in `work/design.md`:

1. **Material World (4–6 tangible objects/textures from the business)**:
   - Physical product: raw materials, surface finishes, seams, craft process (e.g. *roasted beans with center crack, cherry-red coffee fruit, matte kraft bag stencil*).
   - Hospitality / space: local stone, tide sand ripples, plaster walls, timber joinery.
   - Portfolio: film sprocket holes, darkroom safelight, cotton rag paper.
2. **Design Judgment (1 sentence)**: who is visiting, what they care about most, and the single thing they must remember.
3. **Concept Spine (1 named organizing metaphor derived from the Material World)**:
   - e.g. *Collection* (gallery pedestal), *Journey* (stops along a path), *Precision Instrument* (calibrations and tolerances), *Stage* (spotlight on one protagonist), *Archive* (numbered plates and records).
4. **System Choices (pick 1 per row, each citing its source)**:
   - **Ground tone**: bright paper · intentional dark (tinted to a real material, never generic `#000` + purple glow) · bold solid · quiet neutral.
   - **Background character**: subtle grid/dots · solid with gentle depth · full-bleed imagery · material grain.
   - **Typography voice**: clean sans · refined editorial sans · expressive display · condensed industrial display · serif + sans editorial pairing · Swiss rational grid.
   - **Section cadence**: modular blocks · alternating editorial spreads · poster-stacked narrative · gallery-led · asymmetric flow.
   - **One second-glance detail** (used in one place only): asymmetric bleed, oversized index numeral, material divider line, narrow vertical margin note, or macro texture crop.
5. **Accent Discipline**: name the exact elements the brand accent color may touch (e.g. primary CTA + active indicator only). Never wash the whole page in one tint.

### Layout Anti-Patterns to Avoid
- Adjacent sections repeating the same layout structure.
- Generic 3-column equal-width feature cards or 3-step icon-plus-arrow rows.
- Stacked icon badges in circles/pills, fake star-rating bars, logo marquees, or meaningless vanity counters.
- Repeating the exact same product photo across multiple sections.
- Floating sparkles, neon gradients, glowing orbs, or generic "AI" symbols.

---

## 3. Page Architecture: Split Content Cleanly

A scroll-story page has **two distinct halves** (≤ 6 total sections):

| Half | Role | What Belongs Here | Hard Constraints |
|---|---|---|---|
| **1. Scroll Story (Hero, counts as 1 section)** | Emotional hook and visual proof | Form, material, craft detail, internal mechanism, spatial reveal — ending on the full hero silhouette | 2–4 beats · 6–10 s total · **zero people/faces/hands** · 1 headline (+ optional short subline) per beat · **no UI overlays, badges, or stat numbers** |
| **2. Below-the-Fold Sections (2–4 sections)** | Persuasion, detail, and conversion | People using the product, lifestyle contexts, specs & comparison tables, pricing/options, reviews, FAQ, forms | First section below the scroll story **must match the tone and luminance of the film's final frame** so the handoff feels seamless |

---

## 4. Choose 1 of 3 Filming Styles

Pick the filming style before writing your beat sheet:

| Style | Camera / Cut Structure | Beats | Scene Rules | Best For |
|---|---|---|---|---|
| **Camera Push** | One continuous shot from opening frame to closing frame (dolly in/out, rack focus, light sweep, subject turn) | 2–3 | Single space, **zero cuts** | Spaces, architecture, hospitality, brand mood, portfolios |
| **Product Orbit** | One continuous motion-control orbit around the product — scrolling feels like turning it in your hands | 2–3 | Single space, **zero cuts** | Physical products whose form, finish, and craftsmanship sell the item |
| **Chaptered Cuts** | Multiple distinct shots sharing one unified color grade (e.g., wide → macro detail → full reveal) | 3–4 | May switch angle/scale/setting; **`Hard cut.` occurs only while a beat title holds on screen** | Multi-feature hardware, working mechanisms, or raw-material-to-finished-product stories |

---

## 5. Build the Beat Sheet (`work/beat-sheet.md`)

Use [templates/beat-sheet.md](../templates/beat-sheet.md). Every beat advances a single visual narrative (e.g., dark → lit, far → close, detail → whole) — never a disjointed feature checklist.

Example (Wireless Headphones — **Product Orbit**, 3 beats, 9 s):

| Beat | Purpose | Visual Action (No People) | Headline | Text Zone | Est. Stop (s) |
|---|---|---|---|---|---|
| 1 | First impression | Headphones in near-darkness; camera begins orbiting from front 3/4 as a single hard rim light sweeps the matte shell | Quiet, down to the last detail. | Bottom-left | 0.0 |
| 2 | Comfort craft | Camera orbits to side profile; ear cushion gently compresses 4 mm and rebounds, showing stitched leather and foam texture | Wear them all day. Forget they exist. | Bottom-right | 3.5 |
| 3 | Full reveal | Camera arcs back to front and pulls wide; complete headphones stand centered against soft black | Studio One | Center-bottom | 9.0 |

**Beat rules**:
- Never depict invisible effects with cliché glowing airwaves, sound ripples, or CGI energy trails — let the headline carry invisible benefits.
- Never show hands pressing buttons or people wearing the product; show the product working on its own or physical trace of use.
- **Estimated stop timestamps** are initial targets; after video QA (Stage 3), overwrite them with the **actual frame timestamps** where each beat lands cleanly.

---

## 6. Optional Full-Page Design Reference (`votrix tools ui`)

Generate **one** tall full-page visual reference before coding so typography, spacing, section alternation, and the handoff from the hero's final frame into Section 2 are locked visually:

```bash
votrix tools ui explore design
votrix tools ui run design \
  --mode page \
  --type "<product or brand category>" \
  --brief "Full launch page in N sections. Story: <1-sentence arc>. Style: <design.md summary>. Section 1 (Scroll Story Hero): show Beat 1 visual (<description>) with headline '<Beat 1 headline>' in <text zone>; zero people, no UI chrome or stat badges; subsequent scroll beats reveal <Beats 2..N>. Section 2 (<name>): <layout, visual, copy, tone matching final hero frame>. Section 3... Avoid: 3-column icon cards, repeated product photos." \
  --asset ./assets/product-original.jpg \
  --out ./design/home
```

Check the downloaded design image:
- Hero matches Beat 1, has zero people, and keeps the text zone clean with strong contrast.
- Section 2's background tone and luminance bridge naturally from the film's final frame.
- **Remember**: this image carries text and layout — **never crop or extract video keyframes from it**.
