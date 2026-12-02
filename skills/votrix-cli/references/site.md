# `votrix tools site` — Static Deployment, Domains, and Funnel Analytics

Deploy static websites, manage versions and rollbacks, configure environment variables and custom domains, instrument browser events, and query visitor/funnel analytics.

## Hard Deployment Limit: 10 MB ZIP

Deployment archives **must not exceed 10 MB** (`10 × 1,024 × 1,024` bytes).
- Before running `deploy`, publish heavy images/videos with `votrix tools files publish` and multi-frame image sequences with `votrix tools files publish-dir`, replace local paths with the returned public HTTPS URLs, and remove local media folders from the deploy directory.
- Both the CLI (before upload) and the backend (including during version restores) enforce the 10 MB limit.

## 1. Deploy, Inspect, Rollback, and Pull

```bash
votrix tools site deploy <DIR|ZIP> --name <SITE> [--address <SUBDOMAIN>] [--no-track] [--no-wait]
votrix tools site deploy --asset <ASSET_ID> --name <SITE> [--no-track] [--no-wait]
votrix tools site deploy --name <SITE> --version <N> [--no-wait]    # restore earlier version

votrix tools site list
votrix tools site versions <SITE>
votrix tools site status <SITE> [--version <N>] [--logs]
votrix tools site pull <SITE> [--version <N>] --out <DIR>
```

- `deploy` waits until live by default. If a deploy fails or stalls, inspect `votrix tools site status <SITE> --logs`.
- `pull` downloads the archived deployment ZIP (defaults to live version). It contains **only the deployed site files** (no env vars or external planning docs), never overwrites existing local files, and does not auto-extract.

## 2. Environment Variables and Custom Domains

```bash
votrix tools site env list <SITE>
votrix tools site env set <SITE> --from-file .env [--target production|preview|all]

votrix tools site domain add <SITE> example.com
votrix tools site domain status <SITE> example.com
```

- Never print raw secret values from `.env` in terminal logs or replies.
- `domain add` returns DNS records to hand to the user; verify propagation later with `domain status`.

## 3. Visitor Tracking Instrumentation

New deployments **enable visitor tracking by default** (pass `--no-track` to opt out). Inspect the `tracking` field in the deploy response to confirm installation.

```bash
votrix tools site track enable <SITE>    # installs or upgrades collector (may redeploy live version)
votrix tools site track disable <SITE>   # disables collector (may redeploy live version)
```

### Browser Event API

- Page views are recorded automatically as `visit` (reserved — do not reuse for clicks).
- **Click events**: add `data-track` to interactive elements:
  ```html
  <a href="/buy" data-track="buy_click">Order Now</a>
  ```
- **Outcome events** (after form submit, checkout, or signup succeeds):
  ```js
  window.votrix?.track?.("waitlist_joined");
  ```
- **Naming rule**: 1–40 lowercase ASCII letters, digits, or underscores (`[a-z0-9_]{1,40}`). Pass only the event name string.
- Tag campaign links with standard UTM parameters (e.g. `?utm_source=instagram&utm_campaign=launch`).

## 4. Querying Events and Funnels

### Event breakdown

```bash
votrix tools site track events <SITE> [--period 7d|30d|90d] [--by FIELD] [--event NAME] [--where FIELD=VALUE[,VALUE...] ...] [--search TEXT] [--limit N]
```

- Defaults: `--period 30d`, `--by name`, `--limit 50` (max `200`).
- When grouping by any field other than `name` (e.g. `--by source`), `--event` defaults to `visit` unless specified.
- Returns `data_status`, `rows` (`visitors` = distinct anonymous browsers, `count` = total events), and `has_more`.

### Ordered conversion funnel

```bash
votrix tools site track funnel <SITE> \
  --steps visit,buy_click,waitlist_joined \
  --where source=utm:instagram \
  --period 30d --window 7d
```

- `--steps`: 2–5 comma-separated event names in sequence.
- `--window`: `1h`, `1d`, `7d` (default), or `30d` from the first step.
- **Filter/group semantics**: `--where` and `--by` apply to the **first step**, so a visitor who first arrived via `utm:instagram` and returned directly later to convert still counts.
- **Valid grouping/filter fields**: `source`, `campaign`, `medium`, `content`, `page`, `device`, `browser`, `os`, `country`, `city`, `day` (plus `name` for `events` only — not allowed for funnel `--by`).
- For `source` filters, use exact labels returned by `events` (such as `utm:instagram`, `direct`, or `referrer:example.com`).
- **Check `data_status` first**: if `data_status` is `"not_installed"` or `"no_events"`, verify tracking installation and trigger a real test visit before treating counts as zero traffic.
