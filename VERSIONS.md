# Skill Versions

Current versions of all skills in `votrix-marketing-skills`. Agents can compare their locally installed `SKILL.md` (`metadata.version`) against this table to check whether an update is available.

| Skill | Version | Updated | Latest Change |
|---|---|---|---|
| [`votrix-cli`](skills/votrix-cli/) | `0.1.0` | 2026-12-01 | Covers `media`, `ui`, `files` (incl. `publish-dir`), `site`, `seo`, `scraper`, `social` (incl. `connect`), and `integrations` |
| [`website-scroll-story`](skills/website-scroll-story/) | `0.4.0` | 2026-12-03 | Download every forward/return movie on initialization; retain files across chapters, bound live decoders, expose progress and retry |

## How to Update

```bash
npx skills update
# or reinstall from this repository
npx skills add votrixai/votrix-marketing-skills
```
