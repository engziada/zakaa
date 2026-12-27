import urllib.request, re, sys

for path in ('/', '/en/', '/products', '/ar/products', '/yourspace', '/ar/yourspace', '/services'):
    req = urllib.request.Request('https://zakaa-ai.net' + path, headers={
        'Cache-Control': 'no-cache', 'Pragma': 'no-cache',
        'User-Agent': 'Mozilla/5.0 (verify)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode('utf-8', 'replace')
        h = {k.lower(): v for k, v in r.headers.items()}
    cur = re.search(r'<html[^>]*data-currency="([A-Z]+)"', body)
    h1 = re.search(r'<h1[^>]*>([^<]*)', body)
    print(f'{path:16} cache={h.get("cf-cache-status")} currency={cur.group(1) if cur else "-"} '
          f'pricing_block={body.count(chr(34) + "pricing" + chr(34))} '
          f'ui_system={body.count("ui-system.css")} h1={h1.group(1)[:48] if h1 else "-"}')
