#!/bin/bash
# measure.sh <path> <width> <height> [country]
set -u
cd /workspace/zakaa
python3 _devserver.py 8765 > /tmp/dev.log 2>&1 &
SRV=$!
sleep 2
page=$1; w=$2; h=$3; country=${4:-}
url="http://127.0.0.1:8765${page}?measure=1"
[ -n "$country" ] && url="${url}&country=${country}"
google-chrome --headless=new --disable-gpu --no-sandbox --disable-dev-shm-usage \
  --hide-scrollbars --force-device-scale-factor=1 --virtual-time-budget=5000 \
  --window-size="${w},${h}" --dump-dom "$url" 2>/dev/null \
  | python3 -c "import sys,re; t=sys.stdin.read(); m=re.search(r'<pre id=\"measure\">(.*?)</pre>', t, re.S); print(m.group(1) if m else 'NO MEASURE')"
kill $SRV 2>/dev/null
wait $SRV 2>/dev/null
exit 0
