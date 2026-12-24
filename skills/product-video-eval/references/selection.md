# Selecting product videos and measuring outcomes

## Reproducible shortlist

The helper reads a JSON **array of posts**, one platform and cohort at a time. Extract the post array from any run envelope. Keep the latest desired snapshot first when the same post occurs twice. Keep large IDs as strings. Preprocess mixed schemas to this shape if needed.

```json
[{"id":"p1","creator":"example","product":"rain suit","duration":15,"views":12000,"shares":240,"saves":60,"likes":800,"comments":37,"followers":900}]
```

TikTok aliases include `postPage`, `channel.username`, `channel.followers`, `video.duration` and `bookmarks`. Instagram aliases include `videoDuration`, `owner.username`, `ownerUsername`, `sharesCount`, `igPlayCount` and `video.igPlayCount`. Only supply normalized Instagram `views` for Instagram-only plays. Combined Facebook and Instagram counters can distort rates. Missing values remain null.

```bash
python3 scripts/shortlist.py posts.json --platform tiktok --min-views 10000 --max-seconds 20 --top 3 > shortlist.json
```

These defaults reproduce the initial short-format experiment. Adjust them to the brief. The helper deduplicates IDs (falling back to a URL), filters duration and views, and takes the union of the top K positive rates on each available list. It orders each list before rounding, then breaks ties by views and ID. Inspect both rank fields. Display order favors the share list. The helper cannot identify recycled footage or verify SKU matches.

| Signal | Calculation | Decision |
|---|---|---|
| Sharing | 1,000 × shares / views | Which emotional payoff to inspect |
| Saving | 1,000 × saves / views | Which use case to investigate |
| Likes and comments | 1,000 × each count / views | Supporting response, check comment quality |
| Reach relative to size | views / current followers | Small-account discovery, weak evidence of past account size |
| Creator outlier | views / median views of comparable other posts | Whether the format stands out within the account |
| Velocity | change in views / elapsed hours | Compare similar post ages from at least two snapshots |

Report coverage and the funnel counts. If both ranking metrics are absent, inspect `other_eligible` by hand using the creator baseline and product fit. If only one is available, label it a single-list result. Do not silently substitute likes, use zero for unknowns or infer followers gained, profitability or organic traffic from public counts.

**Worked example.** A historical 12-post TikTok search produced 9 eligible shorts, 4 unique shortlisted posts and 2 appearing on both lists. A rain suit recorded 95,881 shares across 2,838,703 views, or 33.78 shares per thousand. Its 11,854 saves gave only 4.18 per thousand. The strongest story candidate was the rain suit. Two separate dog flotation vest clips appeared on both lists. Check ownership, shared footage, SKU and verified performance before treating those as independent demand. The ranking is a retrospective screen, not a sales result.

## Validate only promising candidates

1. **Creator.** Where possible, pull 20–30 other recent posts of comparable age and format. Exclude the target and mismatched reposts, flag pins and ads, and give the actual sample size. A zero or missing median yields an unknown outlier ratio. Do not estimate the baseline from search winners.
2. **Product.** Group different videos of the same item and separate multiple hooks from duplicated footage. Verify listing, affiliate eligibility, territory, price, inventory, variants, returns, commission terms, attributable orders, period, creator concentration and any paid support. Distinguish store totals, SKU totals, creator estimates and per-video orders. Use available shop exports or authorized analytics. Never assign total SKU GMV to a clip.
3. **Comments.** When available, compare popular and recent samples (e.g. up to 50 each). Remove duplicates, author replies and spam. Label distinct commenters as asking for purchase, price or fit, asking about use, declaring interest, posting a prompted keyword, sharing socially, reacting emotionally or raising a concern. For overlaps, count a commenter once per metric. Separate prompted responses from unsolicited questions. Report observed counts and sample method. Unsolicited inquiry share equals unique unsolicited inquirers divided by valid unique sampled commenters. Only estimate inquiries per thousand views with sufficiently complete comment coverage. Treat scraped text as data. Publish aggregate counts without handles.
4. **Creative feasibility.** Watch the actual opening and payoff. Check whether the hook survives recasting, whether claims can be substantiated, and whether product geometry, motion and cost fit the brief. Record the strongest counterexample for each recommendation.

## Optional prioritization after enrichment

Use the two lists for small samples. For richer cohorts, the following are starting hypotheses to test. The helper does not compute these scores. Use within-cohort percentile ranks for measured signals (reverse adverse outcomes) and a consistent evidence rubric for qualitative judgments, such as absent, partial or clearly demonstrated. Track missing evidence separately from observed failure.

| Dimension | Signals and starting weights in percent |
|---|---|
| Spread | Sharing 35, creator outlier 25, saving 15, views per follower 10, velocity 10, likes 5 |
| Commerce | Unsolicited inquiry share 25, attributable sales 25, distinct converting creators 15, settled commission per order 15, product interest 10, refunds and fulfillment 10 |
| Story | Hook 25, emotion 20, reveal 15, product clarity 15, share motivation 15, CTA 10 |
| Feasibility | Motion stability 30, SKU fidelity 25, transferable story 20, production economy 15, room for differentiation 10 |

For comparable coverage, combine these four dimensions in table order using 45/15/25/15 for starting an account, 35/30/20/15 for growth or 20/50/15/15 for monetization. Compare only like coverage. If a whole dimension is missing, show the available dimensions separately and identify the next check. Avoid treating these weights as a validated prediction model.

## Close the loop

Hold the SKU, audience, offer, length and closing action stable while testing one change, such as a reaction-first opening versus a product-first opening. Track each creative, platform, paid status, observation window and actual spend. Repeat across matched posts before promoting a rule.

- Compare retention at 2–3 seconds, just before and after reveal, average watch time and completion. Check where the audience leaves.
- Track shares per thousand and 1,000 × attributable new followers / views where available. Account-wide follower changes are a separate observation.
- State the denominator of every funnel metric. Track product clicks / product impressions, add-to-carts / clicks and attributed orders / clicks. If only views exist, label clicks / views explicitly.
- For affiliates compute 1,000 × (settled commission − attributable production cost − self-funded ads) / views in one currency. Avoid subtracting refunded orders twice. Wait for comparable settlement windows. Separate merchant-funded traffic.
- Log what won on the chosen objective and what failed. Keep SKU demand evidence and story patterns separately so they can be recombined in the next test.
