# Scroll Story Website

Build a chapter journey from approved keyframes, short transition videos and scroll-triggered native playback.

1. Plan connected resting views and chapter copy; generate and approve the keyframes.
2. Generate one video between each neighboring pair. Prefer 3 seconds, use 4 when needed, and respect the live model's minimum supported duration.
3. Inspect all videos and joins, then share individual viewing links for approval.
4. Build a player that holds each chapter until scroll reaches a threshold, plays one complete transition, and holds the arrival. Input during playback is discarded.
5. Verify desktop/mobile, touch, return behavior, reduced motion, loading and real decoding; deploy via Votrix CLI.

Download all browser-selected forward and return videos automatically, with the first forward/return pair prioritized and at most two concurrent downloads. Retain completed files across chapter changes while keeping only neighboring video decoders active. Show completed/total downloads and report failures.

Generated originals retain their native quality. Reuse existing cloud URLs/assets rather than downloading and re-uploading. Text stays in HTML at fixed positions. There are no playback image sequences or scroll-to-video-time scrubbing.

Install:

```bash
npx skills add votrixai/votrix-marketing-skills --skill website-scroll-story
```

Example request: “Build a scroll-triggered chapter tour using my reference images. Show the keyframes and transition videos before building the player.”

See [SKILL.md](SKILL.md) for the workflow, [keyframes and video](references/01-keyframes-and-video.md), [review and delivery](references/02-video-review-and-delivery.md), and [player and deployment](references/03-player-and-deploy.md). Templates include the chapter plan, transition request, manifest, player module and sample page. `scripts/qa-video.sh` inspects movies without altering the masters.
