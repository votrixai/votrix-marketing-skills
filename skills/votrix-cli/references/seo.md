# `votrix tools seo` — Keyword, Domain, and SERP Datasets

Query structured search-engine datasets (keyword volume, difficulty, domain metrics, SERP data) via the live Votrix catalog.

## Commands

```bash
votrix tools seo list
votrix tools seo explore <dataset> [--mode <mode>]
votrix tools seo run <dataset> [--mode <mode>] [--input JSON|@FILE] [--PARAM VALUE ...] [--max-credits N] [--out DIR] [--no-wait]
```

## Workflow Rules

1. **Discover datasets first**: run `votrix tools seo list` to see available dataset names — do not guess dataset slugs.
2. **Inspect inputs and return schema**: run `votrix tools seo explore <dataset>` before querying. `explore` documents:
   - exact parameter names and JSON array/object expectations,
   - `returns` (the exact fields present in each result row),
   - `credits.at_defaults` for credit budgeting.
3. **Pass arrays cleanly**: wrap JSON arrays in single quotes on the CLI (e.g. `--keywords '["espresso machine","home espresso"]'`), or pass larger batches via `--input @seo-query.json`.
4. **Budget batch queries**: pass `--max-credits N` when running large keyword or domain lists.

## Example

```bash
votrix tools seo list
votrix tools seo explore keyword_metrics
votrix tools seo run keyword_metrics \
  --keywords '["scroll animation website","product launch page"]' \
  --max-credits 5 \
  --out ./research/seo
```
