# Ads Affiliate Funnel Pages Skill

Builds fast, plain, direct-response affiliate bridge pages (**ad → bridge page → `go.` redirect → tracker / ClickBank HopLink → vendor VSL**) without the brand-site overhead of `website-builder`.

- **V1 article-first:** pure static HTML/CSS (`< 25 KB`), zero animation libraries, zero AI full-page design drafts. Video presells wait for V2 split tests.
- **Two proven DR templates:** `clean-guide.html` (disclosed buying guide, safest for Meta supplements) and `classic-advertorial.html` (editorial story with highlighted subheadline and VSL teaser image).
- **Zero SEO:** ships `<meta name="robots" content="noindex, nofollow">` plus `robots.txt` (`Disallow: /`) on both bridge and `go.` hosts.
- **Automated 6-point mobile QA:** `scripts/qa_bridge.py` checks 390px layout/screenshots, HTML size, banned motion libraries, `tid`/UTM passthrough, legal pages, and search-engine blocking.
- **Zero duplication:** reuses `ads-funnel-pages` (`references/tracking.md` and `templates/go.html`) and `votrix-cli` for deploy and event tracking.

## Install

```bash
npx skills add votrixai/votrix-marketing-skills --skill ads-affiliate-funnel-pages ads-funnel-pages votrix-cli
pip install playwright && python3 -m playwright install chromium   # for scripts/qa_bridge.py
```

## Try

- *"Use ads-affiliate-funnel-pages to build 3 Clean Guide bridge variants and a go redirect hop for ProDentim modeled on wellnook.png, then run qa_bridge.py."*
- *"Build a Classic Advertorial V1 bridge page for The Genius Switch with tid/UTM passthrough and robots.txt + noindex."*
