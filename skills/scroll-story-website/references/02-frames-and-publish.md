# Step 4 — Video QA, Stop Calibration, WebP Extraction & `files publish-dir`

## 1. Inspect the Rendered Video & User Approval Gate 3

Always inspect rendered video output via [scripts/qa-video.sh](../scripts/qa-video.sh):

```bash
bash scripts/qa-video.sh preview/render/output.mp4 review/hero
```

This generates:
- `review/hero-probe.json` — exact duration, resolution, and framerate.
- `review/hero-sheet.png` — evenly spaced 4×2 contact sheet across the clip.
- `review/hero-start.png` & `review/hero-end.png` — opening and closing frames.
- `review/hero-cuts.txt` — detected scene cuts (`gt(scene, 0.3)`).

Grab extra beat frames around planned timestamps if needed:

```bash
ffmpeg -ss 6.0 -i preview/render/output.mp4 -frames:v 1 review/hero-beat2.png
```

Check yourself for: no overlaid text/watermarks, accurate product appearance & logos, no morphing/flicker, clean text zones, and cuts only where planned.

### User Approval Gate 3 (Mandatory Before Extracting Frames)
Stop and share the rendered MP4 (`preview/render/<file>.mp4`), `review/hero-sheet.png`, actual duration/resolution, and your proposed beat stop timestamps with the user.
- Wait for explicit user approval of video quality before running `extract-frames.sh`.
- If the user spots a bad shot, fix only that shot in `prompts/scroll-film.txt`, re-render, and re-verify.

---

## 2. Calibrate Actual Beat Stop Timestamps (`data-stops`)

From the approved video's contact sheet and per-beat frame grabs, pinpoint the exact second where each beat's key composition lands cleanly (for example, `[0, 4.2, 9.5, 15.0, 21.6]` for a 5-beat 22 s video).
- Record these real timestamps in `work/script.md`.
- Beat 1 normally stops at `0` so the opening frame and first section title/description appear immediately on page load.

---

## 3. Extract Dual-Device WebP Frame Sequences (15–30 s Ready)

Run [scripts/extract-frames.sh](../scripts/extract-frames.sh):

```bash
bash scripts/extract-frames.sh preview/render/output.mp4 preview/frames
```

### Recommended Presets by Clip Length

Because 15–30 s clips contain more seconds than a short 8 s sting, pick FPS and quality so scrolling feels fluid **without** exploding browser memory or mobile download size:

| Clip Length | Desktop (`16:9`) | Mobile (`9:16` Portrait) | Typical Frame Count | Target Size |
|---|---|---|---|---|
| **≤ 12 s** | `24–30 fps`, `1920w`, `q=70` | `24 fps`, `828w`, `q=68` | ~240–300 desktop / ~240 mobile | ≤ 20 MB desktop / ≤ 6 MB mobile |
| **15–20 s** | `20 fps`, `1600w`, `q=68` *(script default)* | `16 fps`, `750w`, `q=65` *(script default)* | ~300–400 desktop / ~240–320 mobile | ≤ 25 MB desktop / ≤ 8 MB mobile |
| **21–30 s** | `15 fps`, `1440w`, `q=66` | `12–15 fps`, `720w`, `q=64` | ~360–450 desktop / ~300–400 mobile | ≤ 30 MB desktop / ≤ 10 MB mobile |

Customize via flags whenever needed:

```bash
# Example for a 24-second video with subject slightly right of center on mobile
bash scripts/extract-frames.sh preview/render/output.mp4 preview/frames \
  --desktop-fps 16 --desktop-width 1440 --desktop-q 66 \
  --mobile-fps 14 --mobile-width 720 --mobile-q 64 \
  --crop-x "iw*0.30"
```

Inspect 3–4 extracted mobile frames (`preview/frames/mobile/0001.webp`, mid, end) to confirm the 9:16 crop frames the product cleanly.

---

## 4. Publish Frame Folders & Static Fallback Keyframes via Votrix CLI

**Never put `preview/frames/` inside `site/`** — `votrix tools site deploy` enforces a strict **10 MB ZIP limit**.

### Publish frame sequences (2 commands total)

```bash
votrix tools files publish-dir preview/frames/desktop --name <site>-hero-d
votrix tools files publish-dir preview/frames/mobile  --name <site>-hero-m
```

- Requires `@votrix-ai/cli` ≥ `0.2.10`.
- Publishes every `webp`/`jpg`/`png`/`avif` directly inside each folder with filenames unchanged (`${base_url}0001.webp`, `${base_url}0002.webp`, ...).
- Returns `base_url`, `count`, and `files`. **Verify `count` matches your local folder count** and record both `base_url`, `count`, and `fps` in `work/assets.md` (and `data-frames` in HTML).
- **Prefixes must be new**: if `--name` already exists (conflict / 409), bump the version suffix (`<site>-hero-d-v2`) and update `data-frames`.

### Poster & Static Fallback Keyframes
- **Poster**: reuse `${desktop.base}0001.webp` (desktop) and `${mobile.base}0001.webp` (mobile) — no extra upload needed.
- **Static fallback images**: convert each approved beat keyframe (`01.png`, `02.png`, ...) to WebP (~1600w, `q=80`) and publish each via `votrix tools files publish`:
  ```bash
  ffmpeg -y -v error -i preview/keyframes/01.png -vf "scale=1600:-2" -c:v libwebp -quality 80 preview/keyframes/01.webp
  votrix tools files publish preview/keyframes/01.webp --name <site>-beat1-v1
  ```
  Wire the returned public URLs into `.film-static` so the page remains complete with JS off, slow connections, or reduced motion.
