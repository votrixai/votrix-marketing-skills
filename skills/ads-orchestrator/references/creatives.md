# Step 3 — Creatives

One folder per approved angle: `<product>/creatives/<angle-id>/`. Start each with `brief.md`: angle, pocket, hook type, script or copy, format, aspect ratios, landing URL with UTM (`utm_content=<angle-id>-<variant>`).

## Formats

| Format | How |
|---|---|
| Image ads (static, carousel) | The [`image-refine-generate`](../../image-refine-generate/SKILL.md) skill, or the whole loop at once with `votrix flow ask image-refine-generate-flow`: Seedream 5.5 generates the images (using product photos when present), each is checked, and targeted edits fix only what failed. Every Meta concept in 4:5 and 9:16; name each image like its ad so sales trace back (references/kpi.md) |
| AI UGC remake | `ugc-clone-flow`: the reference video from research, a real person's photo (with their consent), product photos and the brief (product, tone, lines to keep or change). Returns one 9:16 MP4 with voice. ≈ $0.37 per output second (30 s ≈ $12.5) |
| Product / commercial film | `ui-film-flow`: product photos and the brief. Returns `final.mp4` and `poster.jpg` |
| Edits from existing footage and images | Locally, with whatever tools you have (ffmpeg, Python, HTML rendered to video or images). Choose the method yourself; what matters is the result below |

```bash
votrix flow ask ugc-clone-flow - --file ref.mp4 --file person.jpg --file product.png --no-wait < <product>/creatives/<angle>/brief.md
votrix flow wait <session> --out <product>/creatives/<angle>/
votrix flow ask ugc-clone-flow "Change the last line to: …" --session <session>   # a change
```

## What Every Video Needs

However it is made:
- The hook (the angle's first line or image) lands in the first 1–3 seconds.
- Readable with the sound off: large captions inside the platform's safe zones.
- One message and one call to action, matching the landing page.
- Each ratio the placement needs (9:16 first; 1:1 or 4:5 for feeds), checked at that ratio.
- Watch it back (sample frames) before showing it: product accuracy, spelling, timing.

## Rules

- Quote the total cost of the batch before generating; start with one creative per angle, then add variants of the angles that win.
- Real people's likeness only with their consent; never imitate a real creator or celebrity.
- The product looks exactly like the user's photos; claims stay inside what the offer can back.
- Check every file before showing it: product accuracy, text spelling, audio sync, safe zones for the platform's UI.

Record each finished creative in `<product>/creatives/index.md`: file, angle, hook, headline, primary text, final URL.

**Checkpoint:** the user approves the creatives before launch.
