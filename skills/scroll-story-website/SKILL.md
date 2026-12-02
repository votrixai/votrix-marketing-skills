---
name: scroll-story-website
description: "Build a scroll-driven product launch website (Apple-style scroll-scrubbed hero film): qualify whether the page fits the format, split content into scroll beats vs. below-the-fold sections, design an anti-template visual system, generate clean per-beat keyframes and multi-shot reference-to-video footage (recommended via `@votrix-ai/cli`), extract dual-device WebP frame sequences, implement a progressive-enhancement sticky `<canvas>` scroll player with Lenis + GSAP ScrollTrigger, and verify with Playwright."
metadata:
  version: "0.1.0"
  updated: "2026-12-01"
---

# Scroll-Story Website

Build a brand homepage or flagship product page where the opening film is **bound directly to vertical scroll**: scrolling down plays the film forward, scrolling back rewinds it, stopping pauses it on the exact frame, and key story beats pause briefly while concise headlines appear over clean negative space. Below the scroll story, the page transitions smoothly into standard editorial sections for specs, pricing, lifestyle use, and conversion.

## Non-Negotiable Rules

1. **Scroll-scrubbed film ≠ dark aesthetic**: a dark background or an autoplaying ambient hero video is *not* a scroll-story page. If the user's product cannot be shown physically or spatially on camera (e.g., pure B2B SaaS dashboards, dense SKU catalogs, directories), say so and build a standard editorial/media page instead.
2. **Zero people inside the scroll film**: no faces, bodies, or hands in scroll-scrubbed footage (human movement looks unnatural when scrubbed backward and slows visual clarity). Put lifestyle scenes with people in the normal sections below the fold.
3. **Never crop mockups for keyframes**: full-page UI design mockups carry overlaid headlines and chrome — use them only for art direction and composition. Generate clean, text-free keyframes separately from real product photos.
4. **Keep the film tight (6–10 seconds, 2–4 beats)**: desktop extracts at 30 fps (≤ 300 frames, ≤ 20 MB) and mobile at 24 fps (≤ 240 frames, ≤ 6 MB). Never drop framerate to fit a budget — trim clip duration instead.
5. **Progressive enhancement by default**: render stacked static keyframes + headlines in HTML first. Upgrade to the sticky `<canvas>` player only when JS loads, `prefers-reduced-motion` is off, and the connection is not `saveData`/2G.
6. **Zero invisible-at-rest content**: never trap below-the-fold sections at `opacity: 0` waiting for scroll.
7. **Always inspect generated media and pause for user review**: CLI exit code `0` does not mean a keyframe or video looks right. After your own self-QA, **stop and get explicit user approval twice** — once after generating all keyframes (before spending credits on video), and once after rendering the video (before extracting WebP frames and building the live scroll player) — unless the user explicitly asked for fully autonomous execution.

## Recommended Tooling (`@votrix-ai/cli`)

This workflow recommends **`@votrix-ai/cli`** (see the companion `votrix-cli` skill) so one CLI handles UI design, consistent product keyframe editing, multi-shot reference-to-video generation, public asset publishing, and static site deployment:

```bash
npm install -g @votrix-ai/cli   # or prefix commands with: npx -y @votrix-ai/cli
votrix whoami                    # if not signed in, run: votrix login
```

Local dependencies: `ffmpeg` & `ffprobe` (video QA and WebP extraction), GSAP + ScrollTrigger + Lenis (bundled locally or via npm), and Playwright + Python/Node HTTP server for browser QA.

> Already using your own image/video models, CDN, or hosting? Swap the generation and hosting commands in Steps 3, 4, and 6 while keeping every spec, prompt structure, script, and player template intact.

## End-to-End 6-Step Workflow

Work through these six stages in order. Keep project artifacts organized in `work/`, `design/`, `prompts/`, `preview/`, `review/`, and `site/`.

### Step 1 — Qualify, Plan Style, and Build the Beat Sheet
Read [references/01-planning-and-beats.md](references/01-planning-and-beats.md) and start from [templates/beat-sheet.md](templates/beat-sheet.md).
- Verify the **3 qualification criteria** (flagship/hero page + brand/physical/spatial offering + camera-visible value).
- Define an anti-template visual direction (Material World, Concept Spine, Accent Discipline).
- Split page content: **Scroll Story** (2–4 visual beats, zero people, no UI/numbers) + **Below-the-Fold** (2–4 readable sections, ≤ 6 sections total).
- Choose 1 of 3 filming styles: **Camera Push**, **Product Orbit**, or **Chaptered Cuts**.
- Optionally generate one full-page visual reference with `votrix tools ui run design --mode page` (see `votrix-cli` → `references/ui.md`).

### Step 2 — Generate and Approve Clean Keyframes
Read [references/02-keyframes-and-video.md](references/02-keyframes-and-video.md) (Part 1).
- Generate 1 clean 16:9 keyframe per beat (`preview/keyframes/01.png`, `02.png`, ...):
  - Beat 1: image-edit from the real product photo via `votrix tools media run <image-model> --mode edit`.
  - Beats 2..N: image-edit referencing **both** Beat 1 and the real product photo to lock product geometry, lighting, and grade.
- Inspect every keyframe: no watermarks, no overlaid text/UI, real product logo/label intact, zero people, clean negative space where the beat's headline sits.
- **User Approval Gate 1**: present all approved keyframes to the user (in beat order) and wait for their explicit sign-off before generating video. Regenerate any individual keyframe the user rejects.

### Step 3 — Write the Multi-Shot Prompt and Render the Video
Read [references/02-keyframes-and-video.md](references/02-keyframes-and-video.md) (Part 2) and copy [templates/video-request.json](templates/video-request.json).
- Write one structured English reference-to-video prompt (`prompts/scroll-film.txt`, ≤ 4,000 chars): ordered `@Image1..@ImageN` preamble → timed shot blocks with physical causality and numeric camera speeds → Camera Law + single Grade Family → counter-based Constraints (`Count of people...: zero`, keep real product logos) → muted (`generate_audio: false`).
- Check the live model schema first and submit once:
  ```bash
  votrix tools media list
  votrix tools media explore seedance-2.5 --mode reference_to_video
  votrix tools media run seedance-2.5 --mode reference_to_video \
    --input @work/video-request.json --out ./preview/render
  ```
- If disconnected, recover with `votrix tools runs get <RUN_ID> --out ./preview/render`. If a model fails twice, follow the fallback ladder in `02-keyframes-and-video.md` (or ship the clean static keyframe fallback).

### Step 4 — QA the Video, Calibrate Stops, and Extract Dual-Device WebP Frames
Read [references/03-qa-and-frames.md](references/03-qa-and-frames.md).
- Run [scripts/qa-video.sh](scripts/qa-video.sh) on the rendered MP4 to inspect duration/resolution, generate a 4×2 contact sheet, detect unexpected scene cuts, and grab beat frames.
- Verify product accuracy, continuity, zero people, clean text zones, and reverse-scrub stability.
- **User Approval Gate 2**: share the rendered MP4 (along with `review/hero-sheet.png` and proposed stop timestamps) with the user and wait for explicit approval of video quality before extracting frames or wiring the scroll player. If the user flags a shot, patch only that shot in `prompts/scroll-film.txt` and regenerate.
- Record each beat's **actual stop timestamp (seconds)** from the approved video back into your beat sheet (`data-stops`).
- Run [scripts/extract-frames.sh](scripts/extract-frames.sh) to build desktop (`1920w`, `30fps`, ≤ 300 frames, ≤ 20 MB) and mobile (`9:16`, `828w`, `24fps`, ≤ 240 frames, ≤ 6 MB) WebP sequences.
- Publish both frame folders via `votrix tools files publish-dir` (outside the 10 MB deploy ZIP) and publish the static fallback keyframes via `votrix tools files publish`:
  ```bash
  votrix tools files publish-dir preview/frames/desktop --name <site>-hero-d
  votrix tools files publish-dir preview/frames/mobile  --name <site>-hero-m
  ```

### Step 5 — Implement the Progressive Scroll Player and Below-the-Fold Page
Read [references/04-scroll-player-and-qa.md](references/04-scroll-player-and-qa.md) and adapt [templates/scroll-film.html](templates/scroll-film.html) + [templates/scroll-film.js](templates/scroll-film.js).
- Build the complete static version first (stacked keyframes + readable below-the-fold sections whose top tone matches the film's final frame).
- Wire `scrollFilm()` on a `position: sticky` full-viewport `<canvas>` driven by a single Lenis + GSAP ScrollTrigger clock (`autoRaf: false`, `gsap.ticker`, `lagSmoothing(0)`).
- Add restrained below-the-fold reveals (`rise`, `scale`, `unmask`), micro-interactions, and `prefers-reduced-motion` support.

### Step 6 — Browser QA and Deployment
Follow the Playwright verification checklist in [references/04-scroll-player-and-qa.md](references/04-scroll-player-and-qa.md).
- Serve `site/` over local HTTP (never `file://`), capture viewport screenshots at `0%`, `25%`, `50%`, `75%`, and `100%` scroll progress, verify wheel-scrub frame deltas (≤ 3 desktop / ≤ 2 mobile), check `390×844` mobile frame set, confirm `reduced_motion='reduce'` shows the static layout, and verify zero console errors.
- Confirm `site/` stays under **10 MB** (frame sequences loaded via public URLs) and deploy:
  ```bash
  votrix tools site deploy ./site --name <site-slug>
  ```
