#!/usr/bin/env bash
# Zip the site folder the way a deploy would and fail if it is over 10 MB.
# Usage: deploy-size.sh [site]
set -euo pipefail
dir="${1:-site}"
limit=$((10 * 1024 * 1024))
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
(cd "$dir" && zip -qr "$tmp/site.zip" . -x '.*' -x '*/.*')
size=$(wc -c < "$tmp/site.zip" | tr -d ' ')
printf 'zip size: %.2f MB (limit 10 MB)\n' "$(echo "$size / 1048576" | bc -l)"
if [ "$size" -gt "$limit" ]; then
  echo "Too big. Largest files (publish media with 'votrix tools files publish' and use the URL):"
  find "$dir" -type f -not -path '*/.*' -exec du -k {} + | sort -rn | head -15
  exit 1
fi
