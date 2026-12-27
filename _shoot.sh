#!/bin/bash
# shoot.sh <outdir> <path> <width> <height> [country] [suffix]
set -e
OUT=$1; shift
PAGE=$1; shift
W=$1; shift
H=$1; shift
COUNTRY=${1:-}; shift || true
SUFFIX=${1:-}; shift || true
mkdir -p "$OUT"
URL="http://127.0.0.1:8765${PAGE}"
if [ -n "$COUNTRY" ]; then URL="${URL}?country=${COUNTRY}"; fi
NAME=$(echo "${PAGE}" | tr '/' '_' | sed 's/^_//; s/_$//')
[ -z "$NAME" ] && NAME=root
FILE="${OUT}/${NAME}-${W}${SUFFIX}.png"
google-chrome --headless=new --disable-gpu --no-sandbox --disable-dev-shm-usage \
  --hide-scrollbars --force-device-scale-factor=1 \
  --virtual-time-budget=4000 \
  --window-size="${W},${H}" --screenshot="$FILE" "$URL" >/dev/null 2>&1
echo "$FILE"
