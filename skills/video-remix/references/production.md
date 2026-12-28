# From reference to an original short

## Map the beats

Inspect the reference visually, especially the first four seconds, the transitions and the final CTA. For analysis use only the visual stream when source music is unavailable for use. A coarse contact sheet can miss a falling cup or the precise cut. Inspect those moments at higher cadence.

For each beat record **time → action and framing → viewer question or emotion → next answer → what to keep → what to change**. Label inferred emotions as hypotheses. Distinguish on-screen captions from the post description. A cut is useful when it changes what the viewer knows.

### Worked example · 15-second dog rain suit

| Approximate time | Function | Original adaptation |
|---|---|---|
| 0–0.7 s | Signal who this is for and where they are | A shopper in a burgundy sweatshirt carries coffee down a warehouse aisle. The product is out of frame. |
| 0.7–3.1 s | Create an unanswered question | Her eyes widen, the cup leaves her hand, she covers her mouth, then points right. |
| 3.1–4.7 s | Pay off the reaction | Follow the pointing hand in one fast right pan. Settle on an entire pallet of identical mint boxes, then move close enough to read the dog photo. |
| 4.7–6 s | Bridge discovery to use | Cut to the same box opening on an oak floor beside a curious corgi. |
| 6–10.8 s | Show the mechanism and the joke | Show the sleeves, zip and hood. Leave the dog's expression readable. |
| 10.8–15 s | Show movement, then invite action | Follow the short legs through the door, cut to a low frontal walk and finish on a clear next action. |

The first trial opened on the dog already dressed. It gave the answer before creating curiosity. A second added surprise but only revealed a single garment. A third matched the source's actor, room and packaging too closely. The final trial retained the reaction, camera direction, large display and timing while recasting the shopper and dog. Its creative quality was reviewed. Its sales and retention are unknown.

## Preserve the right details

- **Story constraints** include the reaction, suspense interval, camera direction, scale of reveal, emotional payoff and order of events. Adapt these to the actual reference. A utility demonstration may work best by showing the result immediately.
- **Replaceable details** can include cast, wardrobe, animal, room, props, camera height and surface textures. For a real listing, match the actual SKU and packaging. Use the seller's assets for details that matter. A concept can explore alternate packaging if clearly labeled.
- **Factual claims** require evidence. The Costco display was a fictional skit. Avoid implying unverified retail distribution or endorsement. For a live listing use a truthful setting, verified price and working purchase path. AI scenes cannot establish performance, safety or fit. Keep proof shots from real samples when the claim depends on them.

## Guide the model

For a full-color reference with a recurring presenter, use the [two-part Muse Video 2 reshoot example](muse-video-2-reshoot.md). If the brief requires the original full-color video, keep it in the video input and get approval before switching to a motion guide.

Use a reference the user can use with the chosen provider. A direct clip can preserve too much visual identity. A motion guide can help when timing matters more than appearance. An original blocking clip or timed storyboard can substitute if the source cannot be supplied to the model. Describe the actual input method accurately.

For a permitted vertical clip, this optional FFmpeg example recreates the edge-guide approach. Use a clean source without overlaid captions when possible. Inspect the guide for lost gestures or retained lettering. Keep the original untouched.

```bash
ffmpeg -n -i reference.mp4 -map 0:v:0 -an \
  -vf "fps=10,scale=144:256:flags=area,format=gray,gblur=sigma=1.3,edgedetect=low=0.065:high=0.17:mode=wires,gblur=sigma=0.65,negate,scale=432:768:flags=bicubic,setsar=1,fps=24,format=yuv420p" \
  -c:v libx264 -crf 17 timing.mp4
```

With Votrix, check `votrix tools media list` and `votrix tools media explore <model> --mode <mode>` for supported inputs, duration, aspect ratio and cost. With another requested provider use its live schema. Verify the actual video-reference field before submission. If unsupported, disclose that limitation before changing the reference method. The trial used Muse Video 2.0 in generate mode, one silent motion reference, a 15 s vertical output and no separate face images. Text recasting is a reasonable first attempt for a disposable character. A fixed identity or exact SKU may need additional references.

### Dog rain suit motion guide prompt

```text
Create a full-color believable handheld phone video. Use the motion guide for timing, gestures and edit points. Recast the shopper as a curly-haired woman in burgundy and the dog as a ginger-and-white corgi. Natural indoor lighting and everyday textures. Keep the verified garment consistent throughout.
0–3.1 s. Walk toward camera holding a white takeaway cup in the right hand. Spot something to camera right, gasp, drop the cup visibly past the knees, cover mouth, then point right.
3.1–4.7 s. Whip-pan right following the fingertip. Land on the full stack of boxed rain suits. Hold the wide reveal before moving closer.
4.7–6 s. Match cut to the same package being opened on an oak floor. The dog sniffs the garment.
6–10.8 s. Show paws going into sleeves, chest zipper closing and hood settling. Hold the head tilt.
10.8–15 s. Follow through the door. Side view of a splash, then front tracking at paw height. Keep the four legs and clothing physically consistent.
Silent clean picture. No added titles or interface graphics.
```

## Edit and verify

1. Compare the opening, reaction, reveal and payoff at matching timestamps. For recurring presenters, check facial features, proportions, voice and wardrobe through cuts and turns. For the rain suit, check object release, pointing direction, product continuity, leg count, closure and fit. Watch the motion around every cut. Fix repeated unboxing, blurred caption remnants, visual artifacts or dead air before paying for another full generation.
2. Add audience-language captions in post. Example beats are “When a dog mom sees THIS…”, “A raincoat for all FOUR little legs”, and a single truthful next action. Keep captions off the eyes, product and platform controls. Only offer a keyword-to-link flow when fulfillment is available.
3. If audio is in scope, derive the mood, instrumentation and accent timing. Use an authorized track or make an original instrumental with Sound. In the example, buoyant disco with brass and bass builds through the reaction, leaves a brief space for cup impact, hits the reveal near 3.5 seconds and lifts the final walk. Layer footsteps, fabric, splash and a short closing sound where useful. Lower music briefly around key effects. Listen to the mixed export through the end.
4. Verify duration, dimensions, audio, caption readability and playback. Keep the clean render and edit separate. Record the tested variable, source, prompt, model, actual inputs, quote, job ID, cut changes and unresolved issues in the project work area. Avoid putting private links, customer media or run data in the skill repository.
