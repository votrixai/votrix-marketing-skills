#!/usr/bin/env python3
"""Review aggregate audience reports and optional coded comment samples per post."""
import argparse
import json
import math
from pathlib import Path


def number(value):
    if isinstance(value, bool):
        return None
    try:
        n = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if math.isfinite(n) and n >= 0 else None


def audience_targets(specs):
    targets = {}
    for spec in specs:
        key, _, thresholds = spec.partition("=")
        low, sep, high = thresholds.partition(":")
        minimum = number(low)
        preferred = number(high) if sep else None
        if (not key or not key.isidentifier() or key in targets or minimum is None
                or minimum > 100 or (sep and (preferred is None or not minimum <= preferred <= 100))):
            raise ValueError("Use unique --audience KEY=MIN[:PREFERRED] with 0 <= MIN <= PREFERRED <= 100.")
        targets[key] = {"minimum": minimum, "preferred": preferred}
    return targets


def audience_fit(row, targets):
    # One observation supplies all thresholds. Never pool follower and viewer shares.
    observations = row.get("audience")
    if observations is None:
        observations = []
    if not isinstance(observations, list):
        raise ValueError("Expected audience to be an array of aggregate observations.")
    scopes = ("post_viewers", "account_viewers", "followers")
    evidence = []
    for obs in observations:
        if not isinstance(obs, dict):
            raise ValueError("Invalid audience observation.")
        scope, method = obs.get("scope"), obs.get("method")
        if scope not in scopes or method not in ("first_party", "estimate"):
            continue
        if not all(isinstance(obs.get(k), str) and obs[k].strip() for k in ("source", "as_of")):
            continue
        raw = obs.get("percent")
        if not isinstance(raw, dict):
            continue
        values = {k: number(v) for k, v in raw.items()}
        if any(v is not None and (values[k] is None or values[k] > 100) for k, v in raw.items()):
            raise ValueError("Audience percentages must be 0–100 or null.")
        if not any(values.get(k) is not None for k in targets):
            continue
        missing = [k for k in targets if values.get(k) is None]
        below = [k for k, t in targets.items() if k not in missing and values[k] < t["minimum"]]
        goals = [k for k, t in targets.items() if t["preferred"] is not None]
        if below:
            tier = "below_minimum"
        elif missing:
            tier = "unknown"
        elif goals and all(values[k] >= targets[k]["preferred"] for k in goals):
            tier = "preferred"
        else:
            tier = "meets_minimum"
        evidence.append({"scope": scope, "method": method, "source": obs["source"],
                         "as_of": obs["as_of"], "percent": values, "tier": tier,
                         "missing": missing, "below": below})
    # Prefer the most relevant population, then first-party data. Supply newest first.
    evidence.sort(key=lambda e: (scopes.index(e["scope"]), e["method"] != "first_party"))
    if not evidence:
        return {"tier": "unknown", "basis": "unavailable", "evidence": []}
    lead = evidence[0]
    direct = lead["scope"] == "post_viewers" and lead["method"] == "first_party"
    return {"tier": lead["tier"], "basis": "post_report" if direct else "proxy",
            "evidence": evidence}


INTENTS = ("inquiry", "use", "interest", "purchase_claim", "prompted", "next_episode",
           "aspiration", "appearance", "social", "concern", "other")


def comment_summary(sample):
    if not isinstance(sample, list):
        raise ValueError("comment_sample must be an array.")
    people = {}
    excluded = 0
    for row in sample:
        if not isinstance(row, dict):
            raise ValueError("Expected an object per coded comment.")
        if row.get("exclude") in ("creator", "spam", "duplicate"):
            excluded += 1
            continue
        person, tags = row.get("person"), row.get("tags")
        if (row.get("exclude") or not isinstance(person, str) or not person.strip()
                or not isinstance(tags, list) or not tags or any(t not in INTENTS for t in tags)):
            raise ValueError("Supply a private person key and valid intent tags or an exclusion reason.")
        if "prompted" in tags and "inquiry" in tags:
            raise ValueError("Code a prompted comment separately from an unsolicited inquiry.")
        people.setdefault(person.strip(), set()).update(tags)
    counts = {tag: sum(tag in tags for tags in people.values()) for tag in INTENTS}
    shares = {tag: round(100 * count / len(people), 2) if people else None
              for tag, count in counts.items()}
    return {"sample_rows": len(sample), "excluded_rows": excluded, "unique_people": len(people),
            "unique_by_tag": counts, "percent_by_tag": shares,
            "inquiry_percent": shares["inquiry"]}


def review(posts, targets):
    if not isinstance(posts, list):
        raise ValueError("Expected a JSON array of posts.")
    results = {}
    for post in posts:
        if not isinstance(post, dict) or not str(post.get("id") or "").strip():
            raise ValueError("Every post needs an id.")
        key = str(post["id"]).strip()
        if key in results:
            raise ValueError("Deduplicate posts by id before analysis.")
        result = {}
        if targets:
            result["audience_fit"] = audience_fit(post, targets)
        if "comment_sample" in post:
            result["comment_summary"] = comment_summary(post["comment_sample"])
        results[key] = result
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("posts", type=Path)
    parser.add_argument("--audience", action="append", default=[], metavar="KEY=MIN[:PREFERRED]")
    args = parser.parse_args()
    try:
        targets = audience_targets(args.audience)
        posts = json.loads(args.posts.read_text(encoding="utf-8-sig"))
        results = review(posts, targets)
        if not targets and not any(results.values()):
            raise ValueError("Supply --audience or include a coded comment_sample.")
        print(json.dumps({"targets": targets, "posts": results}, ensure_ascii=False,
                         indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
