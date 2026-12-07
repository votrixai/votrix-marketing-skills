# Website Tools

What to run locally, and what to run through the Votrix CLI. Full CLI details are in the `votrix-cli` skill; this file covers how a website build uses it.

## The Line

| Do locally | Use the Votrix CLI |
|---|---|
| Write code, copy, sitemap, design notes | Generate or edit images and video (`tools media`) |
| Screenshots, link checks, image and video processing | Host media at permanent public URLs (`tools files`) |
| Serve and preview the site | Deploy, roll back, env vars, domains (`tools site`) |
| Decide keywords and on-page SEO | Keyword and domain data (`tools seo`) |
| | Visitor and funnel data (`tools site track`) |

## Votrix CLI

Run `votrix` directly. Every command has `--help`, so check it before first use. Output is JSON on stdout; read `error.fix` on failure. Use `votrix credits` to check the balance.

### Media: `votrix tools media`

```bash
votrix tools media list                                    # available models
votrix tools media explore <model> [--mode <mode>]         # parameters, modes, price
votrix tools media run <model> --mode <mode> --input @req.json --out <dir> [--max-credits N]
```

- Images: `gpt-image-2.6`, which also does full-page design images; `seedream-5.5`. Use `edit` mode with a reference photo to keep a product looking the same. Local file paths passed as image values are uploaded automatically.
- Video: **`gemini-omni-flash` by default**. Make a clean keyframe image first (no text, no UI, no watermark), then use `image_to_video` at `1080p` with an explicit duration (usually 5–6 seconds for a hero loop, subject to the live schema). Explore the mode and price before running. If the user is unhappy with the result, offer `seedance-2.5`, quote its current higher cost, and switch only with their agreement. Honor an explicitly requested model.
- Always `explore` before the first run of a model, and pass `--max-credits` on expensive runs.
- Generate only what the site uses.
- Runs wait by default or return at once with `--no-wait`. Check them with `votrix tools runs list|get|stop`. After a timeout, never resubmit blindly: `runs get <id> --out <dir>` first.

Model names change on the backend; `list` is the truth.

### Files: `votrix tools files`

```bash
votrix tools files publish <path> --name <name>            # one file -> permanent public URL
votrix tools files publish-dir <dir> --name <new-prefix>   # every image in a folder -> base_url + filename
votrix tools files library                                 # search saved workspace files
```

All images and videos on a site are published here first. The page uses the public URL, and the URL goes into `work/assets.md`.

### Sites: `votrix tools site`

```bash
votrix tools site deploy site --name <site>                # deploy the site/ folder; waits by default
votrix tools site list
votrix tools site versions <site>                          # history and the live version
votrix tools site deploy --name <site> --version N         # roll back to version N
votrix tools site status <site> [--logs]
votrix tools site env set <site> --from-file <file>|-      # KEY=VALUE lines; see integrations.md
votrix tools site env list <site>                          # names only
votrix tools site domain add|status ...                    # custom domain and DNS check
```

- The deploy zip is **at most 10 MB**. Keep images and videos out of `site/`, as public URLs. If it is too big, move media to public URLs and delete unused files, then deploy again (`scripts/deploy-size.sh site` checks first).
- Use one stable site name per website, and record it in `memory.md`. For a shareable preview before going live, deploy to a separate name such as `<site>-preview`.
- Hosting runs serverless functions: a file in `site/api/` becomes an endpoint under `/api/` and can read env vars through `process.env`.
- After a deploy, open the live URL and check it. A timeout does not mean the deploy was cancelled: check with `status`.

### Tracking: `votrix tools site track`

```bash
votrix tools site track enable <site>
votrix tools site track events <site> [--period 7d|30d|90d] [--by source|page|device|country|...] [--event NAME]
votrix tools site track funnel <site> --steps visit,inquiry_click,inquiry_submitted [--by source]
```

In the page: `data-track="<name>"` on an element records its clicks, and `window.votrix?.track?.("<name>")` records a confirmed outcome. Names use lowercase letters, digits and underscores, 1–40 characters; `visit` is reserved for page views. Use `events` for where visitors come from and what they click, and `funnel` for conversion step by step. If `data_status` is `not_installed` or `no_events`, fix tracking before reading counts as zero traffic.

### SEO Data: `votrix tools seo`

```bash
votrix tools seo list                                      # available datasets
votrix tools seo explore <tool>                            # inputs, outputs, credits
votrix tools seo run <tool> --input @req.json [--max-credits N]
```

The datasets cover keyword metrics, variants and related keywords, the keywords and pages a domain ranks for, and backlinks. `list` shows the current set. They cost credits, so explore first.

For a site feature that needs the user's own account (forms, booking, payment, GA4), read [integrations.md](integrations.md).

## Local Toolbox

| Tool | Use |
|---|---|
| Playwright + Chromium (Python) | `scripts/screenshot.py` for full-page shots at several widths and scroll positions; `scripts/check-links.py` to crawl and find 404s. Always against `http://localhost:8080`, never `file://` |
| `scripts/serve.sh` | Serve `site/` locally (Python `http.server`) |
| Pillow | Crop, resize, convert to WebP, compress, make contact sheets |
| ffmpeg | Trim, transcode, compress video, make posters, extract frames |
| `scripts/vendor-fx.sh` | Copy `gsap.min.js`, `ScrollTrigger.min.js`, `lenis.min.js` into `site/vendor/` instead of loading a CDN |
| `scripts/deploy-size.sh` | Check the deploy zip stays under 10 MB |

If Playwright is missing: `pip install playwright pillow && python3 -m playwright install chromium`.

Put large temporary files (renders, frames, downloads) in a temp directory, not in the project or `site/`.
