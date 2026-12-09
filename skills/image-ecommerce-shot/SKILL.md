---
name: image-ecommerce-shot
description: "Beautiful, professional commercial product photography that does not look AI-generated, for any product: brand-store and lookbook-quality images (studio editorial, tonal backdrops, lifestyle and location, movement, details) that make people want the product. Sets the visual direction from the product and its brand, studies how the best brands in the category shoot (found with the google-images scraper on their product pages), then makes the set with Seedream 5.5 using the seller's real product photo, keeping the product exact and the model consistent across the set. Marketplace rules (Amazon main images and the like) apply only when the user names that channel. Use when a product needs store, campaign or listing images."
metadata:
  version: "0.4.0"
  updated: "2026-12-09"
---

# Ecommerce Product Shots

The goal has three parts, all required: **beautiful** (light, mood, styling and composition that make people want the product), **professional** (the level of the best brand stores and lookbooks in the category) and **not AI** (nobody looking at it should suspect it was generated), with a product that is exactly the seller's. Nothing here is a fixed list: you decide the direction and where to look.

Commands are the votrix CLI: `votrix tools media explore <model>` for parameters and price, `votrix tools media run <model> ... --out <dir>`. Quote the cost of the set before generating.

## 1. Understand the job

From the brief and the materials, settle:
- **Product:** what it is, category, material, colours and variants, what makes it desirable, what a buyer needs to see (fit, texture, how it moves or opens, details).
- **Brand and buyer:** positioning (basics, premium, luxury, trendy, technical), mood, who buys it. Use the user's brand material when there is any.
- **Where the images go**, only as far as the user says: their own store, a campaign, social, a marketplace. Don't assume a marketplace.
- **The seller's real product photos:** required for anything the product appears in. Without them, stop and ask; never invent a seller's product. Note what each photo shows (front only, back, details).

## 2. Set the visual direction

Decide how this product should be photographed to look its best, and write it in `direction.md` in a few lines:
- **Setting:** studio with a seamless or tonal backdrop, a textured set (plaster, linen, stone), an interior, a street or landscape, or a mix across the set.
- **Light:** soft daylight, hard sun with real shadows, a window, a studio key; warm or cool.
- **Palette:** colours that flatter the product (tonal with it, or a clear contrast).
- **Model and styling** (when worn or used): type, attitude, what they wear with it, hair and makeup level.
- **Composition and energy:** still and graphic, candid, in motion; how close.

Choose from the product and the brand, not from habit. A pink trench for a premium-minimal brand might want a warm-grey tonal studio and a city street at golden hour; a kitchen knife, a dark stone set with hard side light.

## 3. Study the best brands

Find how the best brands in the category photograph products like this, with the `google-images` scraper (`votrix tools scraper explore google-images` for its input and price). Its results include stock photos, blogs, Pinterest and amateur shots, so steer every query to brand photography and then filter.

**Queries.** Brand `site:` queries are what find brand photography; generic photographic queries return mostly stock, Pinterest, blogs and magazines. Use two brand queries and at most one generic. Put them in one run; each returns about 50 results whatever the limit asks (about 0.8 credits a query; a run of three took about 90 seconds in testing); look at the top 10 or so of each:
- `site:<brand domain> <category>` for one or two brands known for beautiful photography in this category at or above the product's positioning (for clothing, premium-minimal or design-led labels; for skincare, the leading prestige brands; for home, design-led retailers), or the brands the user names;
- the category plus the setting and mood from step 2 in photographic words (e.g. "women trench coat editorial studio tonal backdrop", "trench coat street style campaign golden hour");
- a specific shot the set needs (a detail, a movement frame).

**Keep 5–8** that pass all three:
1. **Source is the brand's or retailer's own product, collection or lookbook page** (`/products/`, `/product/`, `/p/`, `/collections/`, `/lookbook/` and similar). Drop stock sites, blogs, news, Pinterest and social posts.
2. **Large and clean:** long side about 1000 px or more, no watermark.
3. **Beautiful when you open it:** the kind of image the brand would put in a campaign; well lit, styled and composed. Average marketplace listings don't qualify. Reject anything labelled or recognisable as AI-generated, even on a brand page.

Download them into `references/` with each source page. If a site refuses a download, skip it; never work around a block.

Write `references/notes.md`: what makes them beautiful and real, as principles to apply, not one image's styling: light and shadow, colour and grade, set and props, model and pose, styling, composition and crop, how skin and fabric look, how a set of images varies (wide, medium, close, detail, movement).

## 4. Shot plan

One line per image: what it is (e.g. tonal studio full length; walking on a street; seated in an interior; fabric and buckle close-up), framing and mood, what of the product it must show. A set usually mixes a hero, a variation (angle or movement), a context or lifestyle image and a detail. Same model and the same light family across the set unless the direction mixes settings on purpose. Plan only views the real photos can support (no back view from a front-only photo).

If the user named a marketplace and a slot with rules (an Amazon main image, say), look up that channel's current rules for the category (seller help pages first, with date and source), including its rules on AI-generated people, and plan that slot to them. Every other image stays in the brand direction.

## 5. Make the images

**Seedream 5.5 (`seedream-5.5 --mode edit`)** makes every image: `votrix tools media run seedream-5.5 --mode edit --input @prompt.json --out <dir>`. Check `votrix tools media explore seedream-5.5` for sizes and credits; set `image_size` explicitly to the target ratio (e.g. `{"width": 1024, "height": 1440}` for a 5:7 fashion lookbook) and `"watermark": false`. Start with `"num_images": 1` per shot—Seedream's first-pass product fidelity is high, so generating one per shot and running remaining shots in parallel keeps cost low.
- Attach the real product photo(s) in `image_urls` and describe the product precisely: shape, colour, material, closures, prints, label, **and what it does not have** (name category defaults this product lacks, e.g. "no epaulettes, one gun flap on the left of the photo only, exactly four lower buttons, hem ending around the knee").
- Write the prompt from `direction.md` and `notes.md` in photographic terms (setting, directional light and shadow falloff, lens, palette, styling, pose, crop), in your own words for this product; never describe a reference image or pass a real model's face from a reference. Ask for real texture: natural skin with pores and small imperfections, real fabric creases and drape.
- **One model per set:** make and verify the hero shot first, then pass `[product_photo, hero_image]` in `image_urls` for every remaining shot (Seedream supports up to 10 reference images) so the same model, hair, styling and studio light carry cleanly across the set. Explicitly vary body angle, gaze direction and hand placement on each subsequent shot so later frames do not echo the hero's pose.
- **Detail shots:** attach a tight crop of the product photo around that detail plus the approved hero image (`[detail_crop, hero_image]`) and ask for a slightly angled three-quarter editorial crop (~15° turn) with raking directional light and shallow depth of field so it reads as a real close-up rather than a flat front copy.
- **Left and right:** name sides by their position in the picture ("on the left side of the photo"), not only the wearer's right or left, to prevent mirrored or doubled one-sided details.

**Not looking like AI.** Generated images give themselves away in the same few ways. Design against each in the prompt and check for each afterwards:
- **Faces and skin:** too symmetric, too smooth, the same pretty face, glossy lips and heavy makeup. Ask for an individual face, visible pores, small asymmetries and blemishes, natural brows, light makeup, a relaxed expression that isn't a pose.
- **Posture and hands:** catalogue-stiff or fashion-dramatic poses, hands floating or posed. Ask for a natural weight shift, hands doing something ordinary (in a pocket, holding the belt, swinging naturally), a moment rather than a pose.
- **Light:** everything evenly lit, glowing edges, a halo around the figure, shadows that don't match the light. Ask for one clear directional light source with real falloff into shadow and contact shadows that fall where it says.
- **Surfaces:** fabric too smooth and new, backgrounds too clean, everything in focus. Ask for creases, pulls at the seams, visible weave and texture, a backdrop with slight unevenness, a real lens (a focal length, shallow depth of field where it fits) and subtle grain.
- **Too much and too perfect:** over-saturated or warm-yellow colour cast, too many elements, a perfectly centred subject on a symmetric, empty set or street, smooth flawless surfaces. Keep it restrained, neutral true to colour, a little off-centre, with subtle life in the setting.
Compare every candidate with the references: if it would look out of place among them, it fails.

**Getting the product exact.** If any detail drifts:
1. Rerun `seedream-5.5 --mode edit` with the wrong details explicitly named and corrected in the prompt (e.g. "no epaulettes", "exact four lower buttons", "hem ending at the knee").
2. Fix a small, local detail with `seedream-5.5 --mode edit` (passing `[candidate, product_photo]` and locking everything else), or a **masked** GPT Image edit (`votrix tools media run gpt-image-2.6 --mode edit`, real photo as reference, `mask_url` limited to that detail) when strict pixel-level masking is needed. Done this way the edit is invisible.
3. **Never paste or redraw the whole product flat from the product photo onto the model**: it comes out like a sticker with no drape or matching light, and ruins the image. If the product still can't be made exact, say so and deliver what is exact.

Keep the generated size; never replace the real product photo with a model's "cleaned up" or enlarged copy, which changes details.

## 6. Check every image

Look at each image at full size, beside the references and the real product photo:

| Check | Pass when |
|---|---|
| Beautiful | It belongs next to the references: light, colour, styling and composition at that level; you'd put it on a brand's site |
| Not AI | Would pass as a real photograph among the references at full size: individual face with real skin, natural posture and hands, one coherent directional light with real shadows, fabric and background texture, true colour; no plastic skin, too-perfect face, over-smooth fabric, sticker-like product, glow or halo |
| Real product | Shape, colour, material, closures, print, readable label words and logo match the real photo |
| Plan and set | The planned shot; same model and light family as the rest, with distinct pose/framing |
| People and objects | Natural hands and bodies; no invented items, brands or text |
| Channel rules | Only for a slot the user put on a marketplace: every rule on its list |

Classify: **pass** only when it is beautiful, professional and not AI at once; **fix** (a small local detail) with a targeted edit, at most two rounds; **reject** (not beautiful enough, looks generated, or wrong as a whole). If a planned image has nothing that passes, rerun with a prompt that says what was wrong.

## 7. Deliver

The finished set in the shot plan's order, named `<sku>_<colour>_<nn>_<shot>.<ext>`, with any disclosure metadata a named channel requires for AI-generated people; `shoot.md` with the direction, the references and what was taken from them, the shot plan, each image's prompt, edits and check result, and the cost.

## Rules

- References show what beautiful looks like; they are used inside the job and never copied: no reference's composition, styling, pose or setting reproduced, never reused or published, no other brand's logo, tag or store shown.
- No real person's likeness from a reference; models are generated people.
- The product is always the user's real product, checked against their photo.
- Only the channel and slots the user asked for; don't add marketplace rules they didn't name.
