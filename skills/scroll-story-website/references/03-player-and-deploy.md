# Step 5 & 6 — Scroll Player, Beat Copy Overlays, Browser QA & Deploy

## 1. Scroll Player & Overlaid Section Copy

Start from [templates/scroll-film.html](../templates/scroll-film.html) and [templates/scroll-film.js](../templates/scroll-film.js).

### How the Sticky `<canvas>` Stage Works
- **`position: sticky; top: 0; height: 100svh;`** keeps the canvas pinned inside a tall scroll track without injecting GSAP pin spacers (no blank bands before or after the film).
- **Default static fallback**: `.film-static` renders stacked beat images with their section titles, descriptions, and CTAs first; `.film-live` starts `hidden`. JS switches to `.film-live` only when `prefers-reduced-motion` is off and the connection is not `saveData`/2G.
- **Hold zone + Play zone per beat**:
  - Every timestamp in `data-stops` gets a **hold zone (`HOLD = 0.6` screens)** where the video pauses on that beat's frame and its overlaid `.film-section[data-stop="i"]` fades/rises into view.
  - Between beats, a **play zone (`max(0.85, (nextStop - stop) * 0.55)` screens)** scrubs smoothly to the next beat's stop frame (scaled gently on 15–30 s clips so total scroll distance stays comfortable instead of exhausting).
- **Frame-chasing RAF + smart preloader**:
  - `tick()` chases `target` smoothly on fast trackpad flicks instead of jumping abruptly.
  - Preloader loads Beat 1 → Beat 2 sequentially first, then expands radially around the user's current frame (`target ± d`, 8 concurrent requests), painting the nearest loaded frame if the user jumps ahead.
- **Single-clock Lenis + GSAP ScrollTrigger**:
  - Bundle `gsap.min.js`, `ScrollTrigger.min.js`, and `lenis.min.js` locally in `site/vendor/` (never rely on unstable CDNs).
  - Always drive Lenis from `gsap.ticker` with `autoRaf: false` and `gsap.ticker.lagSmoothing(0)`; read scroll progress **only** inside `ScrollTrigger.onUpdate`.

### Overlaid Section Titles & Descriptions (`.film-section`)
Every beat overlay supports four clean layers:
- `.film-eyebrow` (optional short beat index or label, e.g. `01 / SILENT ENGINEERING`)
- `<h2>` (crisp headline)
- `<p>` (1–2 sentence section description)
- `.film-cta` (optional action button/link on key beats or final reveal; add `data-track="..."` for funnel tracking)

**Legibility rules**:
- Position each `.film-section` in the clean zone reserved in its keyframe (`.zone-bottom-left`, `.zone-bottom-right`, `.zone-left`, `.zone-right`, `.zone-center-bottom`).
- Add a subtle edge-only gradient scrim (`pointer-events: none`) behind text zones so titles and descriptions maintain ≥ 4.5:1 contrast across both desktop and mobile crops without darkening the hero subject.
- Keep `pointer-events: none` on inactive beats and `pointer-events: auto` on `.film-section.is-on` so CTA links are clickable only when that beat is active.

### Optional Below-the-Fold Sections
Only add sections below `<section class="film">` when the user wants details that do not fit inside the scroll film (spec tables, pricing, reviews, FAQ, contact/RFQ form):
- Match the first below-the-fold section's background tone to the video's final frame for a seamless release.
- Keep any scroll reveals non-destructive (animate `transform` / partial `clip-path`, never trap content at `opacity: 0` waiting for scroll).
- Call `ScrollTrigger.refresh()` after web fonts and images finish loading.

---

## 2. Browser QA Checklist (Playwright over Local HTTP)

Start a local HTTP server from `site/` (ES modules do not run over `file://`):

```bash
python3 -m http.server 8080 --directory site
```

Verify with Playwright (`args=['--no-sandbox', '--disable-gpu']`):
1. **Scroll checkpoints**: capture viewport screenshots at `0%`, `25%`, `50%`, `75%`, and `100%` of `.film-live` — every capture shows a crisp full-bleed frame with zero blank flashes.
2. **Every beat's overlaid copy**: scroll to each beat's hold midpoint and verify its eyebrow, title, description, and optional CTA appear in the right zone, stay legible (no clash with bright highlights), and never overlap another beat's copy.
3. **No seam gaps**: zero blank bands above `.film-live` or between `.film-live` and optional below-the-fold sections.
4. **Smooth scrub**: wheel-scroll through the track and confirm frames advance/rewind smoothly without stalling or skipping wildly.
5. **Mobile viewport (`390 × 844`)**: confirm `mobile.base` portrait frames load, overlaid section titles/descriptions fit cleanly without clipping or horizontal overflow.
6. **Reduced motion (`reduced_motion='reduce'`)**: confirm `.film-static` stays visible, `.film-live` stays hidden, and every beat's image + title + description reads cleanly.
7. **Fonts, console & links**: confirm loaded fonts (`document.fonts.check(...)`), zero console/network 404 errors, and working CTA/navigation links.

---

## 3. Deploy via Votrix CLI (≤ 10 MB Bundle)

```bash
du -sh site
votrix tools site deploy ./site --name <site-slug>
```

- Confirm `site/` is well under **10 MB** (no raw MP4s or local `frames/` folders inside `site/`).
- Confirm deploy returns `live`, open the public URL to spot-check desktop + mobile, and use `votrix tools site track events <site-slug>` later if you added `data-track` labels.
