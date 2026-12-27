"""Local preview server for the Zakaa site.

Serves the repository root the way Cloudflare serves it (directory URLs resolve
to index.html, /ar/x -> ar/x.html), and mimics the Worker's currency step: pass
?country=EG and the HTML is returned with data-currency="EGP" on <html>, exactly
as src/currency.js writes it at the edge. With no country, the page is served
untouched, which is the dollars default.

    python3 _devserver.py 8765
"""
import http.server
import os
import socketserver
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))

MEASURE = """<script>
window.addEventListener('load', function () {
  function box(el) {
    if (!el) return null;
    var b = el.getBoundingClientRect();
    return [Math.round(b.left * 10) / 10, Math.round(b.top * 10) / 10, Math.round(b.width * 10) / 10, Math.round(b.height * 10) / 10];
  }
  var out = {
    vw: window.innerWidth,
    vh: window.innerHeight,
    header: box(document.querySelector('.header')),
    nav: box(document.querySelector('.nav')),
    brand: box(document.querySelector('.brand')),
    word: box(document.querySelector('.brand-word')),
    links: box(document.querySelector('.navlinks')),
    actions: box(document.querySelector('.nav-actions')),
    cta: box(document.querySelector('.nav-cta')),
    menu: (function (m) { return m ? getComputedStyle(m).display : null; })(document.querySelector('.menu')),
    wordHeight: (function (w) { return w ? getComputedStyle(w).height : null; })(document.querySelector('.brand-word')),
    headerBg: getComputedStyle(document.querySelector('.header')).backgroundColor,
    shownPrices: (function () {
      var egp = document.querySelector('.c-egp'), usd = document.querySelector('.c-usd');
      function visible(el) { return el ? getComputedStyle(el).display !== 'none' : null; }
      return { egp: visible(egp), usd: visible(usd) };
    })(),
    currency: document.documentElement.getAttribute('data-currency')
  };
  var pre = document.createElement('pre');
  pre.id = 'measure';
  pre.textContent = JSON.stringify(out);
  document.body.appendChild(pre);
});
</script>"""


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def translate_path(self, path):
        parsed = urllib.parse.urlparse(path)
        clean = parsed.path
        candidate = super().translate_path(clean)
        if os.path.isdir(candidate):
            index = os.path.join(candidate, 'index.html')
            if os.path.exists(index):
                return index
        if not os.path.exists(candidate) and os.path.exists(candidate + '.html'):
            return candidate + '.html'
        return candidate

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        query = urllib.parse.parse_qs(parsed.query)
        country = (query.get('country') or [None])[0]
        measure = 'measure' in query
        path = self.translate_path(self.path)
        if not path.endswith('.html') or not os.path.exists(path):
            return super().do_GET()

        with open(path, 'rb') as handle:
            body = handle.read()
        if country is not None:
            currency = 'EGP' if country == 'EG' else 'USD'
            body = body.replace(b'<html ', b'<html data-currency="' + currency.encode() + b'" ', 1)
        if measure:
            body = body.replace(b'</body>', MEASURE.encode() + b'</body>', 1)
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(('127.0.0.1', port), Handler) as httpd:
        print(f'serving {ROOT} on http://127.0.0.1:{port}', flush=True)
        httpd.serve_forever()
