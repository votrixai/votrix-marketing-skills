---
name: seo-local
description: Local search for a business with a storefront or service area. Its Google Business Profile, map rankings, reviews and on-site local signals, with a local score that stays comparable over time. Read when the business serves customers in person in a place.
metadata:
  version: "0.1.0"
  updated: "2026-12-07"
---

# Local

## Local use

Reply in the user's language. Read [seo-flow](../seo-flow/SKILL.md) for project state and checkpoints, and [seo-tools](../seo-tools/SKILL.md) before tool use. Install these companions with this skill; the README gives the command. All relative data paths below are inside the active site's SEO folder. Reuse existing approvals and the user's authorized scope.


Answers: does this business get found on Google Maps and in local results, and what holds it back?

This applies only to businesses with a storefront or a service area. For others, say it doesn't apply.

## Data

- **`business_profile`** (name + city, or place_id): exists, claimed, open status, primary and secondary categories, hours, phone, website, photos, attributes, services, booking link.
- **`google_maps`:** results for "<main category> <city>" and similar searches, plus the brand name, **at a stated location**. Use `locations` for the codes.
- **`business_reviews`:** newest reviews, recent volume, and replies to low ratings.
- **Web fetch** of the site's home and contact pages: LocalBusiness structured data, address and phone, city in the title and H1, a map.
- **Web search** for the business on Yelp, Apple Maps, Bing and the industry's own directories.

## Reading it

- **Critical:** no profile, an unclaimed profile, or "temporarily closed" or "permanently closed". Fix these first. The owner can't manage an unclaimed profile.
- If the website or address doesn't match ours, ask the user whether it's their listing before going on.
- **Primary category** is one of the strongest local signals. Compare it with the most common category among the top 10.
- **Reviews:** compare count, rating and recency with the top 3, not with absolute numbers.
- **Map rank depends on where the searcher stands.** One query from one point is a sample, not "the rank". Always state the location. Never use "near me" queries, which only reflect the query's set location.
- **Inconsistent name, address and phone** on other platforms is worth fixing, but weighs little on rankings today.

## Local score (rules v2)

Out of 100, in three groups. Each group bottoms out at 0.

**Profile (40)**

| Issue | Deduction |
|---|---|
| Primary category differs from the most common one in the top 10 | −12 |
| No website | −5 |
| No phone | −5 |
| No hours | −5 |
| No secondary categories | −3 |
| No description | −3 |
| Fewer photos than the top-10 median | −3 |
| No services or menu | −2 |
| No booking link (where booking applies) | −2 |

**Reviews (40)**

| Issue | Deduction |
|---|---|
| Review count below 25% / 25–50% / 50–80% of the top-3 median | −15 / −10 / −5 |
| Rating below 3.8, or more than 0.5 below the top-3 median | −12 |
| Rating below 4.2, or 0.2–0.5 below the top-3 median | −6 |
| No new reviews in 90 days / only 1–2 | −8 / −4 |
| Over half of reviews of 3 stars or less unanswered | −5 |

**Website and other platforms (20)**

| Issue | Deduction |
|---|---|
| No LocalBusiness structured data (or a subtype) | −6 |
| Address or phone on the site missing or different from the profile | −6 |
| No city in the title or H1 of the home or location page | −4 |
| Address or phone on other platforms different from the profile | −3 |
| No map link or embed | −1 |

With a critical issue, give no score: list everything else. 90+ good, 70–89 fair, below 70 needs fixing. Map rankings are reported beside the score and not counted in it.

Show every deduction with the value seen and the benchmark it was compared with. If the rules change, raise the version and mark it on the trend chart.

## Records and handover

- Save the report as `reports/YYYY-MM-DD-local.html` and append the score and the main-query map rank (with its location) to `history.csv`.
- Profile fixes are for the user to make: give exact steps. Website fixes follow the local or approved remote handoff in `seo-flow`.
