---
name: video-remix
description: "Adapt a chosen TikTok, Reel or other video into a timed breakdown, storyboard, prompt or original short for product-led and influencer-led accounts. Use for 钩子拆解、分镜、带货视频复刻、网红 IP 重拍、固定人物重拍 and Muse Video 2 reference-based reshoots."
metadata:
  version: "0.3.4"
  updated: "2026-12-27"
---

# Video Remix

Start from a chosen reference or an evaluation handoff. No prior ranking is required. Use the user's language for the report and the audience's language for on-screen copy. Follow [production and review](references/production.md) for the product-led example and edit checks.

Choose what must stay consistent for this brief.

- **Product video.** Protect the verified product and its use. See the [dog rain suit example](references/production.md#dog-rain-suit-motion-guide-prompt) for a replaceable cast and a motion guide.
- **Influencer video.** Protect the approved performer’s face, build and voice across shots. Read the [Paloma Vega reshoot](references/muse-video-2-reshoot.md) for both complete Muse Video 2 prompts and the roles of the full-color video, images and voice samples. Preserve the chosen story and emotional timing. Change wardrobe, location and framing according to the brief.
- **Creator demonstrating a product.** Apply both sets of checks. Keep the exact SKU even when the set changes.

For influencer videos, preserve the lead and all approved supporting characters. For open fictional adult supporting roles, prefer handsome white men or beautiful white women unless the brief specifies otherwise. Describe each role separately in the generation prompt. Verify continuity at the opening, after turns or occlusions and in the final frames. When recasting one role in an approved take, preserve the remaining cast, styling, set, timing and sound.

### Paloma Vega reshoots

Both conditions are mandatory, including for direct requests.

- **Input.** Supply the entire verified full-color source as Muse Video 2 `video_urls[0]` / `@Video1`. Keep every frame in order. Audio rights are separate. No motion guide, stills, grayscale, blur or outline replacement. Use the single source for hook, script, actions, pauses, emotional timing and payoff. Cast the approved face, multi-view grid and build with `@Image1–3`. An additional set image may guide the location only.
- **Output.** Reshoot from frame one. Describe the new set and landmarks, wardrobe (except fixed SKUs), light direction, camera position and composition explicitly. Name source landmarks to remove. Compare the opening, turn, reveal and ending side by side. Ignore faces and text. If it still looks like the same shoot, mark it failed and withhold publication. Face replacement, grading, mirroring or cropping alone cannot pass. Verify identity and story fidelity separately.

For Paloma Vega, check the actual input even on direct requests. With sound off and text ignored, identify the visual hook at 0–3 seconds and the later visible action or payoff. If either is missing or unverified, stop before rendering and report the gap. Never invent a scene to rescue a spoken recap. Repeat the muted check on the finished edit.

## Production steps

1. **Inspect the source.** For an audience brief, use the first-three-seconds check in `video-audience-analysis`, including on directly supplied clips. Watch the actual opening, reveal, key action and close. Distinguish post copy from on-screen captions. If playback fails, identify which evidence is available and what cannot be timed from it.
2. **Map the story.** Record each beat's timestamp, visible action, framing, emotional shift, viewer question and answer. Preserve explicit constraints and the visual cause of the reaction. A large surprise needs a legible payoff. Stop here for a breakdown request.
3. **Choose what changes.** Hold verified SKU details and truth claims fixed. Use framing, movement and lighting to emphasize the intended cue and reduce distractions within the approved action. For garment-led openings, keep the garment and what happens to it easy to see. Preserve the reference beats. In a product-led account, a recurring presenter, pet identity or separate character reference is optional. Use real samples for factual proof. Label speculative scenes as concepts.
4. **Build the requested output.** For a prompt or storyboard, deliver the timed specification. For a requested render, verify the model, supported reference input, budget and scope. Follow the project’s reference requirements. Use a motion guide only for briefs that permit it. Preserve prior exports and recover interrupted jobs by ID. Disclose the actual reference method.
5. **Review the edit.** Compare matching timestamps for the hook, reveal, character or product continuity and payoff. Replay the first three seconds muted without relying on captions. Compare what now attracts attention with the intended cue. Flag any shift in likely motivation before approval. Check pacing in motion, subtitle clearance and any audio through the end. Deliver the requested asset with duration, changes and remaining limitations. Keep publication and spend distinct from production.

For an experiment, return the creative ID or filename, the variable changed and what stayed fixed so the subsequent evaluation can compare like with like.
