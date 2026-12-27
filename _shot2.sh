#!/bin/bash
# Screenshot with the server alive for the whole call. Old headless: exact pixel size.
set -u
cd /workspace/zakaa
python3 _devserver.py 8765 > /tmp/dev.log 2>&1 &
SRV=$!
sleep 2
OUT=/downloads/shots
mkdir -p "$OUT"
shoot () {
  local page=$1 w=$2 h=$3 country=$4 suffix=$5
  local url="http://127.0.0.1:8765${page}"
  [ -n "$country" ] && url="${url}?country=${country}"
  local name
  name=$(echo "$page" | sed 's|^/||; s|/$||; s|/|_|g')
  [ -z "$name" ] && name=root
  local file="${OUT}/${name}-${w}${suffix}.png"
  google-chrome --headless --disable-gpu --no-sandbox --disable-dev-shm-usage \
    --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=5000 \
    --window-size="${w},${h}" --screenshot="$file" "$url" >/dev/null 2>&1
  python3 -c "import struct,sys;d=open('$file','rb').read(24);print('$file', struct.unpack('>II', d[16:24]))"
}
shoot "$1" "$2" "$3" "${4:-}" "${5:-}"
kill $SRV 2>/dev/null
wait $SRV 2>/dev/null
exit 0
