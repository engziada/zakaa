import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync, existsSync } from 'node:fs';

const read = path => readFileSync(new URL('../' + path, import.meta.url), 'utf8');
const products = ['erp360', 'gathering', 'yourspace', 'worktracker', 'trabeza', 'autostop', 'loqma', 'dalili'];

for (const prefix of ['', 'ar/']) {
  const home = read(prefix ? 'index.html' : 'en/index.html');
  const language = prefix ? 'Arabic' : 'English';
  test(language + ' product previews match the videos on their detail pages', () => {
    const catalog = read(prefix + 'products.html');
    const cards = home.match(/<article class="strip-card"[^>]*>.*?<\/article>/gs);
    assert.equal(cards.length, products.length);
    for (const name of products) {
      const href = 'href="/' + prefix + name + '"';
      const card = cards.find(html => html.includes(href));
      assert.ok(card && catalog.includes(href), name);
      const page = read(prefix + name + '.html');
      const id = card.match(/data-youtube="([^"]+)"/)?.[1];
      const clip = card.match(/data-clip="([^"]+)"/)?.[1];
      if (id) assert.ok(page.includes('data-video-id="' + id + '"'), name);
      else {
        assert.ok(clip && existsSync(new URL('..' + clip, import.meta.url)), name);
        assert.ok(page.includes('src="' + clip + '"'), name);
      }
    }
  });
  test(language + ' advisory services precede the methodology', () => {
    const page = read(prefix + 'services.html');
    for (const name of ['crisis', 'continuity', 'workflows']) {
      const pos = page.indexOf('data-request="' + name + '"');
      assert.ok(pos > 0 && pos < page.indexOf('id="methodology"'));
    }
  });
}
