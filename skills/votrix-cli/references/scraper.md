# `votrix tools scraper` — Web and Social Content Scraping

Collect real-time posts, discussions, and page content from supported platforms (such as Reddit, X, and web sources) for audience research, voice-of-customer mining, and competitor analysis.

## Commands

```bash
votrix tools scraper list
votrix tools scraper explore <source> [--mode <mode>]
votrix tools scraper run <source> [--mode <mode>] [--input JSON|@FILE] [--PARAM VALUE ...] [--max-credits N] [--out DIR] [--no-wait]
```

## Workflow Rules

1. **List active sources first**: run `votrix tools scraper list` to see currently supported scrapers.
2. **Inspect filters and output fields**: run `votrix tools scraper explore <source>` to check exact filter flags (e.g. `--where`, `--query`, `--limit`), rate/item caps, `returns` row fields, and credit cost.
3. **Start small**: begin with a tight `--limit` (e.g. `10–20`) to verify signal quality before pulling large datasets.
4. **Recover long scrapes**: if a scrape disconnects, run `votrix tools runs get <RUN_ID> --out ./out` instead of re-running.

## Examples

```bash
votrix tools scraper list
votrix tools scraper explore reddit-posts
votrix tools scraper run reddit-posts \
  --where r/SEO \
  --query "new site not ranking" \
  --limit 20 \
  --out ./research/reddit
```
