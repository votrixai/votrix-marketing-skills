# Stage 4 — Scroll Player Architecture, Page Motion, and Browser QA

## 1. Progressive-Enhancement Scroll Architecture

Start from [templates/scroll-film.html](../templates/scroll-film.html) and [templates/scroll-film.js](../templates/scroll-film.js).

### Why `position: sticky` + `<canvas>` (Instead of `<video>` or GSAP `pin`)
- **`<canvas>` + WebP frames** scrubs backward and forward instantaneously with zero keyframe-seeking stall or codec jitter on iOS Safari.
- **`position: sticky; top: 0; height: 100svh;`** inside a tall outer container never injects pin-spacer DOM nodes, preventing blank white/black bands before or after the hero section.
- **Default static HTML**: `.film-static` renders the stacked beat keyframes and captions by default; `.film-live` starts `hidden`. Only when JS runs *and* neither `prefers-reduced-motion: reduce` nor `saveData`/2G is active does JS swap to `.film-live`.

### Hold-Zone & Play-Zone Timeline Math
Each beat in `data-stops` occupies scroll distance split into two pieces:
- **Hold zone (`HOLD = 0.6` screens)**: frame freezes on the beat's stop frame while the beat's headline fades/rises in cleanly so visitors can read it without motion fighting their eyes.
- **Play zone (`max(1, (nextStop - stop) * 0.7)` screens)**: scrubs smoothly from the current stop frame to the next stop frame.
- The **final beat** gets a hold zone only, then releases cleanly into Section 2.
- On mobile (`≤ 768px`), each unit scales to `70vh` instead of `100vh` so thumb scrolling feels effortless.

### Smooth Frame Chasing & Smart Preloading
- **Frame chasing (`tick()`)**: rather than jumping directly from frame 10 to frame 45 on a fast trackpad flick, `shown` chases `target` via `requestAnimationFrame` (`Math.max(1, Math.abs(d) * 0.2)` per tick) so motion stays liquid even under fast flicks.
- **Sequential-then-radial preloading**:
  1. Immediately load frame `0001.webp` and draw it over `.film-poster` on load.
  2. After `window` `load`, load every frame sequentially between Beat 1 and Beat 2 first (so the first scroll interaction is instant and never skips frames).
  3. Then expand outward (`target + d`, `target - d`) around the user's current scroll position, up to 8 concurrent requests.
  4. **Never** use skip-frame (even/odd) preloading — half-loaded skip sequences look visibly choppy.
  5. While a frame is still downloading, `nearest(i)` paints the closest loaded frame so the canvas never flashes blank.

### Single-Clock Smooth Scroll (Lenis + GSAP ScrollTrigger)
Bundle `gsap.min.js`, `ScrollTrigger.min.js`, and `lenis.min.js` locally (via npm build or `site/vendor/`), never from fragile external CDNs. Load in order before your ES module script:

```js
gsap.registerPlugin(ScrollTrigger);

if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const lenis = new Lenis({ autoRaf: false });
  lenis.on('scroll', ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}

scrollFilm(document.getElementById('film'));
```

**Critical rule**: drive Lenis exclusively from `gsap.ticker` with `autoRaf: false`, and read scroll progress **only** inside `ScrollTrigger.onUpdate`. Never attach a second `window.addEventListener('scroll', ...)` or `lenis.on('scroll', ...)` frame renderer.

---

## 2. Below-the-Fold Motion Grammar

Keep everything below the scroll story restrained and fast:

- **Shared motion tokens** in `:root`:
  ```css
  :root {
    --ease: cubic-bezier(0.16, 1, 0.3, 1);
    --t-feedback: 220ms;
    --t-enter: 700ms;
  }
  ```
- **Zero invisible-at-rest elements**: scroll-linked reveals animate only `transform` (`y: 40` for `rise`, `scale: 0.94` for `scale`) or partial `clip-path` (`inset(0 0 30% 0)` for `unmask`) — never start content at `opacity: 0`.
- **One reveal style per section**: vary between adjacent sections; reserve `parallax` (`yPercent: -10`) for at most 1–2 accents per page.
- **Interactive feedback**: button hover deepening + arrow shift (`4px`), press scale (`0.98`), animated underline links, subtle card image zoom (`1.03`), accessible `:focus-visible` outline, smooth CSS grid accordion for FAQs.
- **Reduced motion**: disable all keyframe entrances, scroll reveals, Lenis, and scroll scrubbing under `@media (prefers-reduced-motion: reduce)`.
- **Seamless transition**: match Section 2's background surface color to the film's ending tone, and call `ScrollTrigger.refresh()` after web fonts and above-fold images finish loading.

---

## 3. Browser QA Checklist (Playwright over Local HTTP)

Start a local static server from `site/` (ES modules do not run over `file://`):

```bash
python3 -m http.server 8080 --directory site
```

Verify in Playwright (`args=['--no-sandbox', '--disable-gpu']`) before deploying:

1. **Scroll progress viewport captures** (viewport screenshots, *not* full-page stitches for the sticky block):
   - Capture at `0%`, `25%`, `50%`, `75%`, and `100%` of `.film-live`.
   - Every capture shows a crisp, full-bleed canvas frame — zero blank frames, zero letterbox gaps.
2. **Opening state at `0%`**:
   - Beat 1 frame renders immediately and Beat 1 headline (`data-stop="0"`) is already visible on load.
3. **Hold-zone typography**:
   - At each beat stop, the corresponding headline is centered/positioned in its clean text zone with strong contrast (≥ 4.5:1) and no overlapping headlines.
4. **No seam gaps**:
   - Zero blank bands above `.film-live` or between `.film-live` and Section 2.
5. **Wheel-scrub smoothness**:
   - Scroll programmatically from top to bottom with wheel events and log drawn frame indices: adjacent painted frames should step smoothly (delta ≤ 3 frames on desktop, ≤ 2 frames on mobile).
6. **Mobile viewport (`390 × 844`)**:
   - Confirm requests load from `mobile.base` (9:16 portrait frames), navigation collapses cleanly, and below-the-fold sections have zero horizontal overflow.
7. **Reduced motion (`reduced_motion='reduce'`)**:
   - Confirm `.film-static` stays visible, `.film-live` stays hidden, and every beat keyframe + headline is cleanly readable.
8. **Fonts, console, and links**:
   - Confirm web fonts actually loaded (`document.fonts.check(...)`), zero console/network errors, and all CTAs/nav links resolve.

---

## 4. Deploy Check (≤ 10 MB Bundle)

Before deploying with `votrix tools site deploy`:

```bash
du -sh site
votrix tools site deploy ./site --name <site-slug>
```

- Confirm `site/` total size is well under **10 MB** (no local frame folders or raw MP4s left inside).
- Confirm returned status is `live`, open the live URL to spot-check desktop + mobile, and verify `data-track` events if analytics tracking is enabled.
