#!/usr/bin/env bash
set -euo pipefail

# Inspect a rendered scroll-story video:
# 1. Print ffprobe metadata (duration, width, height, framerate)
# 2. Render a 4x2 contact sheet across the clip
# 3. Export first and last frames
# 4. Detect scene-cut timestamps (scene score > 0.3)
#
# Usage: bash scripts/qa-video.sh <input.mp4> <output-prefix>

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <input.mp4> <output-prefix>" >&2
  exit 2
fi

VIDEO="$1"
PREFIX="$2"

if [ ! -f "$VIDEO" ]; then
  echo "Error: video file not found: $VIDEO" >&2
  exit 1
fi

mkdir -p "$(dirname "$PREFIX")"

echo "==> Probing video metadata..."
ffprobe -v error \
  -show_entries format=duration,size,bit_rate:stream=codec_name,profile,width,height,pix_fmt,r_frame_rate,avg_frame_rate,nb_frames,color_range,color_space,color_transfer,color_primaries \
  -of json "$VIDEO" | tee "${PREFIX}-probe.json"

DURATION=$(ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1:nokey=1 "$VIDEO")

echo "==> Generating 4x2 contact sheet (${PREFIX}-sheet.png)..."
ffmpeg -y -v error -i "$VIDEO" \
  -vf "fps=8/${DURATION},scale=480:-1,tile=4x2" \
  -frames:v 1 "${PREFIX}-sheet.png"

echo "==> Extracting first and last frames..."
ffmpeg -y -v error -i "$VIDEO" -frames:v 1 "${PREFIX}-start.png"
ffmpeg -y -v error -sseof -0.1 -i "$VIDEO" -frames:v 1 "${PREFIX}-end.png"

echo "==> Detecting scene cuts (threshold > 0.3)..."
ffmpeg -i "$VIDEO" -vf "select='gt(scene,0.3)',showinfo" -f null - 2>&1 \
  | rg "pts_time" > "${PREFIX}-cuts.txt" || true

CUT_COUNT=$(wc -l < "${PREFIX}-cuts.txt" | tr -d ' ')
echo "Done."
echo "  Probe:         ${PREFIX}-probe.json"
echo "  Contact sheet: ${PREFIX}-sheet.png"
echo "  First frame:   ${PREFIX}-start.png"
echo "  Last frame:    ${PREFIX}-end.png"
echo "  Detected cuts: ${CUT_COUNT} (${PREFIX}-cuts.txt)"
