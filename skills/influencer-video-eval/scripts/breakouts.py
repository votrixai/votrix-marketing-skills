#!/usr/bin/env python3
"""Screen chronological creator histories for early breakouts. Output JSON, one platform at a time."""
import argparse
import json
import math
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import median


def count(value):
    if value is None:
        return None
    if isinstance(value, bool) or not str(value).isascii() or not str(value).isdigit():
        raise ValueError("Use nonnegative integer counts or null.")
    return int(value)


def timestamp(value):
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is not None:
            return dt.astimezone(timezone.utc)
    except (ValueError, OverflowError):
        pass
    raise ValueError("Supply a published timestamp with timezone for each post.")


def history(rows, platform):
    if not isinstance(rows, list):
        raise ValueError("Expected a JSON array of posts.")
    groups = defaultdict(list)
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or row.get("platform", platform) != platform:
            raise ValueError("Supply one platform per file, with one object per post.")
        key = str(row.get("id") or "").strip()
        creator = str(row.get("creator") or "").strip().lstrip("@").lower()
        for field in ("creator", "format", "series", "traffic", "window"):
            if row.get(field) is not None and not isinstance(row[field], str):
                raise ValueError(f"Expected a string or null for {field}.")
        if not key or not creator or key in seen:
            raise ValueError("Supply a creator and a unique post id. Deduplicate snapshots first.")
        seen.add(key)
        traffic = row.get("traffic") or "unknown"
        if traffic not in ("organic", "paid", "mixed", "unknown"):
            raise ValueError("Use organic, paid, mixed or unknown for traffic.")
        views = count(row.get("views"))
        item = {"creator": creator, "id": key, "published": timestamp(row.get("published")),
                "views": views, "traffic": traffic, "format": row.get("format") or "unknown",
                "window": row.get("window") or "lifetime", "series": row.get("series")}
        for metric in ("attributed_follows", "shares", "saves"):
            value = count(row.get(metric))
            item[metric + "_per_1k"] = round(value * 1000 / views, 3) if views and value is not None else None
        groups[creator].append(item)
    return groups


def screen(rows, platform, early=20, minimum=3, multiple=10):
    posts = []
    for creator, items in history(rows, platform).items():
        items.sort(key=lambda p: p["published"])
        if len({p["published"] for p in items}) != len(items):
            raise ValueError(f"Ambiguous publication order for {creator}. Resolve timestamp ties first.")
        cohorts = defaultdict(list)
        start = items[0]["published"]
        for index, item in enumerate(items, 1):
            item["visible_index"] = index
            item["days_from_first_visible"] = (item["published"] - start).days
            item["published"] = item["published"].isoformat()
            cohorts[item["traffic"], item["format"], item["window"]].append(item)
        for cohort in cohorts.values():
            previous = []
            for i, item in enumerate(cohort):
                base = median(previous) if previous else None
                views = item["views"]
                ratio = views / base if base and views is not None else None
                within = item["visible_index"] <= early
                if ratio is None or len(previous) < minimum:
                    status = "insufficient_evidence"
                elif ratio >= multiple:
                    status = "early_candidate" if within else "later_outlier"
                else:
                    status = "comparison"
                item.update(prior_n=len(previous), prior_median=base, within_early_window=within,
                            multiple=round(ratio, 3) if ratio is not None else None, screen=status)
                # Follow-up evidence never determines the original baseline or screen.
                if item["series"]:
                    later = [p for p in cohort[i+1:] if p["series"] == item["series"]][:3]
                    item["next_in_series"] = [{"id": p["id"], "views": p["views"]} for p in later]
                if views is not None:
                    previous.append(views)
        posts.extend(items)
    return {"platform": platform, "early": early, "min_prior": minimum, "min_multiple": multiple,
            "early_candidate_ids": [p["id"] for p in posts if p["screen"] == "early_candidate"],
            "posts": posts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("posts", type=Path)
    parser.add_argument("--platform", choices=("tiktok", "instagram"), required=True)
    parser.add_argument("--early", type=int, default=20)
    parser.add_argument("--min-prior", type=int, default=3)
    parser.add_argument("--multiple", type=float, default=10)
    parser.add_argument("--audience", action="append", default=[], metavar="KEY=MIN[:PREFERRED]")
    args = parser.parse_args()
    if min(args.early, args.min_prior) < 1 or not math.isfinite(args.multiple) or args.multiple <= 0:
        parser.error("Thresholds must be positive and finite.")
    try:
        rows = json.loads(args.posts.read_text(encoding="utf-8-sig"))
        result = screen(rows, args.platform, args.early, args.min_prior, args.multiple)
        if args.audience:
            directory = Path(__file__).resolve().parents[2] / "video-audience-analysis" / "scripts"
            if not (directory / "audience.py").is_file():
                raise ValueError("Install video-audience-analysis alongside influencer-video-eval for --audience.")
            sys.path.insert(0, str(directory))
            from audience import audience_targets, review
            result["targets"] = audience_targets(args.audience)
            audience = review(rows, result["targets"])
            for post in result["posts"]:
                post.update(audience[post["id"]])
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
