# Connected keyframes and short transition videos

## Keyframe plan

Each scene record contains an ID, reference assets, resting composition, text zone, chapter copy and the route to the next scene. For spatial tours, record doorways, walking clearance, direction and destination. For products or abstract stories, record subject anchors, intended reveal and outgoing composition. Plan neighboring endpoints together; a prompt cannot reliably repair incompatible geometry.

Generate with `votrix tools media list` → `explore <image-model> --mode <mode>` → `run`. Use the user's selected image provider through Votrix CLI. Pass approved scene/subject references via the live schema's asset fields. Choose aspect ratio and resolution for the intended composition; retain returned originals. Keep website text/UI out of images and reserve readable copy space. Preserve actual product shapes, colors and marks. Inspect every image, then show the ordered set for approval. Revise rejected images before generating their associated movies.

## One movie per adjacent pair

Query `votrix tools media explore <video-model> --mode image_to_video`. Confirm both-endpoint support, duration values, aspect ratio, resolution, audio and pricing. The fields in [templates/video-request.json](../templates/video-request.json) illustrate a common schema, not a substitute for discovery. Select the user-chosen model; do not silently substitute another paid provider.

Target 3 seconds, or 4 seconds for a longer move. If unsupported, use the shortest supported value appropriate to the route and disclose the model limitation before submission. Record requested generation duration, actual source duration, approved playback rate and effective on-page duration separately. Existing accepted movies need not be regenerated merely because a new default is shorter.

Write a separate prompt for each leg:
- Exact departure and arrival compositions from the two references.
- One concrete camera path/action, with a plausible distance and turn for the available time.
- Identity/lighting/material anchors that must remain consistent.
- A short smooth deceleration into a steady arrival, without consuming the film with long idle holds.
- No unplanned cut, dissolve, ghosting, object replacement or geometry morph. For a doorway handoff, specify real opaque foreground occlusion rather than asking furniture to transform.

Submit the request as JSON and persist the response immediately:

```bash
votrix tools media run <video-model> --mode image_to_video \
  --input @work/transition-01.json --max-credits <budget> --no-wait
votrix tools runs get <run-id> --no-wait
```

Download via `--out preview/transition-01` only when local inspection needs the file. Reuse asset IDs as inputs for later runs. An interrupted wait/download does not mean generation failed. Inspect the same run, never blindly resubmit. On failed generation, read the error before one bounded correction; repeated visual failure calls for changing the route or endpoints, not spending indefinitely on the same prompt.

## Revisions and return path

N keyframes normally define N−1 forward legs. Replacing one keyframe invalidates only its neighboring legs and their return versions. Preserve successful unaffected media. For backward movement, choose either a separately generated return, a verified lossless reversed derivative, or an explicit still return. Preencoded reverse video keeps forward playback timing; never rely on a negative native-video playback rate. Check the quality and cost of a return movie before generating it.
