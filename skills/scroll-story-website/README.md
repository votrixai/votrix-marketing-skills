# Scroll-Story Website Skill

Build an **Apple-style scroll-driven product launch website** with your coding agent: scrolling down plays a pinned hero film forward, scrolling up rewinds it frame-by-frame, and key story beats pause smoothly so crisp headlines appear over clean negative space before transitioning into below-the-fold product sections.

> **Demo Preview**: *(Drop a 10-second desktop/mobile scroll GIF or screenshot strip here)*  
> **Live Demo**: *(Add live deployed URL here)*

---

## What It Builds

- **Scroll-scrubbed hero film (`position: sticky` + `<canvas>`)**: liquid forward/reverse frame scrubbing powered by Lenis + GSAP ScrollTrigger on a single clock — no video seeking stutter on Safari/mobile and no pin-spacer blank bands.
- **Hold-zone beats**: each visual beat pauses cleanly while a concise headline appears in a pre-planned negative-space zone (zero people, zero overlaid UI clutter).
- **Dual-device performance**: 30 fps desktop WebP frames (`1920w`, ≤ 300 frames, ≤ 20 MB) and 24 fps 9:16 portrait mobile frames (`828w`, ≤ 240 frames, ≤ 6 MB), with sequential-then-radial preloading.
- **Automatic static fallback**: renders clean stacked beat keyframes and captions by default when JavaScript is unavailable, `prefers-reduced-motion` is enabled, or the visitor is on a slow / Save-Data connection.
- **Anti-template editorial sections below the fold**: tone-matched transition from the final film frame into specs, lifestyle scenes, pricing, and FAQ.

---

## Best For vs. Not For

| Best For | Not For |
|---|---|
| DTC physical products & flagship hardware launches | Pure SaaS dashboards or admin tools |
| Coffee, audio, furniture, watches, luxury accessories | Dense multi-SKU catalogs or directories |
| Hospitality, architecture, travel spaces, portfolios | Pricing-only, FAQ, blog, or docs pages |

---

## Install & Try It

```bash
# 1. Install this skill (plus the recommended votrix-cli companion skill)
npx skills add votrixai/votrix-marketing-skills --skill scroll-story-website
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli

# 2. Sign in to Votrix CLI (Node.js 18.17+)
npm install -g @votrix-ai/cli
votrix login
```

Then prompt your coding agent (Claude Code, Codex, Cursor, etc.):

> `"Use scroll-story-website to build a flagship product launch page for ./assets/headphones.jpg. Keep it 3 scroll beats with a product orbit, followed by specs, pricing, and FAQ."`

---

## How the 6-Step Pipeline Works

```text
1. Qualify & Beat Sheet   ──▶  Anti-template style direction + 3 filming styles + optional UI mockup
2. Clean Keyframes        ──▶  1 text-free 16:9 keyframe per beat → [User Review Gate 1]
3. Multi-Shot Video       ──▶  Ordered @Image1..N prompt + reference-to-video render (muted, 6–10s)
4. Video QA & WebP Frames ──▶  Contact sheet + cut check → [User Review Gate 2] → desktop/mobile WebP
5. Scroll Player & Page   ──▶  Static fallback HTML → sticky <canvas> upgrade + below-the-fold sections
6. Playwright QA & Deploy ──▶  0/25/50/75/100% scroll checks + mobile + reduced-motion → deploy (≤10 MB)
```

### Artifacts Your Agent Produces
- `work/beat-sheet.md` & `work/design.md` — visual system, filming style, and calibrated beat stop timestamps
- `preview/keyframes/01.png ...` — approved clean keyframes
- `prompts/scroll-film.txt` & `work/video-request.json` — multi-shot reference-to-video prompt and payload
- `review/hero-sheet.png` & `review/hero-cuts.txt` — automated `ffmpeg` QA artifacts
- `preview/frames/desktop/` & `preview/frames/mobile/` — dual-device WebP sequences published via `votrix tools files publish-dir`
- `site/` — production website with progressive-enhancement scroll player ready for `votrix tools site deploy`

---

## Requirements

- **Recommended**: [`@votrix-ai/cli`](../votrix-cli/README.md) (v0.2.10+) for UI design (`tools ui`), keyframe editing and multi-shot video (`tools media`), one-command frame-folder publishing (`tools files publish-dir` / `publish`), and static deployment (`tools site`). You can swap in your own image/video/CDN stack if preferred.
- **Local tools**: `ffmpeg` & `ffprobe` (for [scripts/qa-video.sh](scripts/qa-video.sh) and [scripts/extract-frames.sh](scripts/extract-frames.sh)), GSAP + ScrollTrigger + Lenis, and Playwright for browser QA.

---

## Files in This Skill

- [SKILL.md](SKILL.md) — Agent entry point and non-negotiable rules
- [references/](references/) — Deep guides for planning, keyframes/prompting, video QA/frames, and scroll player/Playwright QA
- [templates/](templates/) — Drop-in `beat-sheet.md`, `video-request.json`, `scroll-film.html`, and `scroll-film.js`
- [scripts/](scripts/) — Executable `qa-video.sh` and `extract-frames.sh` helpers
