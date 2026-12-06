# Ads Funnel Pages Skill

Plans and builds the pages of a paid-traffic funnel: presell/advertorial (bridge) pages, noindex go/redirect pages, lead-magnet opt-ins, campaign landing pages, thank-you pages and the SEO content site that feeds them. It decides which host serves what and what is indexed, wires tracking end to end (Votrix `site track` by default, BeMob/Voluum/RedTrack optional), and tests the full click path before any ad spend. Each page is built with the [`website-builder`](../website-builder/) skill.

```
ad → presell (en.example.com) → go page (go.example.com, noindex) → tracker → offer
                         example.com: opt-in → thank-you → email funnels
```

## Contents

| Path | What |
|---|---|
| `SKILL.md` | Architecture choice, domain plan, per-page briefs, path test, rules (no cloaking, disclosures) |
| `references/page-types.md` | What each page type must contain |
| `references/tracking.md` | Event names, UTM/click-ID passthrough, Votrix tracking, optional affiliate tracker |
| `templates/go.html` | Go/redirect page: noindex, same for every visitor, forwards query string, tracks `go_redirect` |
| `templates/funnel.md` | Funnel plan |

## Install

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-funnel-pages
npx skills add votrixai/votrix-marketing-skills --skill website-builder
npx skills add votrixai/votrix-marketing-skills --skill votrix-cli
```
