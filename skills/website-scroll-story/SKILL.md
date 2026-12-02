---
name: website-scroll-story
description: "Build a scroll-driven video website where scrolling scrubs a pinned full-screen film beat-by-beat with overlaid section titles and descriptions: gather product assets, draft a 4–6 beat (15–30s) script for user approval, generate clean per-beat keyframes with Votrix CLI (`seedream` or live image model) for user approval, render multi-shot reference-to-video footage for user approval, extract dual-device WebP frame sequences, publish frames with `votrix tools files publish-dir`, wire up a sticky `<canvas>` scroll player with overlaid beat copy and optional below-the-fold sections, verify in Playwright, and deploy via `votrix tools site deploy`."
metadata:
  version: "0.2.0"
  updated: "2026-12-02"
---

# Scroll-Story Website

Build a website whose centerpiece is a pinned full-screen video controlled directly by scroll: scrolling down plays forward, scrolling up rewinds, stopping holds the frame, and each beat pauses briefly to display its overlaid section title, description, and optional CTA.

## Core Rules

1. **Follow the 3 User Approval Gates**: never rush blindly through paid generation steps (unless the user explicitly asks for fully autonomous execution):
   - **Gate 1 — Script**: approve the 4–6 beat script (15–30 s total), section titles/descriptions, and optional below-the-fold plan before generating keyframes.
   - **Gate 2 — Keyframes**: approve all generated keyframes before rendering video.
   - **Gate 3 — Video**: approve the rendered MP4 (+ contact sheet + beat stop timestamps) before extracting WebP frames and building the live player.
2. **Clean keyframes, real product fidelity**: keyframes must have zero watermarks or overlaid website text/UI (titles and descriptions are overlaid in HTML/CSS, never baked into the image/video), while preserving real logos and details on the product itself.
3. **Progressive enhancement**: render static stacked beat keyframes + section titles/descriptions in HTML by default; upgrade to the sticky `<canvas>` scroll player only when JS loads, `prefers-reduced-motion` is off, and the network is not `saveData`/2G.
4. **Keep frame sequences outside `site/`**: publish frame folders via `votrix tools files publish-dir` so the deployed site bundle stays under 10 MB.

## Recommended Tooling (`@votrix-ai/cli`)

Pair this skill with the companion `votrix-cli` skill:

```bash
npm install -g @votrix-ai/cli   # v0.2.10+ (needed for `files publish-dir`)
votrix whoami                    # if not signed in, run: votrix login
```

Local tools: `ffmpeg` & `ffprobe`, GSAP + ScrollTrigger + Lenis (bundled locally), and Playwright for browser checks.

> Using your own image, video, or CDN stack? Swap the CLI calls in Steps 2–4 and 6 while keeping the script, scripts, and player templates intact.

## 6-Step Execution Workflow

Organize artifacts in `work/`, `prompts/`, `preview/`, `review/`, and `site/`.

### Step 1 — Collect Assets & Draft the Script (→ User Approval Gate 1)
Copy [templates/script.md](templates/script.md) to `work/script.md`.
- Gather the user's product/brand info, key highlights, target audience/CTA, and reference assets (product photos, logos, lifestyle photos, copy).
- Draft a **4–6 beat scroll script (~15–30 seconds total)** tailored to what the user wants to highlight:
  - For each beat: visual action, transition to the next beat, **section eyebrow (optional), title, description, optional CTA**, text placement zone, and estimated timestamp.
  - Decide with the user whether any extra content that does not fit inside the scroll film (e.g., full specs table, pricing, FAQ, RFQ/contact form) should live in optional below-the-fold sections after the film.
- **Gate 1**: present `work/script.md` to the user and iterate until approved.

### Step 2 — Generate Per-Beat Keyframes (→ User Approval Gate 2)
Read [references/01-keyframes-and-video.md](references/01-keyframes-and-video.md) (Part 1).
- Generate 1 clean 16:9 keyframe per beat (`preview/keyframes/01.png`, `02.png`, ...) via `votrix tools media run seedream` (or the active image-edit model from `votrix tools media list`), passing the user's product reference photos — and Beat 1's keyframe for Beats 2..N so lighting, product appearance, and color stay consistent.
- Leave clean negative space in each keyframe where that beat's overlaid title and description will sit.
- **Gate 2**: inspect every keyframe yourself, then show all keyframes in beat order to the user for visual approval. Regenerate any rejected keyframe before generating video.

### Step 3 — Generate Multi-Shot Video (→ User Approval Gate 3)
Read [references/01-keyframes-and-video.md](references/01-keyframes-and-video.md) (Part 2) and use [templates/video-request.json](templates/video-request.json).
- Turn the approved script and ordered keyframes (`@Image1..@ImageN`) into one clean English reference-to-video prompt (`prompts/scroll-film.txt`, muted `generate_audio: false`).
- Check the live schema (`votrix tools media explore`) and submit via `votrix tools media run <video-model> --mode reference_to_video --input @work/video-request.json --out ./preview/render`. If disconnected, recover with `votrix tools runs get <RUN_ID> --out ./preview/render`.
- Run [scripts/qa-video.sh](scripts/qa-video.sh) on the rendered MP4 to produce `ffprobe` metadata, a 4×2 contact sheet, first/last frames, and cut timestamps.
- **Gate 3**: share the rendered MP4, contact sheet, and proposed beat stop timestamps with the user. Wait for explicit approval before extracting frames; if a specific shot fails, patch only that shot and regenerate.

### Step 4 — Extract Dual-Device WebP Frames & Publish
Read [references/02-frames-and-publish.md](references/02-frames-and-publish.md).
- Record each beat's **actual stop timestamp (seconds)** from the approved video in `work/script.md` (`data-stops`).
- Run [scripts/extract-frames.sh](scripts/extract-frames.sh) to extract desktop and mobile (9:16) WebP sequences tuned for your clip length (15–30 s).
- Publish both folders in two commands (and publish static fallback beat keyframes with `votrix tools files publish`):
  ```bash
  votrix tools files publish-dir preview/frames/desktop --name <site>-hero-d
  votrix tools files publish-dir preview/frames/mobile  --name <site>-hero-m
  ```
- Verify returned `count` matches local frame counts and save `base_url` + `count` in `work/assets.md`.

### Step 5 — Build the Scroll Player, Section Overlays & Optional Below-the-Fold
Read [references/03-player-and-deploy.md](references/03-player-and-deploy.md) and adapt [templates/scroll-film.html](templates/scroll-film.html) + [templates/scroll-film.js](templates/scroll-film.js).
- Populate `.film-static` (static fallback beat images + titles + descriptions) and `.film-live` (`data-frames`, `data-stops`, and `.film-section` overlays containing eyebrow, headline, description, and optional CTA positioned per beat).
- Wire `scrollFilm()` on a `position: sticky` full-viewport `<canvas>` driven by a single Lenis + GSAP ScrollTrigger clock.
- Add optional below-the-fold sections only if planned in Step 1, matching the surface tone to the film's final frame.

### Step 6 — Browser Check & Deploy
Follow the Playwright checklist in [references/03-player-and-deploy.md](references/03-player-and-deploy.md).
- Serve `site/` over local HTTP, check viewport captures at `0%`, `25%`, `50%`, `75%`, `100%`, verify every beat's overlaid title and description are legible at its stop, test mobile (`390×844`) and `prefers-reduced-motion: reduce`, and confirm zero console errors.
- Verify `site/` is under **10 MB** and deploy:
  ```bash
  votrix tools site deploy ./site --name <site-slug>
  ```
