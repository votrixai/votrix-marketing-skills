---
name: image-ecommerce-shot
description: "Beautiful, professional commercial product photography that does not look AI-generated, for any product — from a single hero shot to a full multi-shot set (studio editorial, tonal backdrops, lifestyle and location, movement, details). Sets the visual direction directly from the product and its brand (using web fetch on a brand's official site only if the user names a specific benchmark brand), then makes the requested image(s) with Seedream 5.5 using the seller's real product photo, keeping the product exact (and the model consistent whenever multiple shots are requested). Marketplace rules (Amazon main images and the like) apply only when the user names that channel. Use when a product needs store, campaign or listing images."
metadata:
  version: "0.5.1"
  updated: "2026-12-09"
---

# Ecommerce Product Shots

The goal has three parts, all required: **beautiful** (light, mood, styling and composition that make people want the product), **professional** (the level of the best brand stores and lookbooks in the category) and **not AI** (nobody looking at it should suspect it was generated), with a product that is exactly the seller's. Nothing here is a fixed list: you decide the direction from the product and its brand.

Commands are the votrix CLI: `votrix tools media explore <model>` for parameters and price, `votrix tools media run <model> ... --out <dir>`. Quote the cost of the requested image(s) before generating.

## 1. Understand the job

From the brief and the materials, settle:
- **Product:** what it is, category, material, colours and variants, what makes it desirable, what a buyer needs to see (fit, texture, how it moves or opens, details).
- **Brand and buyer:** positioning (basics, premium, luxury, trendy, technical), mood, who buys it. Use the user's brand material when there is any.
- **Where the images go**, only as far as the user says: their own store, a campaign, social, a marketplace. Don't assume a marketplace.
- **Count and scope (1 to any number):** make only how many images the user asked for. A single-shot request produces **1** image (do not force a multi-shot set); a multi-shot request (2, 4, or N) produces that exact set. If the user didn't specify a count, default to **1** strong hero image unless they asked for a full set/lookbook.
- **The seller's real product photos:** required for anything the product appears in. Without them, stop and ask; never invent a seller's product. Note what each photo shows (front only, back, details).

## 2. Set the visual direction

Decide how this product should be photographed to look its best, and write it in `direction.md` in a few lines:
- **Setting:** studio with a textured or tonal backdrop (warm-greige plaster, linen, stone, raw concrete floor), an interior, a street or landscape, or a deliberate mix across the set. Never default to sterile pure-white flat catalog seamless unless a named marketplace slot requires it.
- **Light:** one clear directional light source with real falloff into shadow and matching floor/surface contact shadows (soft north-facing window, low late-afternoon sun, crisp side light); warm or cool.
- **Palette:** colours that flatter the product (tonal with it, or a restrained contrast), keeping the product as the visual anchor.
- **Model and styling** (when worn or used): specific age/type, understated attitude, cohesive minimal wardrobe and footwear, natural hair and light bare-skin makeup.
- **Composition and energy:** still and graphic, candid mid-stride movement, street lifestyle, tight macro/three-quarter detail; slightly off-centre framing, 50–85 mm lens feel, subtle grain.

Choose from the product and the brand, not from habit. A dusty-rose trench for a premium-minimal label might want a warm-greige plaster studio with directional window light and a quiet limestone street in late sun; a kitchen knife, a dark stone set with hard side light.

**Benchmark brands (optional):** skip reference hunting by default—write `direction.md` directly from the product and brand. Only if the user explicitly names a specific benchmark brand (e.g. "shoot like XX's latest collection"), use standard web search / web fetch to look at a few product or lookbook pages on that brand's own site and capture its light, colour grade, styling and crop principles in `direction.md`. Never copy any image's composition, pose, styling, props or model likeness, and never download or republish another brand's assets.

## 3. Shot plan

One line per requested image (1 to N): what it is (e.g. tonal studio full length; mid-stride movement; candid walking on a street; fabric and buckle close-up), framing and mood, what of the product it must show. For a single image, write just that one shot. When the user asks for a multi-shot set, mix roles as needed (e.g. hero, movement/angle, context/lifestyle, detail) with the same model and light family unless the direction mixes settings on purpose. Plan only views the real photos can support (no back view from a front-only photo).

If the user named a marketplace and a slot with rules (an Amazon main image, say), look up that channel's current rules for the category (seller help pages first, with date and source), including its rules on AI-generated people, and plan that slot to them. Every other image stays in the brand direction.

## 4. Make the images

**Seedream 5.5 (`seedream-5.5 --mode edit`)** makes every image: `votrix tools media run seedream-5.5 --mode edit --input @prompt.json --out <dir>`. Check `votrix tools media explore seedream-5.5` for sizes and credits; set `image_size` explicitly to the target ratio (e.g. `{"width": 1024, "height": 1440}` for a 5:7 fashion lookbook) and `"watermark": false`. Start with `"num_images": 1` per shot—Seedream's first-pass product fidelity is high, so one image per shot keeps cost low (and for multi-shot sets, verify the first shot before running the rest in parallel).
- Attach the real product photo(s) in `image_urls` and describe the product concisely and precisely: shape, colour, material, closures, prints, label, **and what it does not have** (name category defaults this product lacks, e.g. "no epaulettes, one gun flap on the left of the photo only, one button below the gun flap on the left and none on the right, exactly four lower buttons in two columns, hem ending around the knee"). Keep the prompt tight and direct; avoid bloated descriptions or naming empty details (such as bare buttonholes) that can cause missing parts.
- Write the prompt from `direction.md` in concrete photographic terms (setting, directional light and shadow falloff, lens, palette, styling, pose, crop). Ask for real texture: natural skin with pores and small imperfections, real fabric creases and drape.
- **One model across multiple shots (when making 2+ images):** make and verify the first/hero shot before generating the rest—never chain a flawed image into later shots. Once it passes every check, pass `[product_photo, hero_image]` in `image_urls` for every remaining shot (Seedream supports up to 10 reference images) so the same model, hair, styling and studio light carry cleanly across the set. Explicitly vary body angle, gaze direction and hand placement on each subsequent shot so later frames do not echo the hero's pose.
- **Detail shots:** attach a tight crop of the product photo around that detail plus the approved hero image (`[detail_crop, hero_image]`) and ask for a slightly angled three-quarter editorial crop (~15° turn) with raking directional light and shallow depth of field so it reads as a real close-up rather than a flat front copy.
- **Left and right:** name sides by their position in the picture ("on the left side of the photo"), not only the wearer's right or left, to prevent mirrored or doubled one-sided details.

**Not looking like AI.** Generated images give themselves away in the same few ways. Design against each in the prompt and check for each afterwards:
- **Faces and skin:** too symmetric, too smooth, the same pretty face, glossy lips and heavy makeup. Ask for an individual face, visible pores, small asymmetries and blemishes, natural brows, light bare-skin makeup, a relaxed expression that isn't a pose.
- **Posture and hands:** catalogue-stiff or fashion-dramatic poses, hands floating or posed. Ask for a natural weight shift, hands doing something ordinary (in a pocket, holding the belt, swinging naturally), a moment rather than a pose.
- **Light:** everything evenly lit, glowing edges, a halo around the figure, shadows that don't match the light. Ask for one clear directional light source with real falloff into shadow and contact shadows that fall where it says.
- **Surfaces:** fabric too smooth and new, backgrounds too clean, everything in focus. Ask for creases, pulls at the seams, visible weave and texture, a backdrop with slight unevenness, a real lens (a focal length, shallow depth of field where it fits) and subtle grain.
- **Too much and too perfect:** over-saturated or warm-yellow colour cast, too many elements, a perfectly centred subject on a symmetric, empty set or street, smooth flawless surfaces. Keep it restrained, neutral true to colour, a little off-centre, with subtle life in the setting.

**Getting the product exact.** If any detail drifts:
1. Rerun `seedream-5.5 --mode edit` with the wrong details explicitly named and corrected in the prompt (e.g. "no epaulettes", "exact four lower buttons", "hem ending at the knee").
2. Fix a small, local detail with `seedream-5.5 --mode edit` (passing `[candidate, product_photo]` and locking everything else), or a **masked** GPT Image edit (`votrix tools media run gpt-image-2.6 --mode edit`, real photo as reference, `mask_url` limited to that detail) when strict pixel-level masking is needed for a stubborn small defect. Done this way the edit is invisible.
3. **Never paste or redraw the whole product flat from the product photo onto the model**: it comes out like a sticker with no drape or matching light, and ruins the image. If the product still can't be made exact, say so and deliver what is exact.

Keep the generated size; never replace the real product photo with a model's "cleaned up" or enlarged copy, which changes details.

## 5. Check every image

Look at each image at full size alongside the real product photo:

| Check | Pass when |
|---|---|
| Beautiful | Light, colour, styling and composition belong on a leading brand's store or lookbook |
| Not AI | Would pass as a real photograph at full size: individual face with real skin, natural posture and hands, one coherent directional light with real shadows, fabric and background texture, true colour; no plastic skin, too-perfect face, over-smooth fabric, sticker-like product, glow or halo |
| Real product | Shape, colour, material, closures, button count/positions, print, readable label words and logo match the real photo |
| Plan and set | The planned shot; same model and light family as the rest, with distinct pose/framing |
| People and objects | Natural hands and bodies; no invented items, brands or text |
| Channel rules | Only for a slot the user put on a marketplace: every rule on its list |

Classify: **pass** only when it is beautiful, professional and not AI at once; **fix** (a small local detail) with a targeted edit, at most two rounds; **reject** (not beautiful enough, looks generated, or wrong as a whole). If a planned image has nothing that passes, rerun with a prompt that says what was wrong.

## 6. Deliver

The finished image(s) in the shot plan's order, named `<sku>_<colour>_<nn>_<shot>.<ext>`, with any disclosure metadata a named channel requires for AI-generated people; `shoot.md` with the direction, the shot plan, each image's prompt, edits and check result, and the cost.

## Rules

- If a benchmark brand was inspected via web fetch, take only high-level principles (light, grade, framing): never reproduce its composition, styling, pose or setting, never reuse or publish its images, and never show another brand's logo, tag or store.
- No real person's likeness; models are generated people.
- The product is always the user's real product, checked against their photo.
- Only the channel and slots the user asked for; don't add marketplace rules they didn't name.
