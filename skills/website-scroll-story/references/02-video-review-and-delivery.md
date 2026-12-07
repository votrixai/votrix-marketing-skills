# Video review and cloud delivery

## Inspect the real outputs

Use [scripts/qa-video.sh](../scripts/qa-video.sh) per transition. It reports actual duration, dimensions, cadence, codec, pixel format and color metadata; exports source-size endpoints and a small contact sheet; and reports possible cuts. Contact sheets are reduced inspection previews; they must never replace the original movie. A clean still does not prove clean motion: inspect denser samples or playback for uncertain doorway moves, morphs, occlusion and flicker.

Compare every previous ending with the next beginning. Check framing, subject positions, geometry, exposure and color. Do not hide a bad join with a crossfade by default. If a leg is flawed, revise only that leg or its incompatible endpoint. Give the user all individual viewing URLs, actual duration/resolution and any observed limitations. A complete preview is optional; if needed and stream signatures match, concatenate with FFmpeg `-c copy` and verify packets or decoded frames. Do not download/re-upload a joined file merely to provide links that already exist.

## Reuse cloud media

Record source run ID, asset ID, original URL/public URL, byte size and probe metadata in the project manifest.

1. Reuse an existing browser-accessible URL if it is suitable for the deployment lifetime. A temporary signed address is not a durable website asset.
2. If a permanent public URL is needed, publish the cloud asset directly:

```bash
votrix tools files get <asset-id>
votrix tools files publish <asset-id> --name <unique-name>.mp4
```

3. Upload a local path only for a genuinely new local asset, such as a necessary verified compatibility or reverse derivative. Inspect existing library/publication state after an interrupted upload before retrying. Do not re-upload generated originals.

Verify public access, media type and byte-range support. Store heavy media outside `site/`. Reuse image assets the same way for posters and reduced-motion views.

## Preserve fidelity and test compatibility

Keep original masters unchanged. Requested codec/resolution may differ from returned encoding; probe files rather than reporting requested settings as facts. Do not silently downscale, reduce frame cadence/bit depth, tone-map, sharpen, interpolate or lossy-reencode.

Before scaling a batch, use the first representative clip to check actual returned encoding, target-browser decoding, transferred bytes and cold-start time. Distinguish the target browser from a headless test browser; a headless codec limitation alone does not justify bulk creation of large compatibility derivatives. Inspect one derivative's size and loading behavior before preparing the rest. Preserve the master, and surface a substantial delivery tradeoff before adopting it.

Test decoding in the actual browser with real playback and advancing presented frames. `canPlayType()` is only a selection hint. Prefer original video when supported; if a compatibility derivative is required, preserve native dimensions, cadence, color and decoded pixels, compare frame hashes, and disclose the size/loading implications. A codec's `lossless` option alone is not evidence. If exact compatibility would be impractical, present the concrete tradeoff instead of silently downgrading the asset. Keep original download URLs available.

For reverse derivatives, compare their decoded frames against the original decoded frames in reverse order. Validate native pixels, frame count/cadence and metadata, then test browser playback. Browser `object-fit: cover` may crop composition without changing source files; confirm mobile subject visibility and use native portrait generation when composition requires it.
