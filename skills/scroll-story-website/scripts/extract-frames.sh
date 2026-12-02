#!/usr/bin/env bash
set -euo pipefail

# Extract dual-device WebP frame sequences for the scroll-story player.
# Defaults are tuned for 15-30s videos (configurable via flags):
#   Desktop: 20 fps, 1600px wide, quality 68
#   Mobile:  16 fps, 9:16 portrait crop, 750px wide, quality 65
#
# Usage:
#   bash scripts/extract-frames.sh <input.mp4> <output-dir> \
#     [--desktop-fps 20] [--desktop-width 1600] [--desktop-q 68] \
#     [--mobile-fps 16] [--mobile-width 750] [--mobile-q 65] \
#     [--crop-x "(iw-ih*9/16)/2"]

if [ "$#" -lt 2 ]; then
  echo "Usage: $0 <input.mp4> <output-dir> [--desktop-fps N] [--desktop-width N] [--desktop-q N] [--mobile-fps N] [--mobile-width N] [--mobile-q N] [--crop-x EXPR]" >&2
  exit 2
fi

VIDEO="$1"
OUT_DIR="$2"
shift 2

DESKTOP_FPS="20"
DESKTOP_WIDTH="1600"
DESKTOP_Q="68"
MOBILE_FPS="16"
MOBILE_WIDTH="750"
MOBILE_Q="65"
CROP_X="(iw-ih*9/16)/2"

while [ "$#" -gt 0 ]; do
  case "$1" in
    --desktop-fps)   DESKTOP_FPS="$2"; shift 2 ;;
    --desktop-width) DESKTOP_WIDTH="$2"; shift 2 ;;
    --desktop-q)     DESKTOP_Q="$2"; shift 2 ;;
    --mobile-fps)    MOBILE_FPS="$2"; shift 2 ;;
    --mobile-width)  MOBILE_WIDTH="$2"; shift 2 ;;
    --mobile-q)      MOBILE_Q="$2"; shift 2 ;;
    --crop-x)        CROP_X="$2"; shift 2 ;;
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

echo "==> Extracting desktop WebP frames (${DESKTOP_FPS} fps, ${DESKTOP_WIDTH}w, q=${DESKTOP_Q})..."
ffmpeg -y -v error -i "$VIDEO" \
  -vf "fps=${DESKTOP_FPS},scale=${DESKTOP_WIDTH}:-2" \
  -c:v libwebp -quality "$DESKTOP_Q" \
  "${DESKTOP_DIR}/%04d.webp"

echo "==> Extracting mobile WebP frames (${MOBILE_FPS} fps, 9:16 crop x=${CROP_X}, ${MOBILE_WIDTH}w, q=${MOBILE_Q})..."
ffmpeg -y -v error -i "$VIDEO" \
  -vf "fps=${MOBILE_FPS},crop=ih*9/16:ih:${CROP_X}:0,scale=${MOBILE_WIDTH}:-2" \
  -c:v libwebp -quality "$MOBILE_Q" \
  "${MOBILE_DIR}/%04d.webp"

DESKTOP_COUNT=$(find "$DESKTOP_DIR" -maxdepth 1 -name '*.webp' | wc -l | tr -d ' ')
MOBILE_COUNT=$(find "$MOBILE_DIR" -maxdepth 1 -name '*.webp' | wc -l | tr -d ' ')
DESKTOP_SIZE=$(du -sh "$DESKTOP_DIR" | awk '{print $1}')
MOBILE_SIZE=$(du -sh "$MOBILE_DIR" | awk '{print $1}')

echo ""
echo "Extraction summary:"
echo "  Desktop: ${DESKTOP_COUNT} frames @ ${DESKTOP_FPS} fps, ${DESKTOP_SIZE}"
echo "  Mobile:  ${MOBILE_COUNT} frames @ ${MOBILE_FPS} fps, ${MOBILE_SIZE}"
echo ""
echo "Next: publish both folders with Votrix CLI:"
echo "  votrix tools files publish-dir \"${DESKTOP_DIR}\" --name <site>-hero-d"
echo "  votrix tools files publish-dir \"${MOBILE_DIR}\" --name <site>-hero-m"
