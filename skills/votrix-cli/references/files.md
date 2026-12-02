# `votrix tools files` — Workspace Assets and Public URLs

Manage reusable files inside your Votrix workspace: upload local files privately to obtain an `asset:<id>`, search saved files, download workspace assets, publish a single file to a permanent public URL, or publish an entire image folder (such as scroll-story WebP frame sequences) under one public prefix.

## Commands

```bash
votrix tools files upload <PATH> [<PATH> ...]
votrix tools files get <ASSET_ID>
votrix tools files pull <ASSET_ID> [<ASSET_ID> ...] [--out DIR]
votrix tools files publish <ASSET_ID|PATH> --name <NAME>
votrix tools files publish-dir <DIR> --name <PREFIX>
votrix tools files library [--query TEXT] [--mime-group GROUP ...] [--before CURSOR] [--limit N]
```

## Key Distinction: `upload` vs `publish` vs `publish-dir`

| Command | Visibility | Returns | When to Use |
|---|---|---|---|
| `upload` | Private to workspace | `asset_id` + metadata | Passing files to other Votrix CLI tools (`media`, `ui`, `social`) or archiving inputs without exposing them publicly. |
| `publish` | Permanent public URL | Public HTTPS URL + publication metadata | Embedding a single image, video, poster, or downloadable file in a live website. |
| `publish-dir` | Public prefix for all images in a folder | `base_url`, `count`, and `files` | Publishing an entire sequence of images (`webp`, `jpg`, `png`, `avif` — e.g. scroll-story frames) in one command with filenames preserved (`base_url + filename`). |

## Rules and Tips

- **Check `library` before re-uploading** large brand assets (logos, product photos, posters) that may already exist in the workspace.
- **Prefixes and names must be new**: `publish-dir --name <PREFIX>` requires an unused prefix (reusing an existing prefix returns a conflict). When re-exporting frames or replacing an asset, bump a version suffix (e.g. `<site>-hero-d-v2`) and update the page reference instead of overwriting live URLs.
- **Verify `count` after `publish-dir`**: confirm returned `count` matches your local folder's image count before wiring `base_url` and `count` into your website.
- **`publish-dir` publishes images directly inside `<DIR>`** (`webp`, `jpg`, `png`, `avif`) without altering filenames — frame `0001.webp` is served at `${base_url}0001.webp`.

## Examples

```bash
# Upload private source files and get asset IDs
votrix tools files upload ./assets/product-front.jpg ./assets/logo.png

# Search existing workspace files
votrix tools files library --query hero --limit 20

# Publish a single file (e.g. static fallback keyframe or muted video) to a public URL
votrix tools files publish ./preview/keyframes/01.webp --name launch-hero-beat1-v1

# Publish entire desktop and mobile scroll-story frame folders in one command each
votrix tools files publish-dir ./preview/frames/desktop --name launch-hero-d
votrix tools files publish-dir ./preview/frames/mobile  --name launch-hero-m

# Download an existing workspace asset locally
votrix tools files pull ASSET_ID --out ./assets
```
