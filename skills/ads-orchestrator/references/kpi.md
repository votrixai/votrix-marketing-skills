# Step 5 — KPI Analysis

## Data

- Ad platform: spend, impressions, clicks, platform-reported conversions per ad. For Meta, pull it through the connected account (below); if none is connected, ask for a CSV export from Ads Manager.
- Pages: `votrix tools site track events|funnel` per site (see `ads-funnel-pages` → `references/tracking.md`).
- Sales: the checkout, affiliate network or tracker report (conversions, revenue, refunds).
- Map everything to angle and creative through `utm_content` and the IDs in `<product>/state.json`.

## Metrics

| Metric | Formula |
|---|---|
| CTR | clicks ÷ impressions |
| CPC | spend ÷ clicks |
| CPM | spend ÷ impressions × 1000 |
| Presell CTR | `presell_cta_click` visitors ÷ presell `visit` visitors |
| CVR | conversions ÷ landing visitors (state which step) |
| CPA / CAC | spend ÷ conversions (new customers for CAC) |
| AOV | revenue ÷ orders |
| ROAS | revenue ÷ spend |
| LTV | AOV × purchases per customer over the period × gross margin (or payout for affiliate offers) |
| Break-even CPA | margin per sale (or payout) |

Compute with a script over the CSVs, not by hand; keep it in `<product>/kpi/` for reuse.

## Decision rules (set the numbers with the user before launch)

- **Kill** an ad when spend reaches ~2–3× the target CPA with no conversion, or its CPA stays above break-even after enough conversions to judge.
- **Keep testing** while spend is below that threshold.
- **Scale** an ad or ad set whose CPA is below target over several days; raise budget in steps (≈ 20–30% at a time) or duplicate into a new ad set, and watch CPA after each step.
- **Diagnose by stage**: low CTR → hook/creative; high CTR but low presell CTR → presell headline or angle mismatch; good presell CTR but low CVR → offer, price or landing page.
- Treat small samples as signals, not verdicts; say how many conversions a number rests on.

Write `<product>/kpi/<date>.md`: the table per angle and creative, what you decided and why, what goes back to research, creatives or pages.

## Meta Ads Account

Connect once per workspace: `votrix tools integrations link metaads`. The user signs in to Facebook and picks the ad accounts. Then `votrix tools integrations search "<what you need>" --toolkit metaads` finds the action, `execute <ACTION> --get-schema` shows its inputs, and `execute <ACTION> --data '{…}'` runs it. Insights (`METAADS_GET_INSIGHTS`) give spend, impressions, clicks and conversions per campaign, ad set or ad; save what you pull to `kpi/raw/<date>/`.

The connection can change real ads and real spend. Work by these rules.

**Do without asking, then report:**
- Read anything: accounts, campaigns, ad sets, ads, creatives, insights, pixels.
- Pause an ad that meets a kill rule the user agreed with you and that is written in `state.json` (`decisions`) with its numbers. No agreed rule, no automatic pause.

**Ask first, one line each: what changes, from what to what, and why:**
- Create a campaign, ad set, ad, creative or audience.
- Raise a budget or a bid, or move budget between ad sets.
- Change targeting, placements, schedule, optimisation goal or the destination URL.
- Turn an ad back on, duplicate one, or delete anything.
- Anything outside the budget approved in `state.json`.

New campaigns, ad sets and ads are created paused; they go live only when the user says so.

**After every change**, append one line to `<product>/kpi/changes.md`: date, object ID and name, what it was, what it is now, why, and who approved it ("rule: <name>" or "user"). It is the undo list: to roll back, set each field back to its "was" value.

If a write fails or returns something unexpected, stop, read the object again to see its real state, and tell the user. Never retry a create blindly: it can make duplicates.

For a recurring review, ask the user how often; schedule it with their own scheduler (cron, CI, or their agent's scheduling) rather than assuming one exists.
