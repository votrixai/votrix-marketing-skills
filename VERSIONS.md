# Skill Versions

Current versions of all skills in `votrix-marketing-skills`. Agents can compare their locally installed `SKILL.md` (`metadata.version`) against this table to check whether an update is available.

| Skill | Version | Updated | Latest Change |
|---|---|---|---|
| [`ads-orchestrator`](skills/ads-orchestrator/) | `0.1.1` | 2026-12-06 | New: end-to-end ads funnel (competitor research via ads-affiliate-competitor-analysis, creatives, launch, KPI with Meta Ads account rules, email) |
| [`ads-affiliate-competitor-analysis`](skills/ads-affiliate-competitor-analysis/) | `0.1.0` | 2026-12-06 | New: find and verify Meta ad → bridge page → ClickBank affiliate funnels, offer-first, with evidence rules and cb_check.py |
| [`ads-funnel-pages`](skills/ads-funnel-pages/) | `0.1.1` | 2026-12-06 | New: presell, go-redirect, opt-in and landing pages, B2C vs B2B funnels, tracking |
| [`votrix-cli`](skills/votrix-cli/) | `0.1.0` | 2026-12-01 | Covers `media`, `ui`, `files` (incl. `publish-dir`), `site`, `seo`, `scraper`, `social` (incl. `connect`), and `integrations` |
| [`website-builder`](skills/website-builder/) | `0.1.1` | 2026-12-06 | New: website workflow with image-gen design references, content inventory, icon sheets, motion and SEO |
| [`website-scroll-story`](skills/website-scroll-story/) | `0.2.0` | 2026-12-02 | Streamlined to a lean 6-step pipeline (4–6 beats, 15–30 s, overlaid section titles/descriptions, 3 user approval gates, `seedream` keyframes, `files publish-dir`) |

## How to Update

```bash
npx skills update
# or reinstall from this repository
npx skills add votrixai/votrix-marketing-skills
```
