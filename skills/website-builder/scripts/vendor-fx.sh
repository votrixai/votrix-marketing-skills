#!/usr/bin/env bash
# Download GSAP, ScrollTrigger and Lenis into the site so it loads no CDN.
# Usage: vendor-fx.sh [site/vendor]
set -euo pipefail
dest="${1:-site/vendor}"
mkdir -p "$dest"
base="https://cdn.jsdelivr.net/npm"
for f in "gsap@3/dist/gsap.min.js" "gsap@3/dist/ScrollTrigger.min.js" "lenis@1/dist/lenis.min.js"; do
  name="$(basename "$f")"
  curl -fsSL "$base/$f" -o "$dest/$name"
  echo "$dest/$name"
done
