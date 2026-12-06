# Workspace Layout

One **ads workspace** per operator or brand. Inside it, one folder per product or offer holds that product's whole ads effort: research, funnel pages, creatives, data. Every `ads-*` skill and `website-builder` uses these paths.

```text
<ads-workspace>/
  AGENTS.md, CLAUDE.md        session rules for the agent (from templates/; CLAUDE.md imports AGENTS.md)
  .agents/skills/, .claude/skills/   the installed skills
  workspace/                  shared memory: business.md, log.md (rules in website-builder → Shared Memory)
  learnings.md                patterns that hold across products
  research-weights.json       how research scores angles; a product may override it
  .gitignore                  from templates/gitignore
  .env                        secrets for site env vars; never committed

  <product>/                  one product or offer, lowercase-hyphenated (e.g. nitric-boost)
    brief.md                  the offer: what, where bought, price or payout, traffic sources, target CPA
    state.json                progress, flow sessions, budget and spend, decisions
    learnings.md              what this product's tests proved
    hypotheses.csv            every angle tested, its prediction and verdict, set before launch
    assets/
      inbox/                  what the user handed over, untouched
      product/                cleaned product photos
      brand/                  logo, fonts, brand files
      assets.md               every published file: name, public URL, source, used on
    research/
      sources.csv             competitor pages and keywords to sweep
      raw/<YYYY-MM-DD>/       scraper, flow and funnel-walk outputs as returned (meta/, organic/, funnels/, media/)
      ads.csv                 one row per competitor ad, scored, status since the last sweep
      angle-map.md            hook clusters across advertisers
      funnels.md              how competitor funnels are built
      angles.md               the angles to test
    funnel/
      funnel.md               pages, hosts, indexing, CTA targets, events
      pages/<page>.md         one brief per page
    sites/
      <host>/                 one website-builder project per host (en.example.com, go.example.com, example.com)
        memory.md  work/  design/  site/
    creatives/
      <angle-id>/             brief.md and the files made for that angle
      index.md                file, angle, hook, headline, primary text, final URL
    kpi/
      raw/<YYYY-MM-DD>/       ad exports, tracking and sales data as pulled
      <YYYY-MM-DD>.md         the review and its decisions
      changes.md              every change made in the ad account: was, now, why, who approved
    email/
      <funnel>.md             one sequence per email funnel
    _archive/
      <date>-<step>/          rejected or reset work, kept out of the way
```

Start a product with `scripts/new-product.sh <ads-workspace> <product>`; it creates the folders and the files from templates, and the workspace files if they are missing.

## Rules

- **Find the workspace by walking up.** From wherever you work (a product, a site), the nearest folder above that contains `workspace/` is the ads workspace; the nearest folder that contains `state.json` is the product.
- **One product, one folder.** Nothing about one product is written in another product's folder. Facts that hold for every product go in `workspace/business.md`; product facts (claims, proof, price) go in the product's `brief.md`.
- **The user's own folder counts as the inbox.** If they put their files in `materials/` or any other folder, use it in place of `assets/inbox/`; don't create an empty inbox next to it.
- **`assets/inbox/` is read-only.** Edits and crops go to `assets/product/` or `assets/brand/`, so the originals are always there.
- **Media is referenced, not copied.** Pages, ads and emails use the public URL from `assets/assets.md`; large files (video, renders, `raw/`) stay out of git.
- **Dated raw data.** Everything pulled from a scraper, a flow, an ad account or tracking is saved as returned under `raw/<date>/` before it is analysed, so any analysis can be run again.
- **IDs carry through.** Angle `A03` → creative `A03-v2` → `utm_content=A03-v2` → the ad's ID in `state.json`.
- **Brand sharing one domain across products** (`example.com/product-a`): put `sites/` at the workspace level instead, and keep only `funnel/pages/` briefs in each product.
