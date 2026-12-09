---
name: image-midjourney
description: "Create finished images with Midjourney for any destination (social posts, ads, posters, web pages, stores): the destination's own rules are looked up first, Midjourney makes four images per run for taste, every image is checked against those rules and the brief, and GPT Image edits repair only what failed. Use whenever an image is needed or the user requests a new one. Run the whole loop at once with `votrix flow ask image-midjourney-flow`."
metadata:
  version: "0.2.0"
  updated: "2026-12-08"
---

# Create images

**One command for the whole loop:** `votrix flow ask image-midjourney-flow` with the brief, on-image text, ratio and product photos attached; it delivers the images that passed and `images.md`. Use the steps below to run it yourself or to see what the flow does.

Midjourney has the best taste (light, composition, people, mood) and writes short English text well enough; GPT Image follows instructions and fixes things precisely. So: **Midjourney makes the image, you check every one, GPT Image repairs only what is wrong.** The commands are the votrix CLI: `votrix tools media explore <model>` for parameters and price, `votrix tools media run <model> ... --out <dir>`.

## Decide before generating

**1. Destination and its rules.** Find out where each image will be used (a platform, a placement, a page slot, a marketplace listing) and what that destination requires: aspect ratio and size, background, how much of the frame the subject fills, text, logos and watermarks allowed or not, safe zones, content policies. Look up the destination's current rules when you are not sure; they change. Write them down as this job's checklist; step 2 below checks every image against it. Changing the ratio afterward means remaking the image.

The tables below are common reference values, not the rules themselves; the destination's current rules win.

| Destination | Aspect ratio |
|---|---|
| Instagram post / carousel | **4:5** portrait (1080x1350) |
| Instagram / Facebook Stories, Reels covers | **9:16** (1080x1920) |
| Facebook post | 4:5 or 1:1 |
| X | **16:9** (1600x900) or 1:1 |
| LinkedIn | 1:1 (1200x1200) or 4:5 |
| YouTube thumbnail | **16:9** (1280x720) |

For an image used on several platforms, use the main one's ratio and crop for the others. Always set the ratio explicitly.

**Ads:** one concept is made in every ratio its placements need, not one image left for the platform to crop:

| Placement | Aspect ratio |
|---|---|
| Meta feed (Facebook, Instagram) | **4:5** (1080x1350), plus 1:1 |
| Meta Stories and Reels, TikTok | **9:16** (1080x1920): keep text and product out of the top ~14% and bottom ~35%, where the profile, caption and button sit |
| Meta right column, search results | 1:1 |
| Google display (responsive) | 1.91:1 (1200x628, made at 2:1 and cropped) and 1:1 (1200x1200) |
| Pinterest | 2:3 (1000x1500) |

At least 4:5 and 9:16 for every Meta ad concept. Check 9:16 images against the safe zone.

**Web pages:** the ratio follows the image's slot in the page layout (the design or `website-builder` sets it), not a platform. Usual slots: hero 16:9 or wider (2:1, 21:9), with a 4:5 or 9:16 version for phones; cards and article images 3:2 or 4:3, one ratio per set; product and avatar 1:1; half-width split sections 4:5 or 1:1; the share preview (Open Graph) 1200x630, made at 2:1 and cropped. Keep the subject inside the centre so desktop and phone crops both hold it, or make each version separately.

**2. Available assets.** Check the user's brand files (logos, product photos, colours, fonts) and this request's materials.

**3. Text or no text.** Decide per image, and follow the destination's rules (some forbid text entirely). Posters, covers, carousel slides and image ads usually carry a headline; photos, mood, scene and product-listing images usually carry none. When text is needed, keep it as short as the message allows: by default a headline of a few words, optionally a subhead, a badge and a price. Midjourney writes short Latin-script text well; long text, fine print, exact legal wording and other scripts go in the caption or the page, or are typeset afterwards (Pillow, or HTML/CSS rendered to an image).

**4. The logo is applied afterward.** Generated logos distort. Ask for "no logo, URL or account name", then place the original logo file unchanged afterwards (Pillow, or HTML/CSS rendered to an image).

## Preserve the actual product

The product in the image must be the one the user sells.
- Pass the real product photo as an image reference and describe the product in one line (shape, colours, cap, label). Midjourney sets the scene, the people and the mood; when its product is off, a GPT Image edit with the product photo as reference brings it back to the real one.
- Models can drift on fine label text and logo details, so the check compares every readable word and the logo with the real photo. Still wrong after two fix rounds: reject the image.
- Without a real photo, make a mood image or a text graphic without the product, or ask for a photo. Never invent the user's product.

## 1. Midjourney: one run, four images

`votrix tools media run midjourney --prompt "..." --aspect_ratio 4:5 --out <dir>`. One run always returns four images; `explore` shows the price per run at each speed (`relax` is cheaper and queues). Keep all four: they are four variants, not three spares.

Write the prompt in this order: subject and setting, the people and what they do, style (kind of photography, light, lens, colour, mood), then the text, if any, with every string in double quotes and its position. Think the image through first; never paste the user's request in as the prompt.
- Good: "A latte on a pale wooden table, morning side light, overhead view, blurred cafe window behind, warm palette, upper third left empty."
- Poor: "A promotional image for a cafe."

**When the image carries text, design the type.** Models set text plainly unless told how it should look. Decide the typography yourself from the brand, the buyer and the picture, and describe it in the prompt:
- **Character:** a type style that fits the brand (its mood, category and price level); one or two typefaces at most.
- **Hierarchy:** the headline is the most visible element after the subject; supporting lines clearly smaller; weight and size matched to each line's role.
- **Legibility:** strong contrast with what sits behind it, readable on a phone at feed size; place it on a calm part of the picture, or give it a background that keeps it readable without looking added on.
- **Fit:** colours, alignment and spacing taken from the image, so the text looks designed into it; generous margins; nothing over faces, hands or the product.
- **Finish:** crisp, evenly spaced letters; say what to avoid (warped, outlined, 3D or decorative letters, extra words).

Write it as a short passage in your own words for this image; there is no fixed style to copy.

For a set (carousel, campaign), write one shared style block (medium, background, palette, typography, light) and paste it into every prompt.

## 2. Check every image

Open each of the four at full size and write the result per image:

| Check | Pass when |
|---|---|
| Text (if any) | Every string matches letter for letter (spell it out); nothing extra; readable at feed size |
| Typography (if any) | The headline stands out right after the subject; the type suits the brand and sits naturally in the picture |
| People | Natural hands (count fingers), faces and bodies; the action is the one asked for |
| Product | Matches the real photo: shape, colour, readable label words and logo, letter for letter |
| Objects | No stray or duplicated objects; no invented product, logo or brand |
| Composition | The subject and the headline lead; text covers no face, hand or product; in 9:16 ads, text and product sit inside the safe zone |
| Destination rules | Every item on this job's checklist from step 1 (background, fill, text allowed, safe zone, policies) |
| Compliance | No medical claims, fake news branding, forbidden before/after, or a real person's likeness |

Classify each: **pass**; **fix** (local problems only: a wrong letter, a hand, an extra object, a weak or misplaced headline); **reject** (composition, people or setting wrong as a whole). If all four are rejected, change the prompt to say what went wrong and run once more.

## 3. Fix with GPT Image

`votrix tools media run gpt-image-2.6 --mode edit` with the image to fix as the first input. Keep this frame and fill the brackets from your check:

```text
Edit this image.
KEEP exactly: [people, setting, light, colour, grain, framing, and all text that is already correct].
FIX only: [each problem, one per line, e.g. the subhead must read exactly "…"; her left hand holds the bottle; make the headline larger and bolder].
REMOVE: [stray objects].
No other changes, no added text or logos.
```

Fix only what the check found; don't restyle. Check the result again. At most two fix rounds per image; if it still fails, reject it. Never deliver an image with wrong text. `explore` shows the price per edit.

## Carousels

- 2–10 images with the same ratio, palette and typography so they read as one set; the strongest first.
- Generate them with the same style block.

## Delivery

Show every image that passed, with one line each on what it is. Make only the changes the user requests. Keep the prompts and checks with the files; save approved images that will be reused (a recurring cover style). For ads, name each image so its sales trace back: the ad name and `utm_content` carry the same string.
