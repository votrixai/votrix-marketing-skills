#!/usr/bin/env python3
"""Crawl a locally served site and report broken links.

Follows every same-origin <a href> from the start URL, checks every link,
image, script, stylesheet and video source it finds (external ones with a
HEAD/GET), and compares the pages it reached with sitemap.xml.

Usage:
  check-links.py http://localhost:8080 [--external] [--max-pages 300]

Exit code 1 if anything is broken.
"""

import argparse
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urldefrag, urljoin, urlparse

ATTRS = {"a": "href", "link": "href", "img": "src", "script": "src", "source": "src", "video": "src", "iframe": "src"}


class Refs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pages, self.assets = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        name = ATTRS.get(tag)
        value = attrs.get(name) if name else None
        if tag == "img" and attrs.get("srcset"):
            self.assets += [p.strip().split(" ")[0] for p in attrs["srcset"].split(",") if p.strip()]
        if not value:
            return
        if value.startswith(("mailto:", "tel:", "javascript:", "data:", "#")):
            return
        (self.pages if tag == "a" else self.assets).append(value)


def fetch(url, method="GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": "check-links/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read() if method == "GET" else b""
    except urllib.error.HTTPError as e:
        return e.code, "", b""
    except Exception as e:  # network error, timeout
        return str(e), "", b""


def path_of(url):
    p = urlparse(url).path or "/"
    for suffix in ("index.html", ".html"):
        if p.endswith(suffix):
            p = p[: -len(suffix)] or "/"
    return p.rstrip("/") or "/"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("start")
    ap.add_argument("--external", action="store_true", help="also check external links")
    ap.add_argument("--max-pages", type=int, default=300)
    args = ap.parse_args()

    origin = urlparse(args.start).netloc
    queue, seen_pages, checked, broken = [args.start], set(), {}, []

    def check(url, found_on):
        if url not in checked:
            status, _, _ = fetch(url, "HEAD")
            if status in (405, 403) or not isinstance(status, int):
                status, _, _ = fetch(url)
            checked[url] = status
        status = checked[url]
        if not isinstance(status, int) or status >= 400:
            broken.append((status, url, found_on))

    while queue and len(seen_pages) < args.max_pages:
        url = urldefrag(queue.pop(0))[0]
        if url in seen_pages:
            continue
        seen_pages.add(url)
        status, ctype, body = fetch(url)
        checked[url] = status
        if not isinstance(status, int) or status >= 400:
            continue
        if "html" not in ctype:
            continue
        refs = Refs()
        refs.feed(body.decode("utf-8", "replace"))
        for ref in refs.pages:
            target = urldefrag(urljoin(url, ref))[0]
            if urlparse(target).netloc == origin:
                if target not in seen_pages:
                    queue.append(target)
                check(target, url)
            elif args.external:
                check(target, url)
        for ref in refs.assets:
            target = urljoin(url, ref)
            if urlparse(target).netloc == origin or args.external:
                check(target, url)

    html_pages = {path_of(u) for u in seen_pages if isinstance(checked.get(u), int) and checked[u] < 400}

    sitemap_paths = set()
    status, _, body = fetch(urljoin(args.start, "/sitemap.xml"))
    if status == 200:
        try:
            for loc in ET.fromstring(body).iter():
                if loc.tag.endswith("loc") and loc.text:
                    sitemap_paths.add(path_of(loc.text.strip()))
        except ET.ParseError:
            print("sitemap.xml does not parse")
    else:
        print(f"sitemap.xml: {status}")

    print(f"pages crawled: {len(seen_pages)}, urls checked: {len(checked)}")
    for status, url, found_on in sorted(set(broken), key=lambda b: b[1]):
        print(f"BROKEN {status}  {url}  (on {found_on})")
    if sitemap_paths:
        for p in sorted(html_pages - sitemap_paths):
            print(f"NOT IN SITEMAP  {p}")
        for p in sorted(sitemap_paths - html_pages):
            print(f"IN SITEMAP, NOT REACHED  {p}")
    sys.exit(1 if broken else 0)


if __name__ == "__main__":
    main()
