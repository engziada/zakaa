#!/bin/bash
# Batch screenshots: each argument is page|width|height|country|suffix
set -u
cd /workspace/zakaa
python3 _devserver.py 8765 > /tmp/dev.log 2>&1 &
SRV=$!
sleep 2
OUT=/downloads/shots
mkdir -p "$OUT"
for spec in "$@"; do
  IFS='|' read -r page w h country suffix <<< "$spec"
  url="http://127.0.0.1:8765${page}"
  [ -n "${country:-}" ] && url="${url}?country=${country}"
  name=$(echo "$page" | sed 's|^/||; s|/$||; s|/|_|g')
  [ -z "$name" ] && name=root
  file="${OUT}/${name}-${w}${suffix:-}.png"
  google-chrome --headless --disable-gpu --no-sandbox --disable-dev-shm-usage \
    --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=6000 \
    --window-size="${w},${h}" --screenshot="$file" "$url" >/dev/null 2>&1
  python3 -c "import struct;d=open('$file','rb').read(24);print('$file', struct.unpack('>II', d[16:24]))"
done
kill $SRV 2>/dev/null
wait $SRV 2>/dev/null
exit 0
