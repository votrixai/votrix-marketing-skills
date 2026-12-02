# Scroll-Story Website Skill

Build a **scroll-driven video website** with your coding agent: vertical scroll scrubs a pinned full-screen film forward and backward across 4–6 story beats (typically 15–30 seconds), pausing cleanly at each beat to reveal overlaid section titles, descriptions, and optional CTAs — powered end-to-end by **`@votrix-ai/cli`**.

> **Demo Preview**: *(Add a 10-second scroll-capture GIF here)*  
> **Live Demo**: *(Add live deployed URL here)*

---

## What It Builds

- **Scroll-scrubbed hero film (`position: sticky` + `<canvas>`)**: smooth forward/reverse frame scrubbing driven by Lenis + GSAP ScrollTrigger on a single clock — no Safari video-seeking stutter and no blank spacer gaps.
- **Overlaid section titles & descriptions per beat**: each beat pauses in a hold zone while its eyebrow, headline, description, and optional CTA animate cleanly into a pre-planned text zone with readable contrast.
- **3 built-in human approval checkpoints**: you review and approve the **script**, the **keyframes**, and the **rendered video** before moving on — keeping full creative control and preventing wasted credits.
- **Dual-device WebP delivery + static fallback**: extracts desktop (`16:9`) and mobile (`9:16`) WebP frame sequences, publishes them in two commands via `votrix tools files publish-dir`, and falls back automatically to clean stacked beat sections when JS is off, `prefers-reduced-motion` is enabled, or the network is slow.
- **Optional below-the-fold sections**: add specs, pricing, FAQ, or contact/RFQ sections below the scroll story whenever extra detail does not belong inside the video.

---

## Install & Try It

```bash
# 1. Install this skill + votrix-cli companion skill
npx skills add votrixai/votrix-marketing-skills --skill scroll-story-website
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli

# 2. Install & sign in to Votrix CLI (v0.2.10+, Node.js 18.17+)
npm install -g @votrix-ai/cli
votrix login
```

Then prompt your coding agent:

> `"Use scroll-story-website to build a 5-beat (20s) scroll-story launch website for my product using ./assets/product.jpg. Pause for my approval on the script, keyframes, and rendered video."`

---

## The 6-Step Pipeline

```text
1. Collect Assets & Script   ──▶  4–6 beats (15–30s), beat titles/descriptions → [User Approval 1]
2. Generate Keyframes        ──▶  1 clean 16:9 keyframe per beat (seedream)   → [User Approval 2]
3. Render Multi-Shot Video   ──▶  @Image1..N prompt + reference_to_video      → [User Approval 3]
4. Extract & Publish Frames  ──▶  Desktop + mobile WebP → votrix tools files publish-dir
5. Wire Player & Overlays    ──▶  sticky <canvas> + beat title/description overlays (+ optional sections)
6. Playwright QA & Deploy    ──▶  Desktop/mobile/reduced-motion check → votrix tools site deploy (≤10 MB)
```

---

## Requirements

- **Recommended**: [`@votrix-ai/cli`](../votrix-cli/README.md) (`v0.2.10+`) for keyframe generation (`tools media`), multi-shot video (`tools media`), batch frame publishing (`tools files publish-dir` / `publish`), and deployment (`tools site deploy`).
- **Local tools**: `ffmpeg` & `ffprobe`, GSAP + ScrollTrigger + Lenis, and Playwright for browser checks.

---

## Files in This Skill

- [SKILL.md](SKILL.md) — Master agent workflow and the 3 approval gates
- [references/01-keyframes-and-video.md](references/01-keyframes-and-video.md) — Keyframes via `seedream`, multi-shot `@Image1..N` prompting, Votrix CLI video execution & fallbacks
- [references/02-frames-and-publish.md](references/02-frames-and-publish.md) — Video QA, stop calibration, 15–30 s WebP extraction, and `files publish-dir`
- [references/03-player-and-deploy.md](references/03-player-and-deploy.md) — Sticky `<canvas>` + overlaid section titles/descriptions, Lenis/GSAP clock, Playwright QA, and `site deploy`
- [templates/](templates/) — `script.md`, `video-request.json`, `scroll-film.html`, `scroll-film.js`
- [scripts/](scripts/) — Executable `qa-video.sh` and `extract-frames.sh`
