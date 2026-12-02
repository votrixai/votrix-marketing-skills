# `votrix tools files` — Workspace Assets and Public URLs

Manage reusable files inside your Votrix workspace: upload local files privately to obtain an `asset:<id>`, search saved files, download workspace assets, or publish a file to a permanent public URL for use in live websites and social posts.

## Commands

```bash
votrix tools files upload <PATH> [<PATH> ...]
votrix tools files get <ASSET_ID>
votrix tools files pull <ASSET_ID> [<ASSET_ID> ...] [--out DIR]
votrix tools files publish <ASSET_ID|PATH> --name <NAME>
votrix tools files library [--query TEXT] [--mime-group GROUP ...] [--before CURSOR] [--limit N]
```

## Key Distinction: `upload` vs `publish`

| Command | Visibility | Returns | When to Use |
|---|---|---|---|
| `upload` | Private to workspace | `asset_id` + metadata | Passing files to other Votrix CLI tools (`media`, `ui`, `social`) or archiving inputs without exposing them publicly. |
| `publish` | Permanent public URL | Public HTTPS URL + publication metadata | Embedding images, videos, posters, or downloadable files inside a live website (especially to keep `site deploy` bundles under 10 MB). |

## Rules and Tips

- **Check `library` before re-uploading** large brand assets (logos, product photos, posters) that may already exist in the workspace.
- **Give `publish --name` descriptive, versioned names** (e.g. `hero-poster-v1.webp`, `product-demo-muted.mp4`). If you replace an asset, bump the version suffix so live pages and caches stay predictable.
- **Check for batch directory publishing**: if a newer CLI version supports directory publishing (check `votrix tools files --help`), use it for large frame sequences; otherwise host multi-hundred-frame sequences on static object storage / CDN (Cloudflare R2, S3, Bunny, Vercel Blob, etc.) and keep only lightweight HTML/CSS/JS inside your website deploy folder.

## Examples

```bash
# Upload private source files and get asset IDs
votrix tools files upload ./assets/product-front.jpg ./assets/logo.png

# Search existing workspace files
votrix tools files library --query hero --limit 20

# Publish a poster or video to a public URL for HTML embedding
votrix tools files publish ./preview/hero-poster.webp --name launch-hero-poster-v1

# Download an existing workspace asset locally
votrix tools files pull ASSET_ID --out ./assets
```
