#!/usr/bin/env python3
"""Shortlist one comparable batch. Reads a local JSON array and prints JSON."""
import argparse
import json
import math
import sys
from pathlib import Path
from urllib.parse import urlsplit


def number(value):
    if isinstance(value, bool):
        return None
    try:
        n = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return n if math.isfinite(n) and n >= 0 else None


def pick(row, *paths):
    for path in paths:
        obj = row
        for key in path.split("."):
            obj = obj.get(key) if isinstance(obj, dict) else None
        if obj is not None and obj != "":
            return obj
    return None


def normalize(row, platform):
    ig = platform == "instagram"
    declared = str(row.get("platform") or platform).lower()
    link = urlsplit(str(pick(row, "postPage", "url") or ""))
    host = link.hostname or ""
    for domain, name in (("instagram.com", "instagram"), ("tiktok.com", "tiktok")):
        if host == domain or host.endswith("." + domain):
            if name != platform:
                raise ValueError("Separate Instagram and TikTok before ranking.")
    if declared != platform:
        raise ValueError("Unexpected platform. Pass one platform per input file.")
    url = link._replace(query="", fragment="").geturl() if link.scheme in ("http", "https") else ""
    post_id = str(pick(row, "id", "shortCode", "code") or url).rstrip("/")
    # Combined Instagram + Facebook plays are not comparable to IG-only plays.
    views = number(pick(row, "igPlayCount", "video.igPlayCount", "views") if ig else row.get("views"))
    followers = number(pick(row, "followers", "channel.followers", "owner.followerCount"))
    item = {
        "id": post_id, "url": url,
        "creator": pick(row, "ownerUsername", "owner.username", "channel.username", "creator"),
        "product": row.get("product"),
        "published": pick(row, "uploadedAtFormatted", "timestamp", "createdAt"),
        "seconds": number(pick(row, "video.duration", "videoDuration", "duration")),
        "views": views, "followers": followers,
        "views_per_follower": round(views / followers, 2) if views and followers else None,
    }
    for metric, fields in {
        "shares": ("shares", "sharesCount", "shareCount"),
        "saves": ("bookmarks", "saves", "savesCount"),
        "likes": ("likes", "likesCount", "likeCount"),
        "comments": ("commentsCount", "commentCount", "comments"),
    }.items():
        count = number(pick(row, *fields))
        if ig and ((metric == "likes" and row.get("isLikeAndViewCountsDisabled"))
                   or (metric == "comments" and row.get("isCommentsDisabled"))):
            count = None
        item[metric] = count
        item[metric + "_per_1k"] = count * 1000 / views if views and count is not None else None
    return item


def audience_tools():
    directory = Path(__file__).resolve().parents[2] / "video-audience-analysis" / "scripts"
    if not (directory / "audience.py").is_file():
        raise ValueError("Install video-audience-analysis alongside product-video-eval for --audience.")
    if str(directory) not in sys.path:
        sys.path.insert(0, str(directory))
    import audience
    return audience


def audience_review(pool, targets):
    # Include even low-volume engagement and missing counters in the audience review.
    groups = {key: [] for key in ("preferred", "meets_minimum", "unknown", "below_minimum")}
    for post in pool:
        groups[post["audience_fit"]["tier"]].append(post)

    def order(post):
        fit = post["audience_fit"]
        return (fit["basis"] != "post_report", post.get("shares_rank", math.inf),
                post.get("saves_rank", math.inf), -post["views"], post["id"])

    return {"targets": targets, "counts": {k: len(v) for k, v in groups.items()},
            "ids": {k: [p["id"] for p in sorted(v, key=order)] for k, v in groups.items()}}


def shortlist(data, platform, minimum, seconds, top, targets=None):
    if not isinstance(data, list) or not all(isinstance(r, dict) for r in data):
        raise ValueError("Expected a JSON array of posts.")
    if targets:
        audience_fit = audience_tools().audience_fit
    seen, pool, excluded = set(), [], []
    for i, row in enumerate(data, 1):
        post = normalize(row, platform)
        key = post["id"]
        if not key:
            reason = "missing_id_or_url"
        elif key in seen:
            reason = "duplicate"
        else:
            seen.add(key)
            if not post["views"] or not post["seconds"]:
                reason = "missing_or_zero_views_or_duration"
            elif post["seconds"] > seconds:
                reason = "longer_format"
            elif post["views"] < minimum:
                reason = "low_views"
            else:
                post["lists"] = []
                if targets:
                    post["audience_fit"] = audience_fit(row, targets)
                pool.append(post)
                continue
        excluded.append({"row": i, "id": key, "reason": reason})

    coverage = {}
    for metric in ("shares", "saves"):
        field = metric + "_per_1k"
        coverage[metric] = sum(p[metric] is not None for p in pool)
        ranked = sorted((p for p in pool if p[metric]),
                        key=lambda p: (-p[field], -p["views"], p["id"]))
        for rank, post in enumerate(ranked[:top], 1):
            post["lists"].append(metric)
            post[metric + "_rank"] = rank
    review = audience_review(pool, targets) if targets else None
    for p in pool:
        for field in list(p):
            if field.endswith("_per_1k") and p[field] is not None:
                p[field] = round(p[field], 2)
    return {
        "platform": platform,
        "filters": {"min_views": minimum, "max_seconds": seconds, "top_per_list": top},
        "counts": {"input": len(data), "eligible": len(pool),
                   "shortlisted": sum(bool(p["lists"]) for p in pool),
                   "both": sum(len(p["lists"]) == 2 for p in pool)},
        "eligible_with_metrics": coverage,
        "shortlist": sorted((p for p in pool if p["lists"]),
                            key=lambda p: (p.get("shares_rank", top + 1), p.get("saves_rank", top + 1))),
        "other_eligible": [p for p in pool if not p["lists"]],
        "excluded": excluded,
        **({"audience_review": review} if review else {}),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("posts", type=Path)
    parser.add_argument("--platform", choices=("tiktok", "instagram"), required=True)
    parser.add_argument("--min-views", type=int, default=10000)
    parser.add_argument("--max-seconds", type=float, default=20)
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--audience", action="append", default=[], metavar="KEY=MIN[:PREFERRED]",
                        help="Review all eligible posts by audience percentage. Repeat for multiple criteria.")
    args = parser.parse_args()
    if args.min_views < 0 or args.top < 1 or not number(args.max_seconds):
        parser.error("Use nonnegative minimum views and positive duration and list size.")
    try:
        data = json.loads(args.posts.read_text(encoding="utf-8-sig"))
        result = shortlist(data, args.platform, args.min_views, args.max_seconds, args.top,
                           audience_tools().audience_targets(args.audience) if args.audience else None)
        print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
