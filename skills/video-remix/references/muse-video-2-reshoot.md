# Muse Video 2 · Paloma Vega date-night reshoot

Use this example when a recurring presenter should perform the same story in a visibly different setting. The original hook is getting ready for a date. Checking the hem creates a moment of uncertainty. The relieved smile resolves it, and the final turn shows the complete outfit. Those beats survived the move from a bedroom and gingham dress to a pink dressing room and black dress.

## Reuse the technique

1. Start with the approved performer's face and build. Give each reference a specific job. Ask the model to adjust the pose if the source silhouette conflicts with the performer's proportions.
2. Use one authorized full-color video for the action sequence, emotional turns, pauses and cuts. Specify what the camera actually sees on frame one, including the light source, camera height and positions of two or three objects. Replace the old landmarks explicitly.
3. For another brief, replace the person, set, clothes, timing and dialogue with the approved brief and its own reference. The dress was a creative choice here. Keep verified SKU details fixed when the product is the subject.
4. Keep image and voice slots stable across cuts. If a continuity still is needed, limit it to set and wardrobe. Check whether the new shot picks up the wrong face or body from that still.

## Inputs used for these two prompts

Both requests used `muse-video-2` in `video_to_video` mode, `9:16`, `720p`, and `duration: 19`. The 38.4-second source exceeded the model's single-request limit at the time. With approval, it was split on the existing cut from adjusting the bow to holding up shoes. Each request received its own consecutive full-color segment as `@Video1`. Together they covered all 1,152 source frames at 30 fps. Audio was removed from the source. Check the current model schema before adapting these settings.

| Prompt token | Input field | Role in this example |
|---|---|---|
| `@Video1` | `video_urls[0]` | First request, frames 0–573. Second request, frames 574–1151. Both start their local clock at zero. |
| `@Image1` | `reference_image_urls[0]` | Approved frontal portrait |
| `@Image2` | `reference_image_urls[1]` | Nine views of the same face |
| `@Image3` | `reference_image_urls[2]` | Athletic build, visible through the upper hips. Leg proportions remain less constrained. |
| `@Image4` | `reference_image_urls[3]` | Second request only. A still from a previous take supplies the room and wardrobe. |
| `@Audio1`, `@Audio2` | `reference_audio_urls[0]`, `[1]` | Two approved samples of one voice, in the same order for both takes |

Each block below is the complete prompt from one successful request. Copy one block per segment. The repeated casting and voice instructions are intentional. Substitute the actual assets in the corresponding input arrays.

## Part 1 · Greeting, dress and accessories

```text
CASTING PRIORITY — ONE PERSON THROUGHOUT
Paloma Vega, age 25, is the only performer. Use our Paloma photographs as the exclusive references for both her face and her physique. This casting takes priority over every visual cue from @Video1.
FACE: Match @Image1 for her exact face, skin tone, eyes, nose, lips, jawline and hairline. Use @Image2 for the same facial geometry in three-quarter and profile views. Keep her light honey-blonde hair with deeper roots, soft light freckles and subtle blush. Preserve her identity when she turns, smiles, looks down, approaches the lens or reappears after a cut.
BODY: Use @Image3 exclusively for Paloma’s physique. Preserve her shoulder width, arm definition, torso length, waist and hip proportions and natural athletic build under every outfit. Carry the same build into full-length and seated shots. Adapt each pose and the garment fit to Paloma’s body. Ignore the gym clothes, hairstyle, location and lighting in @Image3.
PERFORMANCE ONLY: Use @Video1 only for the sequence of actions, gesture timing, emotional beats, pauses and edit points. Never copy, blend in or revert to the source performer’s face, facial structure, body shape, silhouette or hair. Reperform the gestures with Paloma’s own anatomy and expressions. If the source pose conflicts with her proportions, adjust the pose. Keep Paloma unchanged from first frame to last.

Film a completely NEW photoreal live action take of Paloma in her sunlit pink dressing room. Reshoot the scene from scratch with a new performer, new wardrobe, fresh camera positions and entirely new architecture in EVERY shot starting frame 1. Use @Video1 ONLY as the rehearsal for story timing, gesture beats, pauses and edit points. The original pixels, room and wardrobe must disappear. Think an off-duty fashion creator filming herself on her phone, natural unpolished iPhone footage with lived-in textures and tiny exposure changes, real skin and flyaway hairs.

Replace the entire background from edge to edge: a real compact Los Angeles walk-in dressing room, dusty rose built-in paneled wardrobe doors with small brass knobs on the LEFT, a tall arched window through thin white linen on the RIGHT, natural light from the right streaking across pale oak floor. A low ivory boucle bench with rounded ends against the pink cabinets. Cropped side of a white vanity with a couple of perfume bottles. Keep the room plausible, slightly imperfect. No bed, no fan, no exposed clothing rack or green curtains anywhere. Phone propped up on the vanity diagonally facing the wardrobe, level at her chest, ordinary 1x lens, little headroom. Jump cuts to a different side angle and tight detail shots, never a commercial tracking shot. No titles or text at all, remove all source overlays. No borders or watermarks.
Her final look is a SOLID BLACK short tailored A-line dress in matte black crepe, with a distinctive broad ivory foldover neckline band, bare shoulders and a fitted waist. Plain sheer black tights, tiny gold pendant, one black satin hair bow at the back. No patterns, no gingham, no red dress. Keep the exact same dress throughout its shots.
One intimate conversational voiceover, never a sales pitch. Speak the quoted lines only, in sync with the corresponding actions. Natural pauses, no other voices. No music.

Use @Audio1 and @Audio2 together as the two voice references for ONE speaker, Paloma Vega. Match her young adult American English voice, slightly low, relaxed, confident and clear. Use the samples only for her vocal identity and pronunciation. Speak only the lines assigned to Paloma in the current script. Never repeat the sample dialogue or copy its background sounds. Match the main reference's pauses, emotional beats and lip timing while keeping Paloma's own vocal age, accent and timbre. Give all other speakers their own distinct voices.
0–4.8s New opening, Paloma close to the phone in a fitted pale blush ribbed tank and matching opaque high-waisted rose bike shorts, soft daylight on her face, dusty pink wardrobe behind her. She backs up, greets the lens with a hand, turns and reaches for the phone. Paloma: "Get ready with me for a date." "I like dressing very feminine."
4.8–6.2s Hard cut wider from the side. Same pale rose top, black tights on, she straightens the waistband. Paloma: "Tights!"
6.2–11.4s Cut to the new solid black dress with the ivory neckline already on, she smooths the skirt, checks the length looking down and pivots in profile. Paloma: "Mini dress."
11.4–14.6s She checks the hem from the side and relaxes into a relieved smile, turns back. Paloma: "Yay, it's not too short."
14.6–19s Tight shot from her other side. Paloma: "Accessories." She fastens a fine gold pendant, then pins the black ribbon above the loose blonde waves at the back of her head. Pause on the same adjustment as the rehearsal.
```

## Part 2 · Shoes, reveal and goodbye

```text
CASTING PRIORITY — ONE PERSON THROUGHOUT
Paloma Vega, age 25, is the only performer. Use our Paloma photographs as the exclusive references for both her face and her physique. This casting takes priority over every visual cue from @Video1.
FACE: Match @Image1 for her exact face, skin tone, eyes, nose, lips, jawline and hairline. Use @Image2 for the same facial geometry in three-quarter and profile views. Keep her light honey-blonde hair with deeper roots, soft light freckles and subtle blush. Preserve her identity when she turns, smiles, looks down, approaches the lens or reappears after a cut.
BODY: Use @Image3 exclusively for Paloma’s physique. Preserve her shoulder width, arm definition, torso length, waist and hip proportions and natural athletic build under every outfit. Carry the same build into full-length and seated shots. Adapt each pose and the garment fit to Paloma’s body. Ignore the gym clothes, hairstyle, location and lighting in @Image3.
PERFORMANCE ONLY: Use @Video1 only for the sequence of actions, gesture timing, emotional beats, pauses and edit points. Never copy, blend in or revert to the source performer’s face, facial structure, body shape, silhouette or hair. Reperform the gestures with Paloma’s own anatomy and expressions. If the source pose conflicts with her proportions, adjust the pose. Keep Paloma unchanged from first frame to last.

Film a completely NEW photoreal live action take of Paloma in her sunlit pink dressing room. Reshoot the scene from scratch with a new performer, new wardrobe, fresh camera positions and entirely new architecture in EVERY shot starting frame 1. Use @Video1 ONLY as the rehearsal for story timing, gesture beats, pauses and edit points. The original pixels, room and wardrobe must disappear. Think an off-duty fashion creator filming herself on her phone, natural unpolished iPhone footage with lived-in textures and tiny exposure changes, real skin and flyaway hairs.

Replace the entire background from edge to edge: a real compact Los Angeles walk-in dressing room, dusty rose built-in paneled wardrobe doors with small brass knobs on the LEFT, a tall arched window through thin white linen on the RIGHT, natural light from the right streaking across pale oak floor. A low ivory boucle bench with rounded ends against the pink cabinets. Cropped side of a white vanity with a couple of perfume bottles. Keep the room plausible, slightly imperfect. No bed, no fan, no exposed clothing rack or green curtains anywhere. Phone propped up on the vanity diagonally facing the wardrobe, level at her chest, ordinary 1x lens, little headroom. Jump cuts to a different side angle and tight detail shots, never a commercial tracking shot. No titles or text at all, remove all source overlays. No borders or watermarks.
Her final look is a SOLID BLACK short tailored A-line dress in matte black crepe, with a distinctive broad ivory foldover neckline band, bare shoulders and a fitted waist. Plain sheer black tights, tiny gold pendant, one black satin hair bow at the back. No patterns, no gingham, no red dress. Keep the exact same dress throughout its shots.
One intimate conversational voiceover, never a sales pitch. Speak the quoted lines only, in sync with the corresponding actions. Natural pauses, no other voices. No music.
@Image4 is strictly a set and wardrobe reference. Use only its pink cabinetry, bench, window light, black cap sleeves and ivory neckline. Ignore the person in this still completely. Keep the face from @Image1 and @Image2 and the build from @Image3. Start with the black bow already clipped at the back of her blonde hair. Match her speaking naturally on camera with precise lip sync to the quoted lines and a relaxed intimate delivery.
Use @Audio1 and @Audio2 together as the two voice references for ONE speaker, Paloma Vega. Match her young adult American English voice, slightly low, relaxed, confident and clear. Use the samples only for her vocal identity and pronunciation. Speak only the lines assigned to Paloma in the current script. Never repeat the sample dialogue or copy its background sounds. Match the main reference's pauses, emotional beats and lip timing while keeping Paloma's own vocal age, accent and timbre. Give all other speakers their own distinct voices.
0–1.7s Paloma already dressed in the solid black dress, ivory neckline, black tights. She raises a pair of ivory ankle socks in one hand and black patent Mary Jane ballet flats in the other, facing the phone. Paloma: "Socks with ballet flats."
1.7–5.2s She sits on the low ivory bench in front of the pink wardrobe, puts the socks and black shoes on. Jump cuts to the foot slipping into a shoe, then back to the seated side view.
5.2–8.5s She lifts both feet slightly to appraise the result, pleased. Paloma: "I'm liking it." Pause as she stands.
8.5–12.3s Fresh closer cut at the vanity. Paloma: "Okay, final look!" Steps back into a clear full body view, tosses hair, turns and lifts one foot behind her in profile to show the shoe.
12.3–15.8s Paloma: "Yes, it's cute." Turns to face phone, clearly satisfied, adjusts hair.
15.8–19s Paloma: "Okay, bye!" Walks close to the phone and reaches for it, end there.
```

## Review the cut

The edit restored each 19-second output to its original segment length, aligning picture and speech before adding captions and a separate original instrumental. The join lands at 19.133 seconds. Check the last bow adjustment against the first shoe shot, then compare the opening close-up, profile turn and seated view with the approved references. The window frame and neckline shifted slightly between these takes. Casting instructions reduce ambiguity but cannot guarantee an identical performer or set across generations.
