# Stage 2 — Clean Keyframes & Multi-Shot Video Prompting

## Part 1 — Generating Clean Per-Beat Keyframes

Generate one crisp, text-free 16:9 keyframe per beat (`preview/keyframes/01.png`, `02.png`, `03.png`, ...).

### Keyframe Rules
- **Zero watermarks, zero overlaid text** (no titles, labels, captions, prices, buttons, or UI chrome).
- **Preserve real physical product branding**: keep logos, engraved marks, dials, and labels printed on the product itself consistent with the user's real product photos.
- **Zero people**: no faces, bodies, or hands.
- **Reserve a clean text zone**: explicitly specify low-detail, quiet negative space in the area where the beat sheet places the headline (e.g. *"lower-left third remains deep shadowed slate with no bright highlights or fine texture"*).
- **Never crop from a design mockup or screenshot**: always generate fresh keyframes referencing real product photos (clean/retouch noisy or watermarked user photos first).
- **Resolution**: match 16:9 video aspect ratio (e.g. `2048 × 1152`).

### Consistency Chain (How to Keep All Beats Looking Like One Film)
1. **Beat 1 (`01.png`)**: use an image-editing model with the real product photo as reference. Describe lighting, angle, surface, and palette in concrete words.
2. **Beats 2..N (`02.png`, `03.png`, ...)**: pass **both `01.png` AND the real product photo** as references. Describe where the camera moved and what changed while keeping the exact same product, lighting direction, and color grade.
3. **Chaptered Cuts with a scene change**: copy the exact lighting and color-grade phrasing verbatim from Beat 1 into the new scene prompt so cuts stay cohesive.

### Running via Votrix CLI

```bash
votrix tools media list
votrix tools media explore gpt-image-2.6 --mode edit

votrix tools media run gpt-image-2.6 --mode edit \
  --prompt "16:9 studio product photograph of the matte black headphones from the reference image resting on dark graphite slate, front three-quarter angle positioned in the right third, single hard rim light from camera left grazing the anodized shell, lower-left third deep clean shadow with no detail, exact product silhouette and engraved mark preserved, no people, no text, no watermarks, no UI." \
  --image-url ./assets/product-original.jpg \
  --out ./preview/keyframes
```

### Keyframe Gate & User Approval (Mandatory Before Video)
First inspect every keyframe image yourself:
- [ ] No watermarks, overlaid text, borders, or UI elements.
- [ ] Product silhouette, finish, colors, and real marks match the source photo.
- [ ] Zero people, faces, hands, or reflections of people.
- [ ] Headline zone is visually calm and high-contrast for text legibility.
- [ ] Clear visual progression from the previous keyframe.

Regenerate any failing keyframe first. Once all keyframes pass your self-check, **stop and present all keyframes in beat order to the user for visual quality approval** (showing file paths or previews). Do **not** submit a video generation run until the user approves the keyframes — unless the user explicitly instructed you to run end-to-end without pauses.

---

## Part 2 — Multi-Shot Reference-to-Video Prompting

### Duration & Frame Budget
- Total duration: **6–10 seconds** (2–3 seconds per beat), generated in **one pass** with all keyframes attached in order.
- Why ≤ 10 s: desktop plays at 30 fps (max 300 frames) and mobile at 24 fps (max 240 frames). Longer clips bloat download size and mobile memory. If you have more beats than fit cleanly in 10 s, reduce beats or move extra points below the fold.

### Prompt Blueprint (English, ≤ 4,000 Characters)

Write the final prompt into `prompts/scroll-film.txt` with **zero markdown headers, zero bullet points, and zero meta-commentary** — clean production prose only:

1. **Reference Preamble (1 sentence)**:
   State that `@Image1` to `@ImageN` are ordered keyframes, each opening its corresponding full-frame shot of the same product.
2. **Shot Paragraphs (1 paragraph per beat)**:
   - Open with a structured header: `Shot K — t0–t1 s. Full-frame SIZE, angle, camera mount/movement, subject placement, focal length.`
   - Name the opening keyframe (`Opens on @ImageK:`), describe physical action in **strict causal order** (never scatter timestamps inside the paragraph), specify movement speeds and angles with **numbers** (`orbits 30° clockwise at 8°/s`, `dolly back at 0.4 m/s`, `85mm`), and state the outgoing state (`Ends on the side profile of @Image2.`).
   - **Camera Push / Product Orbit**: continuous movement across all shots — **do not write `Hard cut.`**.
   - **Chaptered Cuts**: put `Hard cut.` on its own line between shots.
3. **Camera Law & Grade (1 paragraph)**:
   - State camera mount/movement family + one explicit **anti-default** (e.g., *"camera slightly below the product's center line, foreground unobstructed"*).
   - Pick **one** grade family (never blend two) plus motivated key light:
     - **Log-flat** *(default when matching keyframe plates)*: desaturated milky blacks lifted to dark grey, rolled-off off-white highlights, motivated warm/cool split.
     - **Warm-tungsten**: amber key, soft shadows, filament halation.
     - **Cool-daylight**: blue-neutral sky, crisp directional shadow.
     - **Neon-noir**: deep blacks, wet specular reflections, single bright practical.
     - **Pastel-drift**: soft desaturation, milky whites, gentle contrast.
     - **Storm-desat**: grey-green slate, muted contrast, single warm ember accent.
     - **Ember-night**: deep negative space, single firelight key.
   - **Do not write an audio section** — scroll-scrubbed videos are always muted (`generate_audio: false`).
4. **Constraints (final paragraph — counters, not vague prohibitions)**:
   - Lock identity, real marks, and anti-drift facts with explicit counters:
     - `Same real product in every shot, geometry and colors as in the keyframes; product marks stay exactly as on @Image1.`
     - `Count of people, faces, hands or bodies in frame: zero.`
     - `Count of visible panel borders: zero.`
     - End with the single clean hygiene line: `No text, no labels, no watermarks, no UI elements.` (**Never** write `no logos` — real product logos must remain intact.)

### Complete Example Prompt (3 Beats, Product Orbit, 9 s)

```text
@Image1 to @Image3 are keyframes, in order. Each becomes one successive full-frame shot of the same product; each shot opens on its keyframe's exact composition.

Shot 1 — 0.0–3.5 s. Full-frame MEDIUM, front three-quarter, motion-control orbit, product in the right third, 50mm. Opens on @Image1: the matte black headphones in near-darkness on dark slate, one hard rim light from camera left. The camera orbits 30° clockwise at 8°/s while the rim light sweeps across the anodized shell, revealing the stitched leather headband. Ends on the side profile of @Image2.

Shot 2 — 3.5–6.5 s. Full-frame CLOSE-UP, side profile, motion-control orbit continuing, ear cushion filling the left two thirds, 85mm. Opens on @Image2: the ear cushion in raking light. The camera continues orbiting at 4°/s while the cushion compresses 4 mm and rebounds smoothly over 2 s, fine leather grain crisp and stable. Ends on the front framing of @Image3.

Shot 3 — 6.5–9.0 s. Full-frame WIDE, front, dolly back at 0.4 m/s, product centered, 35mm. Opens on @Image3 and pulls back until the complete headphones stand cleanly in the center of the frame, background falling to soft matte black.

Camera: motion-control moves only, one continuous move through all three shots, foreground clear, camera slightly below the product's center line. Grade: log-flat, graphite and warm grey, one motivated rim light from camera left, faint halation on edge highlights.

Same real product in every shot, geometry and colors as in the keyframes; product marks stay exactly as on @Image1. Count of people, faces, hands or bodies in frame: zero. Count of visible panel borders: zero. No text, no labels, no watermarks, no UI elements.
```

---

## Part 3 — Generating with Votrix CLI & Fallback Ladder

Attach **only the ordered keyframes** in `image_urls` — do not attach extra product photos or design mockups. Use [templates/video-request.json](../templates/video-request.json):

```bash
votrix tools media explore seedance-2.5 --mode reference_to_video
votrix tools media run seedance-2.5 --mode reference_to_video \
  --input @work/video-request.json \
  --out ./preview/render
```

Record `run_id`, `status`, `files[].path`, and `credits`. If the command disconnects, collect the finished render with `votrix tools runs get <RUN_ID> --out ./preview/render` rather than re-submitting.

### Fallback Ladder (On API Error, Moderation Reject, or Failed Run)
1. **Retry once** on the same model (after checking `error.fix`).
2. **Switch to Kling (`kling-4` or live alias from `media list`)**: inspect `votrix tools media explore kling --mode image_to_video` and rewrite the payload to match its exact schema (typically `start_image_url`, `end_image_url`, and ordered `middle_image_urls`) — never just swap the model name without matching its schema.
3. **Switch to Gemini (`gemini-omni-flash` or live alias)**: inspect `explore`, adjust shot timecodes to fit its supported duration ceiling.
4. **Graceful static fallback**: if all three fail, stop spending credits, publish the approved keyframes as WebP, and ship the clean static stacked fallback layout (and tell the user transparently).

### Quick Failure Diagnostics (Patch Only the Broken Shot)
- **Unwanted panel grid / split-screen borders**: reinforce `Full-frame` on every shot header and `Count of visible panel borders: zero.` in Constraints.
- **Unplanned hard cut during continuous push/orbit**: remove any abrupt scene-shift language between shots and state `one continuous move through all shots` in Camera Law.
- **Product silhouette or logo drifts**: strengthen identity anchor in the failing shot and verify the corresponding keyframe matched `01.png` tightly.
- **Camera drifts level and dead-center**: add an explicit anti-default in Camera Law (e.g., *"product in the right third, camera below center line — never level"*).
- **Text or watermark artifacts**: verify every input keyframe is 100% text-free and keep `No text, no labels, no watermarks, no UI elements.` as the closing line.
