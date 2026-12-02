# `votrix tools media` — Image, Video, and Audio Generation

Generate or edit images, create image-to-video or multi-reference videos, and produce audio through one live model catalog.

## Commands

```bash
votrix tools media list
votrix tools media explore <model> [--mode <mode>]
votrix tools media run <model> [--mode <mode>] [--input JSON|@FILE] [--PARAM VALUE ...] [--max-credits N] [--out DIR] [--no-wait]
```

## Workflow Rules

1. **Always check live names and schemas first**:
   - `votrix tools media list` returns active models across `image`, `video`, and `audio`, plus family aliases (such as `seedance`, `kling`) and domain defaults (`image`, `video`, `audio`).
   - `votrix tools media explore <model> --mode <mode>` returns accepted parameters, valid enums (resolutions, aspect ratios, durations), and `credits.at_defaults`.
2. **Use `@file.json` for structured multi-reference requests**:
   - Inline flags work well for simple text/single-image calls.
   - Multi-keyframe `reference_to_video` requests (with long prompts and ordered `image_urls` arrays) are cleaner and less error-prone with `--input @request.json`.
3. **Local paths auto-upload**:
   - Any local file path in a parameter or inside `image_urls` in `@request.json` is uploaded automatically and passed as `asset:<id>`.
   - You can also pass public HTTPS URLs or existing `asset:<id>` values from `votrix tools files upload`. Never pass a `run_id` as an image input.
4. **Control video cost**:
   - Video is billed by duration and resolution. Test composition and motion on the shortest viable duration first, and pass `--max-credits N` when running within a budget.
5. **Handle interrupted runs cleanly**:
   - Record `run_id` immediately. If the command exits or times out, collect outputs with `votrix tools runs get <RUN_ID> --out <DIR>` instead of submitting a duplicate job.

## Examples

### Image editing with product reference

```bash
votrix tools media explore gpt-image-2.6 --mode edit
votrix tools media run gpt-image-2.6 --mode edit \
  --prompt "Matte black wireless headphones on dark slate surface, single soft rim light from camera left, generous dark negative space on the left third, no text, no watermarks" \
  --image-url ./assets/product-original.jpg \
  --out ./preview/keyframes
```

### Single-image to video

```bash
votrix tools media explore seedance --mode image_to_video
votrix tools media run seedance --mode image_to_video \
  --image-url ./preview/keyframes/01.png \
  --prompt "Slow dolly forward at 0.3 m/s as rim light sweeps across the brushed aluminum bezel." \
  --duration 5 \
  --out ./preview/render
```

### Multi-keyframe reference-to-video (recommended via `@file.json`)

Save `work/video-request.json`:

```json
{
  "prompt": "@Image1 to @Image3 are keyframes, in order. ...",
  "image_urls": [
    "preview/keyframes/01.png",
    "preview/keyframes/02.png",
    "preview/keyframes/03.png"
  ],
  "duration": "8",
  "resolution": "1080p",
  "aspect_ratio": "16:9",
  "generate_audio": false
}
```

Explore the target model/mode first to confirm exact field names (e.g., `task`, `duration` type, `image_urls` vs `start_image_url`/`end_image_url`), then run:

```bash
votrix tools media explore seedance-2.5 --mode reference_to_video
votrix tools media run seedance-2.5 --mode reference_to_video \
  --input @work/video-request.json \
  --out ./preview/render
```

## Inspecting Output

`run` returns `{"run_id", "status", "result", "files", "estimate_credits", "credits", "error"}`. Read actual downloaded paths from `files[].path` — do not guess filenames.
