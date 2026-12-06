#!/usr/bin/env bash
# Serve the site folder at http://localhost:PORT for checks (never open file://).
# Usage: serve.sh [site] [8080]   (Ctrl-C to stop; run it in the background)
set -euo pipefail
dir="${1:-site}"
port="${2:-8080}"
echo "http://localhost:$port"
exec python3 -m http.server "$port" --directory "$dir"
