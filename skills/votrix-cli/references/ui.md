# `votrix tools ui` — UI Design Generation

Generate visual reference designs for a single component, a page section, or a complete landing page. The backend uses an art-director model to interpret your brief, assets, and references, write the final image prompt, and select which images are passed to the image generator.

## Commands

```bash
votrix tools ui list
votrix tools ui explore design
votrix tools ui run design --mode component|section|page --type TEXT --brief TEXT [--asset PATH ...] [--reference JSON|PATH ...] [--out DIR] [--no-wait]
```

## Strict Input Schema for `design`

`design` accepts **exactly five fields**. Any legacy or extra field (`site_type`, `story`, `layout`, `accent`, `ratio`, `content`, `width`, `height`) is rejected.

| Field | Required | Meaning |
|---|---|---|
| `mode` | Yes | `component`, `section`, or `page`. Controls design scope (sent as `input.mode`), **not** image generate vs. edit. |
| `type` | Yes | Website or product category (e.g. `"flagship audio brand"`, `"B2B SaaS analytics"`). |
| `brief` | Yes | Complete design goal, audience, structure, copy, and anti-patterns to avoid. |
| `asset` | No | Real material images to appear in the design (product photos, logos, UI screenshots). Local paths auto-upload. |
| `reference` | No | Visual reference images, as plain paths/URLs or `{"image": "...", "usage": "..."}` objects. |

### Reference Rules and Limits

- **Combined image cap**: at most **16 images total** across `asset` + `reference`.
- **Natural-language `usage`**: describe intent in one clear sentence — do **not** invent enum fields or forwarding flags.
  - Good: `"Recreate this layout structure while replacing the product and copy."`
  - Good: `"Same-site homepage: match typography and brand styling, but design an independent layout. Extract style into text; do not pass this image directly to the image model."`
  - Good: `"Reference only the bottom specification table rhythm."`
- Local paths inside `{image, usage}` objects are uploaded automatically.
- **Canvas size**: `page` mode outputs a tall full-page canvas (`1280 × 3840`). Component and section dimensions are chosen automatically.
- **Pricing**: exact credit cost is determined after prompt writing, so advance `--max-credits` caps cannot be pre-checked for `design`.

## Examples

### Full-page design with product asset and style reference

```bash
votrix tools ui run design \
  --mode page \
  --type "direct-to-consumer espresso machine" \
  --brief "Full homepage in 5 sections. Section 1 hero shows the brushed-steel espresso machine in dark studio lighting with copy on the left third. Sections 2-5 cover extraction craft, thermal specs, bundle options, and FAQ. Avoid 3-column icon cards." \
  --asset ./assets/espresso-front.jpg \
  --reference '{"image":"./refs/editorial-ref.png","usage":"Borrow the editorial spacing and serif/sans contrast only; do not copy the layout or pass this image to the image model."}' \
  --out ./design/home
```

### Long briefs via `@design.json`

```json
{
  "mode": "page",
  "type": "flagship wireless headphones",
  "brief": "Full product launch page in 4 sections. Section 1: scroll-story opening frame...",
  "asset": ["./assets/headphones-front.png", "./assets/logo.svg"],
  "reference": [
    {
      "image": "./refs/homepage.png",
      "usage": "Same-site homepage: keep typography and accent discipline, design a new product-page layout."
    }
  ]
}
```

```bash
votrix tools ui run design --input @work/design.json --out ./design/product
```

## After Generation

Inspect `result.design_mode`, `result.image_size`, `result.input_images`, `result.generation_images`, and open the downloaded file from `files[].path` to verify visual quality. Design images are **visual direction references** — never crop or slice a generated design image to use as production website assets or video keyframes.
