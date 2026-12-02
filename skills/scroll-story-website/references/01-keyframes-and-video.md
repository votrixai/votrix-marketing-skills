# Step 2 & 3 — Keyframes (`seedream`) & Multi-Shot Video via Votrix CLI

## Part 1 — Generating Clean Per-Beat Keyframes

Once the user approves `work/script.md`, generate **one clean 16:9 keyframe per beat** (`preview/keyframes/01.png`, `02.png`, ...).

### Practical Rules
- **No overlaid website text, watermarks, or UI chrome**: section titles and descriptions are overlaid in HTML/CSS later, not baked into the image.
- **Preserve real product identity**: keep the product's actual shape, colors, finishes, logos, and labels faithful to the user's reference photos.
- **Clean text zone**: tell the image prompt where that beat's overlaid title + description will sit (e.g., *"keep the left third calm and uncluttered for overlaid copy"*).
- **Consistency across beats**:
  - **Beat 1 (`01.png`)**: reference the user's cleanest product photo(s).
  - **Beats 2..N (`02.png`, `03.png`, ...)**: reference **both Beat 1 (`01.png`) and the product photo(s)** so lighting, color grade, environment, and product appearance stay unified across the whole script.
- **Resolution**: 16:9 matching the video aspect ratio (e.g., `2048 × 1152` or the highest 16:9 size supported by the model in `explore`).

### Running Keyframes via Votrix CLI (`seedream`)

Always check the live model name and schema first (`list` → `explore` → `run`):

```bash
votrix tools media list
votrix tools media explore seedream --mode edit

# Beat 1 (from user's product reference photo)
votrix tools media run seedream --mode edit \
  --prompt "<Beat 1 scene description matching approved script; keep exact product appearance and marks from reference; leave <text zone> clean for overlaid title/description; 16:9, no overlaid text, no watermarks, no UI>" \
  --image-url ./assets/product-ref.jpg \
  --out ./preview/keyframes

# Beat 2..N (reference Beat 1 + product photo for consistency)
votrix tools media run seedream --mode edit \
  --prompt "<Beat K scene description continuing from Beat 1's lighting and color palette; keep exact product appearance from reference; leave <text zone> clean for overlaid title/description; 16:9, no overlaid text, no watermarks, no UI>" \
  --image-url ./preview/keyframes/01.png \
  --image-url ./assets/product-ref.jpg \
  --out ./preview/keyframes
```

*(If `seedream` uses a different image-list field name in your live `explore` output — e.g. `image_urls` — match the exact schema from `explore`, or pass `--input @work/keyframe-01.json`.)*

### User Approval Gate 2 (Mandatory Before Video)
Inspect every generated keyframe yourself (no watermarks/text, accurate product appearance, clean text zone, matches script), then **stop and show all keyframes in beat order to the user**. Wait for explicit approval before submitting any video generation job. Regenerate only the individual beats the user wants revised.

---

## Part 2 — Multi-Shot Video Prompting & Generation (15–30 s)

### Duration & Structure
- Typical scroll-story videos run **15–30 seconds** across **4–6 beats** (roughly 3–5 s per beat).
- Check the chosen video model's max single-pass duration in `votrix tools media explore`:
  - **Fits in one pass** (e.g., `seedance-2.5` or `kling-4` supporting up to 30 s): generate the entire 15–30 s sequence in **one `reference_to_video` call** with all ordered keyframes attached.
  - **Exceeds model's single-pass cap** (e.g., a 15 s model for a 24 s script): split into 2 seamless segments (Segment 1 uses Keyframes `1..k`, Segment 2 starts on Keyframe `k` through `N`), then join cleanly with `ffmpeg` concat before frame extraction.

### Multi-Shot English Prompt Structure (`prompts/scroll-film.txt`, ≤ 4,000 chars)

Write clean production prose — no markdown headers, no bullet lists, no meta-commentary:

1. **Reference Preamble (1 sentence)**:
   `@Image1 to @ImageN are keyframes, in order. Each opens one successive full-frame shot following the script; each shot starts on its keyframe's exact composition.`
2. **One Paragraph per Shot (Shots 1..N)**:
   - Open with timecodes + framing: `Shot K — t0–t1 s. Full-frame <SIZE>, <angle>, <camera move>, <subject placement>, <focal length>.`
   - Start with `Opens on @ImageK:`, describe concrete physical action and camera motion in causal order with numeric speeds/angles (e.g., `orbits 25° clockwise at 6°/s`, `dolly forward at 0.35 m/s`), and end with the outgoing state (`Ends on the framing of @Image{K+1}.`).
   - Write `Hard cut.` on its own line **only** where the script intentionally cuts between scenes; omit `Hard cut.` for continuous camera moves.
3. **Camera & Color Grade (1 paragraph)**:
   - State camera movement style and lighting/color palette matching the keyframes (e.g., `log-flat` or the exact palette from Beat 1 so every shot matches seamlessly).
   - **No audio paragraph** — scroll-scrubbed videos are muted (`generate_audio: false`).
4. **Consistency & Clean-Frame Constraints (final paragraph)**:
   - Lock product identity and brand marks (`Same real product in every shot, geometry and colors matching @Image1; preserve all real product marks.`).
   - Prevent split-screen grid artifacts (`Count of visible panel borders: zero.`).
   - Close with: `No text, no labels, no watermarks, no UI elements.` *(Do not write `no logos` so real product branding stays intact.)*

### Running Video Generation via Votrix CLI

Copy [templates/video-request.json](../templates/video-request.json) to `work/video-request.json`, attach **only the ordered keyframes** in `image_urls`, inspect live parameters first, and submit:

```bash
votrix tools media explore seedance-2.5 --mode reference_to_video
votrix tools media run seedance-2.5 --mode reference_to_video \
  --input @work/video-request.json \
  --out ./preview/render
```

- Record `run_id`, `status`, `files[].path`, and `credits`.
- If the shell disconnects, **never resubmit blindly** — collect the running job with:
  ```bash
  votrix tools runs get <RUN_ID> --out ./preview/render
  ```

### Fallback Ladder (If a Run Fails or Is Rejected)
1. **Retry once** on the same model after reading `error.fix`.
2. **Switch to `kling` (`kling-4` or live alias from `media list`)**: run `votrix tools media explore kling --mode image_to_video` and adapt the JSON fields to match its schema (e.g., `start_image_url`, `middle_image_urls`, `end_image_url`).
3. **Switch to `gemini` (or another live video model from `media list`)**: run `explore`, split into ≤ 15 s segments if needed, and update shot timestamps.
4. **If all video models fail**: stop spending credits, ship the clean static keyframe stacked version, and inform the user clearly.

### Fixing Specific Shot Issues
When a rendered clip has a flaw in one beat, **patch only that shot's paragraph** in `prompts/scroll-film.txt`:
- Split-screen / grid borders appearing → reinforce `Full-frame` on every shot and `Count of visible panel borders: zero.`
- Unintended cut during a continuous move → specify `one continuous move through these shots` in the camera paragraph.
- Product geometry or logo drift → restate exact product anchors in the affected shot and double-check that beat's keyframe.
