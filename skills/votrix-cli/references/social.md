# `votrix tools social` — Connected Accounts and Post Publishing

Inspect connected social accounts, create draft or scheduled posts, update or cancel queued posts, and verify final delivery results.

## Commands

```bash
votrix tools social accounts [--platform NAME]
votrix tools social connect <PLATFORM> [--add-account | --account ID]

votrix tools social posts create \
  [--file JSON_FILE|-] \
  [--account ID ...] \
  [--caption TEXT | --caption-file FILE] \
  [--media URL|PATH|ASSET ...] \
  [--thumbnail URL|PATH|ASSET] \
  [--title TEXT] \
  [--schedule-at ISO_TIME | --draft]

votrix tools social posts update <POST_ID> [same flags as create]
votrix tools social posts list [--account ID ...] [--status STATUS ...] [--limit N] [--offset N]
votrix tools social posts get <POST_ID>
votrix tools social posts results <POST_ID>
votrix tools social posts cancel <POST_ID>
```

## Rules and Guardrails

1. **Verify or connect accounts first**: run `votrix tools social accounts` and use returned `account_id` values. To connect a new account (or reauthorize an inactive one), run `votrix tools social connect <platform>` (`instagram`, `facebook`, `tiktok`, `youtube`, `linkedin`, `pinterest`, `x`) and hand any returned `connect_url` to the user.
2. **Default to `--draft` unless live publishing is explicitly approved**:
   - `posts create` **publishes immediately** if neither `--draft` nor a future `--schedule-at` (with explicit timezone, e.g. `2026-12-15T17:00:00Z`) is supplied.
   - Never publish live posts without explicit user approval of account, copy, media, and timing.
3. **Media inputs**: `--media` accepts a public HTTPS URL, a workspace `asset_id`, or a local path (uploaded automatically). Repeat `--media` for multi-asset posts; use `--thumbnail` for video cover and `--title` for YouTube titles.
4. **Complex posts via JSON**: pass `--file post.json` containing `account_ids`, `caption`, `media` (`url` or `asset_id`, optional `thumbnail_url` / `thumbnail_asset_id`), `scheduled_at`, `draft`, `platform_configurations`, `account_configurations`.
5. **Verify real delivery**: a `processed` status does not guarantee platform delivery — run `votrix tools social posts results <POST_ID>` and confirm each platform's `success` field. After an uncertain write, check `posts list` / `posts get` before retrying.

## Example

```bash
votrix tools social accounts --platform youtube
votrix tools social posts create \
  --account ACCOUNT_ID \
  --title "Product Launch Film" \
  --caption "Introducing our flagship release." \
  --media ./launch.mp4 \
  --thumbnail ./poster.jpg \
  --draft
votrix tools social posts results POST_ID
```
