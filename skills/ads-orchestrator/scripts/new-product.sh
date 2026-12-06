#!/usr/bin/env bash
# Create a product folder in an ads workspace, following references/workspace-layout.md.
# Usage: new-product.sh <ads-workspace> <product-slug>
# Never overwrites an existing file.
set -euo pipefail
ws="${1:?ads workspace path}"
slug="${2:?product slug, e.g. nitric-boost}"
case "$slug" in *[!a-z0-9-]*|"") echo "product slug: lowercase letters, digits and hyphens only" >&2; exit 2;; esac

here="$(cd "$(dirname "$0")/.." && pwd)"
tpl="$here/templates"
wb_tpl="$(cd "$here/../website-builder/templates" 2>/dev/null && pwd || true)"

put() { [ -e "$2" ] || { cp "$1" "$2"; echo "created $2"; }; }

mkdir -p "$ws/workspace"
if [ -n "$wb_tpl" ]; then
  put "$wb_tpl/business.md" "$ws/workspace/business.md"
  put "$wb_tpl/log.md" "$ws/workspace/log.md"
else
  echo "website-builder skill not found next to this one: create workspace/business.md and log.md from it" >&2
fi
put "$tpl/learnings.md" "$ws/learnings.md"
put "$tpl/research-weights.json" "$ws/research-weights.json"
put "$tpl/gitignore" "$ws/.gitignore"
put "$tpl/AGENTS.md" "$ws/AGENTS.md"
put "$tpl/CLAUDE.md" "$ws/CLAUDE.md"

p="$ws/$slug"
mkdir -p "$p"/assets/{inbox,product,brand} "$p"/research/raw "$p"/funnel/pages "$p"/sites "$p"/creatives "$p"/kpi/raw "$p"/email
put "$tpl/brief.md" "$p/brief.md"
put "$tpl/state.json" "$p/state.json"
put "$tpl/hypotheses.csv" "$p/hypotheses.csv"
put "$tpl/learnings.md" "$p/learnings.md"
put "$tpl/sources.csv" "$p/research/sources.csv"
[ -e "$p/assets/assets.md" ] || { printf '# Assets\n\n| Name | Public URL | Source | Used on |\n|---|---|---|---|\n' > "$p/assets/assets.md"; echo "created $p/assets/assets.md"; }
[ -e "$p/creatives/index.md" ] || { printf '# Creatives\n\n| File | Angle | Hook | Headline | Primary text | Final URL |\n|---|---|---|---|---|---|\n' > "$p/creatives/index.md"; echo "created $p/creatives/index.md"; }
fp="$here/../ads-funnel-pages/templates/funnel.md"
[ -f "$fp" ] && put "$fp" "$p/funnel/funnel.md"
echo "ready: $p"
