# Stage 3 — Video QA, Stop Calibration, and Dual-Device WebP Frames

## 1. Visual Video Inspection (Never Skip)

Coding agents cannot watch video streams directly. Always inspect the rendered file via [scripts/qa-video.sh](../scripts/qa-video.sh):

```bash
bash scripts/qa-video.sh preview/render/output.mp4 review/hero
```

This outputs:
1. `ffprobe` JSON metadata (exact duration, width × height, framerate).
2. `review/hero-sheet.png` — an evenly spaced 4×2 contact sheet across the full clip.
3. `review/hero-cuts.txt` — detected scene-cut timestamps (`gt(scene, 0.3)`).
4. First frame (`review/hero-start.png`) and final frame (`review/hero-end.png`).

Also grab individual frames around each planned beat timestamp:

```bash
ffmpeg -ss 3.5 -i preview/render/output.mp4 -frames:v 1 review/hero-beat2.png
```

### Mandatory QA Checklist
- [ ] **No overlaid text, subtitles, or watermarks**; real product logo/label stays sharp and unwarped.
- [ ] **Product fidelity**: shape, proportions, finish, and colors match the source product photos.
- [ ] **No morphing, melting, or frame flicker** (especially around water, steam, foam, or fabric — unstable particles jitter badly when scrubbed backward).
- [ ] **Beat alignment**: each beat timestamp matches its planned keyframe composition.
- [ ] **Cut discipline**:
  - Camera Push / Product Orbit → **zero** unexpected scene cuts in `hero-cuts.txt`.
  - Chaptered Cuts → cuts occur **only** at planned `Hard cut.` boundaries.
- [ ] **Zero people**: no accidental hands, faces, silhouettes, or reflections.
- [ ] **Clean text zones**: every beat's designated headline zone remains quiet and readable.
- [ ] **Duration & aspect ratio** match the request (`16:9`, 6–10 s).

If a specific beat fails your self-check, patch **only that shot's paragraph** in `prompts/scroll-film.txt` and regenerate once. If it still fails, ship the static keyframe version and report the exact findings in `review/hero-findings.md`.

### User Video Approval Gate (Mandatory Before Extracting Frames)
Because automated frame grabs cannot catch subtle motion jitter, pacing feel, or micro-warping as well as a human eye, **stop and share the rendered MP4 with the user for quality review** before running `extract-frames.sh` or hosting frame sequences:
- Provide the rendered video path (`preview/render/<file>.mp4`), `review/hero-sheet.png`, duration/resolution, cut count, and your proposed beat stop timestamps.
- Wait for explicit user approval (unless the user explicitly requested fully autonomous execution).
- If the user requests changes to a specific beat, patch only that shot block in `prompts/scroll-film.txt`, re-render, and re-verify before extracting frames.

---

## 2. Calibrate Actual Stop Timestamps (`data-stops`)

Generative models rarely land on exact planned second marks to the tenth of a second.

1. Inspect `review/hero-sheet.png` and per-second frame grabs near each beat.
2. Find the exact second (e.g., `0`, `3.4`, `8.8`) where each beat's iconic composition settles cleanly.
3. Update the `Actual Stop (s)` column in `work/beat-sheet.md`.
4. Copy those exact numbers into `data-stops="[0, 3.4, 8.8]"` on `<section class="film">`.

Beat 1 should normally stop at `0` so the opening frame and first headline appear immediately on page load. The final beat normally lands at the end of the clip (full product reveal).

---

## 3. Extract Dual-Device WebP Frame Sequences

Run [scripts/extract-frames.sh](../scripts/extract-frames.sh):

```bash
bash scripts/extract-frames.sh preview/render/output.mp4 preview/frames
```

Under the hood, it extracts two tailored sequences:

| Target | Framerate | Geometry | Quality | Frame Cap | Size Target |
|---|---|---|---|---|---|
| **Desktop** (`desktop/%04d.webp`) | **30 fps** | `scale=1920:-2` (16:9) | `70` | **≤ 300 frames** | **≤ 20 MB** |
| **Mobile** (`mobile/%04d.webp`) | **24 fps** | `crop=ih*9/16:ih,scale=828:-2` (9:16 portrait) | `68` | **≤ 240 frames** | **≤ 6 MB** |

### Budget Rules (Do Not Break These)
- **Never lower framerate or width** to save bytes. Lower framerates make fast camera moves stutter visibly when scrubbed.
- **If frame count exceeds 300 (desktop) or 240 (mobile)**: trim dead air from the clip with `ffmpeg -ss ... -t ...` so only meaningful transitions remain, then re-extract.
- **If byte size exceeds 20 MB (desktop) or 6 MB (mobile)**: lower WebP `-quality` down to a floor of `60` first; if still over, shorten the clip.
- **Off-center mobile subject**: pass `--crop-x <expr>` (for example, `iw*0.35` if the product sits right-of-center) so the 9:16 mobile crop keeps the subject framed cleanly. Inspect 3–4 extracted mobile frames to verify framing.

---

## 4. Publish Frames & Fallback Keyframes via Votrix CLI

**Never place frame sequences inside `site/`** — static deployment archives (including `votrix tools site deploy`) enforce a strict **10 MB ZIP limit**.

1. **Publish both frame directories with `votrix tools files publish-dir`** (one command per folder — never upload hundreds of frames one by one):
   ```bash
   votrix tools files publish-dir preview/frames/desktop --name <site>-hero-d
   votrix tools files publish-dir preview/frames/mobile  --name <site>-hero-m
   ```
   - Requires `@votrix-ai/cli` ≥ `0.2.10`.
   - Returns `base_url`, `count`, and `files`, keeping filenames unchanged so frame `N` lives at `${base_url}${String(N).padStart(4, '0')}.webp`.
   - **Verify `count`** matches your local extracted frame count, then record both `base_url` and `count` in `work/assets.md` and copy them into `data-frames`.
   - **Prefix must be new**: if `--name` was already used (conflict / 409), bump a version suffix (e.g. `<site>-hero-d-v2`) and update the HTML `base` URL rather than overwriting live assets.
   - *(Using your own CDN instead? Upload `desktop/` and `mobile/` preserving `0001.webp` filenames and plug those `base_url` prefixes into `data-frames`.)*
2. **Poster image**: reuse `${desktop.base}0001.webp` (and `${mobile.base}0001.webp` on mobile) — no separate poster upload needed.
3. **Static fallback keyframes**: compress each approved beat keyframe (`01.png`, `02.png`, ...) to WebP (~1600w, quality 80) and publish each one with `votrix tools files publish`:
   ```bash
   votrix tools files publish preview/keyframes/01.webp --name <site>-hero-beat1-v1
   votrix tools files publish preview/keyframes/02.webp --name <site>-hero-beat2-v1
   votrix tools files publish preview/keyframes/03.webp --name <site>-hero-beat3-v1
   ```
   Put those public URLs into `.film-static` so the page works with zero JS, slow networks, or reduced motion.
