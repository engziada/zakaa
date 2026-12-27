import urllib.request, re
for path in ('/products', '/ar/products'):
    req = urllib.request.Request('https://zakaa-ai.net' + path, headers={'Cache-Control': 'no-cache', 'User-Agent': 'Mozilla/5.0 (verify)'})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode('utf-8', 'replace')
    print('==', path, 'len', len(body))
    print('  html tag:', body[:body.find('>') + 1])
    print('  count data-currency:', body.count('data-currency'))
    for m in re.finditer('data-currency', body):
        print('   ...', body[max(0, m.start() - 60):m.start() + 40].replace('\n', ' '))
