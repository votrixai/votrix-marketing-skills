#!/usr/bin/env bash
set -euo pipefail

# Extract dual-device WebP frame sequences for the scroll-story player:
#   Desktop: 30 fps, 1920px wide, quality 70 (budget: <= 300 frames, <= 20 MB)
#   Mobile:  24 fps, 9:16 portrait crop, 828px wide, quality 68 (budget: <= 240 frames, <= 6 MB)
#
# Usage:
#   bash scripts/extract-frames.sh <input.mp4> <output-dir> [--crop-x <expr>] [--desktop-q 70] [--mobile-q 68]

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <input.mp4> <output-dir> [--crop-x <ffmpeg-expr>] [--desktop-q 70] [--mobile-q 68]" >&2
  exit 2
fi

VIDEO="$1"
OUT_DIR="$2"
shift 2

CROP_X="(iw-ih*9/16)/2"
DESKTOP_Q="70"
MOBILE_Q="68"

while [ "$#" -gt 0 ]; do
  case "$1" in
    --crop-x)    CROP_X="$2"; shift 2 ;;
    --desktop-q) DESKTOP_Q="$2"; shift 2 ;;
    --mobile-q)  MOBILE_Q="$2"; shift 2 ;;
    *) echo "Unknown flag: $1" >&2; exit 2 ;;
  esac
done

if [ ! -f "$VIDEO" ]; then
  echo "Error: video file not found: $VIDEO" >&2
  exit 1
fi

DESKTOP_DIR="${OUT_DIR}/desktop"
MOBILE_DIR="${OUT_DIR}/mobile"
rm -rf "$DESKTOP_DIR" "$MOBILE_DIR"
mkdir -p "$DESKTOP_DIR" "$MOBILE_DIR"

echo "==> Extracting desktop WebP frames (30 fps, 1920w, q=${DESKTOP_Q})..."
ffmpeg -y -v error -i "$VIDEO" \
  -vf "fps=30,scale=1920:-2" \
  -c:v libwebp -quality "$DESKTOP_Q" \
  "${DESKTOP_DIR}/%04d.webp"

echo "==> Extracting mobile WebP frames (24 fps, 9:16 crop x=${CROP_X}, 828w, q=${MOBILE_Q})..."
ffmpeg -y -v error -i "$VIDEO" \
  -vf "fps=24,crop=ih*9/16:ih:${CROP_X}:0,scale=828:-2" \
  -c:v libwebp -quality "$MOBILE_Q" \
  "${MOBILE_DIR}/%04d.webp"

DESKTOP_COUNT=$(find "$DESKTOP_DIR" -maxdepth 1 -name '*.webp' | wc -l | tr -d ' ')
MOBILE_COUNT=$(find "$MOBILE_DIR" -maxdepth 1 -name '*.webp' | wc -l | tr -d ' ')
DESKTOP_SIZE=$(du -sh "$DESKTOP_DIR" | awk '{print $1}')
MOBILE_SIZE=$(du -sh "$MOBILE_DIR" | awk '{print $1}')

echo ""
echo "Extraction summary:"
echo "  Desktop: ${DESKTOP_COUNT} frames, ${DESKTOP_SIZE} (budget: <= 300 frames, <= 20M)"
echo "  Mobile:  ${MOBILE_COUNT} frames, ${MOBILE_SIZE} (budget: <= 240 frames, <= 6M)"

WARN=0
if [ "$DESKTOP_COUNT" -gt 300 ]; then
  echo "WARNING: Desktop exceeds 300 frames. Trim clip duration rather than lowering fps." >&2
  WARN=1
fi
if [ "$MOBILE_COUNT" -gt 240 ]; then
  echo "WARNING: Mobile exceeds 240 frames. Trim clip duration rather than lowering fps." >&2
  WARN=1
fi

exit "$WARN"
