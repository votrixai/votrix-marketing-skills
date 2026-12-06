#!/usr/bin/env python3
"""Meta Ad Library research with the Votrix `facebook-ads` scraper.

  input SOURCES.csv [--limit 50] [--active] [--period last7d] [--details]
      Build the scraper input JSON from research/sources.csv (type,value,country,note)
      and print it. Page rows use the page URL; keyword rows become Ad Library search URLs.

  table RAW_DIR --out ads.csv [--weights FILE]
      Read every raw/<YYYY-MM-DD>/meta/ folder, group versions of one ad (collation_id),
      score each ad and mark its status against the previous sweep:
      new | running | stopped | missing.

  download ads.csv --out DIR [--top 15]
      Download the video (or image) of the top-scored ads before their URLs expire.

Standard library only.
"""

import argparse
import csv
import json
import math
import sys
import urllib.parse
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

DEFAULT_WEIGHTS = {"days_running": 0.6, "versions": 0.4, "days_cap": 90, "versions_cap": 20, "min_days": 7}

COLUMNS = [
    "score", "status", "proven", "page_name", "ad_archive_id", "collation_id", "start", "end",
    "days_running", "active", "versions", "platforms", "countries", "format", "cta", "title", "body",
    "link_url", "link_domain", "video_url", "image_url", "ad_library_url", "first_seen", "last_seen",
]


# ---------- input ----------

def cmd_input(a):
    urls, page_countries = [], set()
    with open(a.sources, newline="") as f:
        for row in csv.DictReader(f):
            kind = (row.get("type") or "").strip().lower()
            value = (row.get("value") or "").strip()
            country = (row.get("country") or "ALL").strip().upper() or "ALL"
            if not value or kind.startswith("#"):
                continue
            if kind == "page":
                urls.append({"url": value})
                page_countries.add(country)
            elif kind == "keyword":
                q = urllib.parse.urlencode({
                    "active_status": "active" if a.active else "all", "ad_type": "all",
                    "country": country, "q": value, "search_type": "keyword_unordered", "media_type": "all",
                })
                urls.append({"url": "https://www.facebook.com/ads/library/?" + q})
            else:
                sys.exit(f"sources: unknown type {kind!r} (use page or keyword)")
    if not urls:
        sys.exit("sources: no rows")
    if len(page_countries) > 1:
        print(f"warning: page rows use several countries {sorted(page_countries)}; "
              "the scraper takes one country for all pages, using the first. Split into separate runs.", file=sys.stderr)
    out = {
        "urls": urls,
        "count": len(urls) * a.limit,
        "limitPerSource": a.limit,
        "scrapePageAds.activeStatus": "active" if a.active else "all",
        "scrapePageAds.countryCode": sorted(page_countries)[0] if page_countries else "ALL",
        "scrapePageAds.sortBy": "impressions_desc",
    }
    if a.period:
        out["scrapePageAds.period"] = a.period
    if a.details:
        out["scrapeAdDetails"] = True
    ceiling = len(urls) * (a.limit + 30) * 0.113 + 0.0075
    print(json.dumps(out, indent=2))
    print(f"{len(urls)} sources, up to {len(urls) * a.limit} ads; quote ceiling ≈ {ceiling:.1f} credits", file=sys.stderr)


# ---------- table ----------

def load_items(folder: Path):
    items = []
    for p in sorted(folder.rglob("*")):
        if p.suffix not in (".json", ".jsonl") or not p.is_file():
            continue
        text = p.read_text(errors="replace").strip()
        if not text:
            continue
        try:
            data = json.loads(text)
            chunks = [data]
        except json.JSONDecodeError:
            chunks = [json.loads(line) for line in text.splitlines() if line.strip().startswith("{")]
        for d in chunks:
            if isinstance(d, list):
                items += [x for x in d if isinstance(x, dict)]
            elif isinstance(d, dict):
                for key in ("items", "results", "data", "rows"):
                    if isinstance(d.get(key), list):
                        items += [x for x in d[key] if isinstance(x, dict)]
                        break
                else:
                    if "ad_archive_id" in d:
                        items.append(d)
    return [x for x in items if x.get("ad_archive_id")]


def to_date(v):
    if v in (None, "", 0):
        return None
    try:
        n = float(v)
        if n > 1e12:
            n /= 1000
        return datetime.fromtimestamp(n, tz=timezone.utc).date()
    except (TypeError, ValueError):
        try:
            return date.fromisoformat(str(v)[:10])
        except ValueError:
            return None


def text_of(v):
    if isinstance(v, dict):
        markup = v.get("markup") if isinstance(v.get("markup"), dict) else {}
        v = v.get("text") or markup.get("__html") or ""
    return " ".join(str(v or "").split())


def first(seq, *keys):
    for x in seq or []:
        if isinstance(x, dict):
            for k in keys:
                if x.get(k):
                    return x[k]
    return ""


def flatten(item, snap_date):
    s = item.get("snapshot") or {}
    cards = s.get("cards") or []
    start, end = to_date(item.get("start_date")), to_date(item.get("end_date"))
    active = bool(item.get("is_active"))
    stop = snap_date if active or not end else min(end, snap_date)
    days = (stop - start).days if start else ""
    link = s.get("link_url") or first(cards, "link_url") or ""
    domain = urllib.parse.urlparse(link).netloc.lower().removeprefix("www.") if link else ""
    return {
        "page_name": item.get("page_name") or s.get("page_name") or "",
        "ad_archive_id": str(item.get("ad_archive_id")),
        "collation_id": str(item.get("collation_id") or item.get("ad_archive_id")),
        "start": start.isoformat() if start else "",
        "end": end.isoformat() if end else "",
        "days_running": days,
        "active": active,
        "versions": int(item.get("collation_count") or 1),
        "platforms": ",".join(item.get("publisher_platform") or []),
        "countries": ",".join(str(c) for c in (item.get("targeted_or_reached_countries") or [])),
        "format": s.get("display_format") or "",
        "cta": s.get("cta_text") or "",
        "title": text_of(s.get("title")) or text_of(first(cards, "title")),
        "body": (text_of(s.get("body")) or text_of(first(cards, "body")))[:500],
        "link_url": link,
        "link_domain": domain,
        "video_url": first(s.get("videos"), "video_hd_url", "video_sd_url") or first(cards, "video_hd_url", "video_sd_url"),
        "image_url": first(s.get("images"), "original_image_url", "resized_image_url")
        or first(cards, "original_image_url", "resized_image_url")
        or first(s.get("videos"), "video_preview_image_url"),
        "ad_library_url": item.get("ad_library_url") or f"https://www.facebook.com/ads/library/?id={item.get('ad_archive_id')}",
    }


def group(items, snap_date):
    """One row per collation_id: the most versions, the earliest start."""
    rows = {}
    for it in items:
        r = flatten(it, snap_date)
        cur = rows.get(r["collation_id"])
        if cur is None:
            rows[r["collation_id"]] = r
            continue
        cur["versions"] = max(cur["versions"], r["versions"])
        cur["active"] = cur["active"] or r["active"]
        if r["start"] and (not cur["start"] or r["start"] < cur["start"]):
            cur["start"], cur["days_running"] = r["start"], r["days_running"]
        for k in ("video_url", "image_url", "link_url", "link_domain", "body", "title"):
            cur[k] = cur[k] or r[k]
    return rows


def load_weights(path):
    w = dict(DEFAULT_WEIGHTS)
    if path and Path(path).is_file():
        w.update((json.loads(Path(path).read_text()).get("weights") or {}))
    return w


def score(r, w):
    days = r["days_running"] if isinstance(r["days_running"], int) else 0
    d = min(days, w["days_cap"]) / w["days_cap"]
    v = min(math.log(max(r["versions"], 1)) / math.log(w["versions_cap"]), 1.0)
    return round(w["days_running"] * d + w["versions"] * v, 3)


def find_weights(raw: Path):
    for folder in [raw, *raw.parents]:
        p = folder / "research-weights.json"
        if p.is_file():
            return p
    return None


def cmd_table(a):
    raw = Path(a.raw)
    sweeps = []
    for d in sorted(raw.iterdir()) if raw.is_dir() else []:
        try:
            day = date.fromisoformat(d.name)
        except ValueError:
            continue
        folder = d / "meta" if (d / "meta").is_dir() else None
        if folder:
            items = load_items(folder)
            if items:
                sweeps.append((day, group(items, day)))
    if not sweeps:
        sys.exit(f"no raw/<YYYY-MM-DD>/meta/ folder with scraper output under {raw}")

    first_seen, last_seen = {}, {}
    for day, rows in sweeps:
        for cid in rows:
            first_seen.setdefault(cid, day)
            last_seen[cid] = day

    w = load_weights(a.weights or find_weights(raw))
    today, latest = sweeps[-1]
    previous = sweeps[-2][1] if len(sweeps) > 1 else {}
    out = []
    for cid, r in latest.items():
        if not r["active"]:
            r["status"] = "stopped"
        elif cid not in previous and first_seen[cid] == today:
            r["status"] = "new"
        else:
            r["status"] = "running"
        out.append(r)
    for cid, r in previous.items():
        if cid not in latest:
            r = dict(r, status="missing")
            out.append(r)
    for r in out:
        r["first_seen"], r["last_seen"] = first_seen[r["collation_id"]].isoformat(), last_seen[r["collation_id"]].isoformat()
        r["proven"] = r["active"] and isinstance(r["days_running"], int) and r["days_running"] >= w["min_days"] and r["status"] != "missing"
        r["score"] = score(r, w)
    out.sort(key=lambda r: (r["status"] == "missing", -r["score"]))

    with open(a.out, "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=COLUMNS, extrasaction="ignore")
        wr.writeheader()
        wr.writerows(out)

    counts = {}
    for r in out:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    pages = len({r["page_name"] for r in out})
    print(f"{len(out)} ads from {pages} pages, sweep {today} vs {sweeps[-2][0] if previous else 'none'}: "
          + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + f" → {a.out}")
    domains = {}
    for r in out:
        if r["link_domain"] and r["proven"]:
            domains[r["link_domain"]] = domains.get(r["link_domain"], 0) + 1
    if domains:
        top = sorted(domains.items(), key=lambda x: -x[1])[:10]
        print("landing domains of proven ads: " + ", ".join(f"{d} ({n})" for d, n in top))


# ---------- download ----------

def cmd_download(a):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    with open(a.csv, newline="") as f:
        rows = [r for r in csv.DictReader(f) if r.get("status") != "missing"]
    rows.sort(key=lambda r: -float(r.get("score") or 0))
    done = 0
    for r in rows:
        if done >= a.top:
            break
        url, ext = (r.get("video_url"), ".mp4") if r.get("video_url") else (r.get("image_url"), ".jpg")
        if not url:
            continue
        dest = out / f"{r['ad_archive_id']}{ext}"
        if dest.exists():
            done += 1
            continue
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=60) as resp, open(dest, "wb") as fh:
                fh.write(resp.read())
            print(f"saved {dest} ({r['page_name']}, {r['days_running']} d, {r['versions']} versions)")
            done += 1
        except Exception as e:  # expired links are common: re-sweep to refresh them
            print(f"failed {r['ad_archive_id']}: {e} (URL may have expired; re-sweep)", file=sys.stderr)
    print(f"{done} files in {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("input")
    p.add_argument("sources")
    p.add_argument("--limit", type=int, default=50)
    p.add_argument("--active", action="store_true")
    p.add_argument("--period", choices=["last24h", "last7d", "last14d", "last30d"])
    p.add_argument("--details", action="store_true", help="scrape ad details (EU reach); slower")
    p = sub.add_parser("table")
    p.add_argument("raw", help="the research/raw folder")
    p.add_argument("--out", required=True)
    p.add_argument("--weights")
    p = sub.add_parser("download")
    p.add_argument("csv")
    p.add_argument("--out", required=True)
    p.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    {"input": cmd_input, "table": cmd_table, "download": cmd_download}[a.cmd](a)


if __name__ == "__main__":
    main()
