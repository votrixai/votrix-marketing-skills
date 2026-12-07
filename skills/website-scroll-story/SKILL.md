---
name: website-scroll-story
description: "Build scroll-triggered chapter websites: approve connected keyframes, generate short videos between adjacent views with Votrix CLI, then play one complete native-video transition per scroll threshold and hold each arrival."
metadata:
  version: "0.4.0"
  updated: "2026-12-03"
---

# Scroll Story Website

Create a sequence of deliberate chapter views connected by short video transitions. A chapter stays still until scroll input reaches a threshold; one complete video then carries the viewer to the next chapter. The viewer controls when to leave; the film controls the motion after departure.

## Workflow

### 1. Plan connected keyframes

Use [templates/script.md](templates/script.md) to record the chapter order, each resting composition and HTML copy, and the physical or visual route between neighboring views. Choose the number of chapters from the story rather than a fixed total movie duration. Plan entrances, exits, foreground occlusion and text zones before generating pictures. Keep subject identity, geometry, lighting and style coherent.

Read [references/01-keyframes-and-video.md](references/01-keyframes-and-video.md). Use Votrix CLI to generate or edit one clean image per chapter, reusing the relevant approved references. Inspect and show the complete ordered set for approval before paid video generation. Existing approvals and an explicit request for autonomous execution remain valid; do not introduce another approval gate for already approved work.

### 2. Generate short transitions

Each adjacent pair of approved keyframes defines one video: the first image is departure, the second is arrival. Give each leg a concrete camera/action path and a clean stationary end. Prefer **3 seconds**; use **4 seconds** when the route needs more time. Query the live model schema for minimum duration and allowed values before choosing: if the minimum is longer, disclose and use that supported duration or a user-approved alternative model. Do not assume 5 seconds or silently change playback speed or truncate the arrival to meet a target. A user-approved playback-rate change is a separate presentation choice and does not require regenerating or re-encoding the master.

Use the user's chosen model; otherwise choose a live model supporting both endpoints. Save requests, run IDs, assets and actual durations. Recover interrupted jobs by ID instead of paying twice. If a chapter changes, rebuild only the affected adjacent legs and any corresponding return assets.

### 3. Review videos and resolve delivery

Read [references/02-video-review-and-delivery.md](references/02-video-review-and-delivery.md). Inspect temporal samples and the actual moving clips where motion is uncertain. Check rigid geometry, camera route, ghosting, flicker, and every departure/arrival join. Share **all individual videos** for review before player implementation; a complete joined preview is optional. Respect the user's already granted approval to proceed.

Retain original generated files and actual resolution, cadence, color and bit depth. Reuse working cloud URLs; if an asset needs a permanent public address, publish its asset ID without a local download/re-upload round trip. Do not lower resolution, bitrate or color depth to make delivery convenient. Validate a representative clip's actual encoding, target-browser decoding and cold-start cost before scaling the batch. Any necessary compatibility derivative stays separate from the master and needs fidelity checks; report a tradeoff rather than silently sacrificing quality.

### 4. Build threshold-triggered playback

Read [references/03-player-and-deploy.md](references/03-player-and-deploy.md). Adapt [templates/chapter-story.js](templates/chapter-story.js), [templates/chapter-story.html](templates/chapter-story.html) and [templates/story.json](templates/story.json).

The player accepts input only at rest. Reaching the configured threshold buffers and plays one full native video at its designed cadence. Discard input during loading/playback. Hold the actual final frame, update chapter copy, clear gesture accumulation and require a short quiet interval before accepting another gesture. Configure trigger sensitivity, source duration, playback rate and arrival cooldown separately. Default playback rate is 1; apply a different rate when the user requests or approves it, consistently to forward and return movies. Effective transition time is source duration divided by playback rate. Preserve original files and evaluate faster motion for geometry, legibility and dropped frames.

Start downloading every playable forward and return movie automatically on page initialization, without waiting for chapter visits. Prioritize the first forward movie and its return, then complete the remaining queue with bounded concurrent downloads. Download the browser-selected source for every direction, not all alternative encodings. Retain downloaded files throughout the tour; releasing offscreen video elements must not delete cached files or abort shared downloads. Keep downloading separate from decoding: only the shown and neighboring videos need live decoders. Expose actual completed/total download counts and failures. Reduced-motion still navigation may skip movie downloads. Never promise instant playback before downloads finish; do not silently lower quality or substitute still returns for a requested reverse movie.

Use fixed HTML copy that only fades at chapter changes. Support touch, keyboard and chapter navigation. Define the return route explicitly: use a verified reverse/return movie where available, or an explicit still-image return; never assume negative playback rates work. Reduced-motion and JavaScript-disabled users must be able to read and navigate the chapter images and copy.

### 5. Verify and deploy

Test actual decoding and advancing video frames, sub-threshold stillness, a complete transition after input stops, no queued skips from inertia, correct arrival/reset, return navigation, error recovery, touch, mobile layout and reduced motion. Keep heavy media remote and the deployment bundle within the CLI's current limit. Deploy with Votrix CLI and verify the public page, not only localhost. Describe what was tested and any remaining limits.

## Tools and artifacts

Use the companion `votrix-cli` skill when available. Check `votrix --version`, `votrix whoami`, `votrix tools media list` and the selected model's `explore` output; do not hardcode evolving model schemas. Local tools: FFmpeg/FFprobe for media inspection and Playwright for browser checks. Keep `work/`, `prompts/`, `preview/`, `review/` and `site/` separate. Only `site/` is deployed.

Use native video playback throughout. Do not extract playback image sequences or drive the camera by repeatedly seeking video time from wheel deltas. Small QA contact sheets and endpoint images are inspection artifacts, not a playback system. Do not bake website text or UI into generated media; preserve real product marks.
