import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { existsSync, readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { runInNewContext } from 'node:vm';

function pngSize(path) {
  const head = readFileSync(path).subarray(0, 24);
  assert.equal(head.subarray(1, 4).toString(), 'PNG', `${path}: not a PNG`);
  return { width: head.readUInt32BE(16), height: head.readUInt32BE(20) };
}

const localizedPages = [
  ['index.html', 'https://zakaa-ai.net/en/', 'https://zakaa-ai.net/'],
  ['ar/ai-software.html', 'https://zakaa-ai.net/ai-software', 'https://zakaa-ai.net/ar/ai-software'],
  ['ar/academy.html', 'https://zakaa-ai.net/academy', 'https://zakaa-ai.net/ar/academy'],
  ['ar/erp360.html', 'https://zakaa-ai.net/erp360', 'https://zakaa-ai.net/ar/erp360'],
];

test('Arabic landing and priority pages are crawlable localized documents', async () => {
  for (const [file, englishUrl, arabicUrl] of localizedPages) {
    const html = await readFile(new URL(`../${file}`, import.meta.url), 'utf8');
    assert.match(html, /<html lang="ar" dir="rtl"/, file);
    assert.match(html, new RegExp(`<link rel="canonical" href="${arabicUrl.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}">`), file);
    assert.ok(html.includes(`<link rel="alternate" hreflang="en" href="${englishUrl}">`), file);
    assert.ok(html.includes(`<link rel="alternate" hreflang="ar" href="${arabicUrl}">`), file);
    assert.match(html, /<h1\b[^>]*>[\s\S]*[\u0600-\u06FF][\s\S]*<\/h1>/, file);
    assert.match(html, /<meta name="description"[^>]+content="[^"]+">/, file);

    const jsonLd = html.match(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/);
    assert.ok(jsonLd, `${file}: JSON-LD missing`);
    const schema = JSON.parse(jsonLd[1]);
    assert.ok(schema['@graph'].some(item => item['@id'] === 'https://zakaa-ai.net/#organization'), file);
  }
});

test('sitemap lists localized priority pages and reciprocal language alternates', async () => {
  const sitemap = await readFile(new URL('../sitemap.xml', import.meta.url), 'utf8');
  for (const [, englishUrl, arabicUrl] of localizedPages) {
    assert.ok(sitemap.includes(`<loc>${englishUrl}</loc>`), englishUrl);
    assert.ok(sitemap.includes(`<loc>${arabicUrl}</loc>`), arabicUrl);
    assert.ok(sitemap.includes(`hreflang="en" href="${englishUrl}"`), englishUrl);
    assert.ok(sitemap.includes(`hreflang="ar" href="${arabicUrl}"`), arabicUrl);
  }
});

test('priority English pages link to their matching Arabic page', async () => {
  for (const [file, , arabicUrl] of localizedPages.slice(1)) {
    const html = await readFile(new URL(`../${file.replace(/^ar\//, '')}`, import.meta.url), 'utf8');
    assert.ok(html.includes(`<link rel="alternate" hreflang="ar" href="${arabicUrl}">`), file);
    assert.ok(html.includes(`href="${new URL(arabicUrl).pathname}" lang="ar" hreflang="ar"`), file);
  }
});

test('English homepage links back to the Arabic homepage', async () => {
  const html = await readFile(new URL('../en/index.html', import.meta.url), 'utf8');
  assert.match(html, /<html lang="en" dir="ltr"/);
  assert.ok(html.includes('<link rel="alternate" hreflang="ar" href="https://zakaa-ai.net/">'));
  assert.ok(html.includes('href="/" lang="ar" hreflang="ar"'));
});

test('homepage priority links keep their selected language', async () => {
  for (const [file, expectedPaths] of [
    ['index.html', ['/ar/ai-software', '/ar/erp360', '/ar/academy']],
    ['en/index.html', ['/ai-software', '/erp360', '/academy']],
  ]) {
    const html = await readFile(new URL(`../${file}`, import.meta.url), 'utf8');
    const anchors = [...html.matchAll(/<a\b([^>]*)>/g)].map(([, attrs]) => attrs.match(/\bhref="([^"]+)"/)?.[1]);
    for (const path of expectedPaths) assert.ok(anchors.includes(path), `${file}: ${path}`);
  }

  const script = await readFile(new URL('../assets/site.js', import.meta.url), 'utf8');
  assert.match(script, /querySelectorAll\('\.brand, \.navlinks a'\)/);
  assert.match(script, /querySelectorAll\('\.nav-cta'\)/);
});

test('all navigation links follow language across paired routes', async () => {
  const source = await readFile(new URL('../assets/site.js', import.meta.url), 'utf8');
  const run = selectedLanguage => {
    const makeElement = (href = '', className = '') => {
      let value = href;
      return {
        get href() { return value; },
        set href(next) { value = next; },
        getAttribute(name) { return name === 'href' ? value : null; },
        setAttribute(name, next) { if (name === 'href') value = next; },
        classList: {
          contains(name) { return className.split(' ').includes(name); },
          remove() {},
          toggle() { return false; },
        },
        addEventListener() {},
      };
    };
    const brand = makeElement('/');
    const home = makeElement('/');
    const academy = makeElement('/academy');
    const erp = makeElement('/erp360?view=inventory#details');
    const arabicAi = makeElement('/ar/ai-software');
    const language = makeElement('/ar/academy', 'lang');
    const cta = makeElement('/#contact');
    const anchors = [brand, home, academy, erp, arabicAi, language, cta];
    const menu = makeElement();
    const links = makeElement();
    const year = makeElement();
    const elements = { 'menu-toggle': menu, navlinks: links, 'lang-toggle': makeElement(), year };
    const document = {
      documentElement: { lang: 'en', dir: 'ltr', dataset: {} },
      body: { dataset: { titleEn: 'Title', titleAr: 'Title', descriptionEn: '', descriptionAr: '' } },
      getElementById(id) { return elements[id]; },
      querySelectorAll(selector) {
        if (selector === 'a[href]') return anchors;
        if (selector === '.brand, .navlinks a') return [brand, home];
        if (selector === '.nav-cta') return [cta];
        return [];
      },
      querySelector() { return null; },
      addEventListener() {},
    };
    const localStorage = {
      getItem(key) { return key === 'zakaa-lang' ? selectedLanguage : null; },
      setItem() {},
    };
    runInNewContext(source, { document, localStorage, window: { ZAKAA_RESTORED_COPY: {} } });
    return { brand, home, academy, erp, arabicAi, language, cta };
  };

  const arabic = run('ar');
  assert.equal(arabic.academy.href, '/ar/academy');
  assert.equal(arabic.erp.href, '/ar/erp360?view=inventory#details');
  assert.equal(arabic.arabicAi.href, '/ar/ai-software');
  assert.equal(arabic.language.href, '/ar/academy');
  assert.equal(arabic.brand.href, '/');
  assert.equal(arabic.home.href, '/');
  assert.equal(arabic.cta.href, '/#contact');

  const english = run('en');
  assert.equal(english.academy.href, '/academy');
  assert.equal(english.erp.href, '/erp360?view=inventory#details');
  assert.equal(english.arabicAi.href, '/ai-software');
  assert.equal(english.language.href, '/ar/academy');
  assert.equal(english.brand.href, '/en/');
  assert.equal(english.home.href, '/en/');
  assert.equal(english.cta.href, '/en/#contact');
});

test('Arabic priority pages share navigation and persist the selected theme', async () => {
  for (const file of ['ar/ai-software.html', 'ar/academy.html', 'ar/erp360.html']) {
    const html = await readFile(new URL(`../${file}`, import.meta.url), 'utf8');
    const header = html.match(/<header\b[\s\S]*?<\/header>/)?.[0];
    assert.ok(header, `${file}: header missing`);
    for (const href of ['/', '/ar/about', '/ar/services', '/ar/products', '/ar/pricing', '/ar/academy']) {
      assert.ok(header.includes(`href="${href}"`), `${file}: navigation link ${href} missing`);
    }
    assert.match(header, /id="theme-toggle"/, `${file}: theme control missing`);
    assert.match(html, /<meta name="color-scheme" content="dark light">/, `${file}: color-scheme missing`);
    assert.match(html, /src="\/assets\/theme-toggle\.js" defer/, `${file}: theme persistence missing`);
    assert.match(html, /localStorage\.setItem\("zakaa-lang","ar"\)/, `${file}: Arabic language preference missing`);
  }
});

test('English priority pages return to the English homepage', async () => {
  for (const file of ['ai-software.html', 'academy.html', 'erp360.html']) {
    const html = await readFile(new URL(`../${file}`, import.meta.url), 'utf8');
    const header = html.match(/<header\b[\s\S]*?<\/header>/)?.[0];
    assert.ok(header, `${file}: header missing`);
    assert.ok(header.includes('href="/en/"'), `${file}: English home link missing`);
    assert.ok(header.includes('href="/en/#contact"'), `${file}: English contact link missing`);
  }
});

// ---- site-wide findability checks (robots, identity graph, social cards, sitemap, llms.txt)

const ROOT = new URL('../', import.meta.url);

async function pagePaths() {
  const { readdirSync, statSync } = await import('node:fs');
  const { join, relative, sep } = await import('node:path');
  const { fileURLToPath } = await import('node:url');
  const pagesDir = fileURLToPath(new URL('../src/site/pages', import.meta.url));
  const walk = dir => readdirSync(dir).sort().flatMap(entry => {
    const full = join(dir, entry);
    return statSync(full).isDirectory() ? walk(full) : entry.endsWith('.html') ? [full] : [];
  });
  return walk(pagesDir).map(file => relative(pagesDir, file).split(sep).join('/'));
}

function urlFor(page) {
  if (page === 'index.html') return 'https://zakaa-ai.net/';
  if (page === 'en/index.html') return 'https://zakaa-ai.net/en/';
  return `https://zakaa-ai.net/${page.replace(/\.html$/, '')}`;
}

async function readPage(page) {
  return readFile(new URL(page, ROOT), 'utf8');
}

function ldBlocks(html) {
  return [...html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)].map(m => JSON.parse(m[1]));
}

test('robots.txt allows the search engines and AI crawlers and points at the sitemap', async () => {
  const robots = await readFile(new URL('../robots.txt', import.meta.url), 'utf8');
  for (const agent of ['Googlebot', 'Bingbot', 'Applebot', 'GPTBot', 'ClaudeBot', 'PerplexityBot', 'Google-Extended']) {
    assert.match(robots, new RegExp(`^User-agent: ${agent}$`, 'm'), `robots.txt: ${agent} missing`);
  }
  assert.match(robots, /^User-agent: \*$/m);
  assert.match(robots, /^Sitemap: https:\/\/zakaa-ai\.net\/sitemap\.xml$/m);
  assert.doesNotMatch(robots, /^Disallow: \/\S/m, 'robots.txt blocks a path');
});

test('every page carries the same founders, address and name variants from one source', async () => {
  const site = JSON.parse(await readFile(new URL('../src/site/site.json', import.meta.url), 'utf8'));
  const { organization } = site.schema;
  assert.equal(organization.founder.length, 3, 'site.json: expected three founders');
  assert.equal(organization.foundingDate, '2026-11', 'site.json: founding year and month');
  assert.deepEqual(organization.legalName, ['ذكاء تك للحلول البرمجية', 'ZakaaTech Software Solutions'], 'site.json: legal name in both scripts');
  assert.ok(!organization.alternateName.includes('Zaka2'), 'site.json: alternateName still carries Zaka2');
  for (const page of await pagePaths()) {
    const html = await readPage(page);
    const nodes = ldBlocks(html).map(block => block['@graph'] || [block]).flat();
    const org = nodes.find(node => node['@id'] === 'https://zakaa-ai.net/#organization');
    assert.deepEqual(org, organization, `${page}: Organization node drifted from src/site/site.json`);
  }
});

// A Product Offer that no longer matches the price printed on the same page is
// how the Liqaa event price sat at 9,900 in the structured data while the page
// said 400. Compare every non-zero Offer price with the page's own visible text.
function visibleNumbers(html) {
  const digits = '٠١٢٣٤٥٦٧٨٩';
  const text = html
    .replace(/<script[\s\S]*?<\/script>/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/[٠-٩]/g, (d) => String(digits.indexOf(d)))
    .replace(/[\u066C,]/g, '');
  return new Set([...text.matchAll(/\d+/g)].map((m) => m[0]));
}

test('every Product Offer price is a price the page itself shows', async () => {
  let checked = 0;
  for (const page of await pagePaths()) {
    const html = await readPage(page);
    const products = ldBlocks(html)
      .map((block) => block['@graph'] || [block])
      .flat()
      .filter((node) => node['@type'] === 'Product');
    if (!products.length) continue;
    const numbers = visibleNumbers(html);
    for (const product of products) {
      for (const offer of product.offers || []) {
        const price = String(offer.price);
        if (price === '0') continue;
        assert.ok(
          numbers.has(price),
          `${page}: ${product.name} offer "${offer.name}" is ${price} but the page never prints that price`,
        );
        checked += 1;
      }
    }
  }
  assert.ok(checked >= 8, `expected to check the product offers, only checked ${checked}`);
});

test('every page carries one Organization and one WebSite identity', async () => {
  const orgSameAs = [
    'https://www.youtube.com/@ZAKAA-AI-Net',
    'https://www.tiktok.com/@zakaa.tech',
  ];
  for (const page of await pagePaths()) {
    const html = await readPage(page);
    const lang = html.match(/<html lang="([a-z]{2})"/)[1];
    const nodes = ldBlocks(html).map(block => block['@graph'] || [block]).flat();
    const orgs = nodes.filter(node => node['@type'] === 'Organization' && node['@id'] === 'https://zakaa-ai.net/#organization');
    assert.equal(orgs.length, 1, `${page}: expected one #organization node, found ${orgs.length}`);
    for (const link of orgSameAs) assert.ok(orgs[0].sameAs.includes(link), `${page}: Organization sameAs missing ${link}`);
    assert.ok(orgs[0].logo, `${page}: Organization logo missing`);

    const sites = nodes.filter(node => node['@type'] === 'WebSite' && node['@id'] === 'https://zakaa-ai.net/#website');
    assert.equal(sites.length, 1, `${page}: expected one #website node, found ${sites.length}`);

    const webPages = nodes.filter(node => node['@type'] === 'WebPage');
    assert.equal(webPages.length, 1, `${page}: expected one WebPage node`);
    assert.deepEqual(webPages[0].publisher, { '@id': 'https://zakaa-ai.net/#organization' }, page);
    assert.deepEqual(webPages[0].isPartOf, { '@id': 'https://zakaa-ai.net/#website' }, page);
    assert.equal(webPages[0].inLanguage, lang, `${page}: WebPage inLanguage`);
  }
});

test('every page has a title, a unique description and a 1200x630 social card', async () => {
  const seenTitles = new Map();
  const seenDescriptions = new Map();
  for (const page of await pagePaths()) {
    const html = await readPage(page);
    const title = html.match(/<title>([\s\S]*?)<\/title>/)?.[1].trim();
    assert.ok(title, `${page}: title missing`);
    assert.ok(title.length <= 70, `${page}: title is ${title.length} characters`);
    const description = html.match(/<meta name="description"[^>]*content="([^"]+)"/)?.[1];
    assert.ok(description, `${page}: description missing`);
    assert.ok(description.length >= 70 && description.length <= 165, `${page}: description is ${description.length} characters`);

    assert.ok(!seenTitles.has(title), `${page}: title repeats ${seenTitles.get(title)}`);
    seenTitles.set(title, page);
    assert.ok(!seenDescriptions.has(description), `${page}: description repeats ${seenDescriptions.get(description)}`);
    seenDescriptions.set(description, page);

    for (const [tag, attr] of [['og:image', 'property'], ['twitter:image', 'name']]) {
      const value = html.match(new RegExp(`<meta ${attr}="${tag}" content="([^"]+)"`))?.[1];
      assert.ok(value, `${page}: ${tag} missing`);
      const cardUrl = new URL(value);
      assert.equal(cardUrl.origin, 'https://zakaa-ai.net', `${page}: ${tag} host`);
      const cardFile = fileURLToPath(new URL(`..${cardUrl.pathname}`, import.meta.url));
      assert.ok(existsSync(cardFile), `${page}: ${tag} points at a missing file ${cardUrl.pathname}`);
      assert.deepEqual(pngSize(cardFile), { width: 1200, height: 630 }, `${page}: ${tag} file is not 1200x630`);
    }
    assert.match(html, /<meta property="og:image:width" content="1200">/, page);
    assert.match(html, /<meta property="og:image:height" content="630">/, page);
    assert.match(html, /<meta name="twitter:card" content="summary_large_image">/, page);
    assert.match(html, /<meta property="og:title" content="[^"]+">/, page);
    assert.match(html, /<meta property="og:description" content="[^"]+">/, page);
  }
});

test('the sitemap lists exactly the built pages', async () => {
  const sitemap = await readFile(new URL('../sitemap.xml', import.meta.url), 'utf8');
  const listed = [...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map(m => m[1]).sort();
  // a page that asks not to be indexed does not belong in the sitemap
  const built = [];
  for (const page of await pagePaths()) {
    const html = await readPage(page);
    if (/<meta name="robots" content="noindex/.test(html)) continue;
    built.push(urlFor(page));
  }
  built.sort();
  assert.deepEqual(listed, built);
  for (const block of sitemap.match(/<url>[\s\S]*?<\/url>/g)) {
    const loc = block.match(/<loc>(.*?)<\/loc>/)[1];
    const alternates = [...block.matchAll(/hreflang="([\w-]+)" href="(.*?)"/g)].map(m => m[2]);
    assert.ok(alternates.includes(loc), `${loc}: no self alternate`);
    assert.match(block, /<lastmod>\d{4}-\d{2}-\d{2}<\/lastmod>/, loc);
  }
});

test('llms.txt describes the company, the products and the Arabic pages', async () => {
  const llms = await readFile(new URL('../llms.txt', import.meta.url), 'utf8');
  assert.match(llms, /^# /m);
  assert.match(llms, /^> /m);
  for (const url of [
    'https://zakaa-ai.net/erp360',
    'https://zakaa-ai.net/worktracker',
    'https://zakaa-ai.net/yourspace',
    'https://zakaa-ai.net/gathering',
    'https://zakaa-ai.net/pricing',
    'https://zakaa-ai.net/ar/erp360',
    'https://zakaa-ai.net/ar/pricing',
  ]) {
    assert.ok(llms.includes(url), `llms.txt: ${url} missing`);
  }
  assert.match(llms, /## بالعربي/);
  assert.match(llms, /[\u0600-\u06FF]{10,}/);
});

test('llms.txt names the three founders and the market-experience line in both languages', async () => {
  const llms = await readFile(new URL('../llms.txt', import.meta.url), 'utf8');
  for (const name of ['Ahmed El-Mostakawy', 'Ahmed Zalt', 'Mohamed Ziada']) {
    assert.ok(llms.includes(name), `llms.txt: founder ${name} missing`);
  }
  for (const name of ['أحمد المستكاوي', 'أحمد زلط', 'محمد زيادة']) {
    assert.ok(llms.includes(name), `llms.txt: Arabic founder name ${name} missing`);
  }
  assert.match(llms, /founded in 2026/, 'llms.txt: English founding year missing');
  assert.match(llms, /تأسست عام 2026/, 'llms.txt: Arabic founding year missing');
  assert.match(llms, /founders have worked in the Egyptian market since 2010/, 'llms.txt: the 2010 market line is not attributed to the founders');
  assert.match(llms, /المؤسسون يعملون في السوق المصري منذ 2010/, 'llms.txt: the Arabic 2010 market line is not attributed to the founders');
  assert.ok(!llms.includes('Zaka2'), 'llms.txt: still carries the Zaka2 alias');
});

// ---- search engine ownership files

// BingSiteAuth.xml is the key for the account that owns zakaa-ai.net in Bing
// Webmaster Tools. It was already wrong once: the file in the repository, and
// the one the site served, belonged to an older account, so verifying the new
// one would have failed. Its exact bytes are pinned here, which means changing
// it has to be a deliberate edit made together with the account it belongs to.
const BING_SHA256 = 'a3bfe881f960b5ca5765dc6710d4fedd9818e0bdafb9ee3a60e41c3df5aebbf4';
const BING_TEXT = '<?xml version="1.0"?>\n<users>\n\t<user>AF065B2206FB0FF7C08AC76A502BD7E0</user>\n</users>';

test('BingSiteAuth.xml is exactly the file Bing Webmaster Tools issued', async () => {
  const { createHash } = await import('node:crypto');
  const bytes = await readFile(new URL('../BingSiteAuth.xml', import.meta.url));
  assert.equal(createHash('sha256').update(bytes).digest('hex'), BING_SHA256);
  assert.equal(bytes.toString('utf8'), BING_TEXT);
  assert.equal(bytes.length, 85, 'the file changed size');
  assert.notEqual(bytes[0], 0xef, 'the file starts with a byte order mark');
  assert.ok(!bytes.toString('utf8').endsWith('\n'), 'the file gained a trailing newline');
});

test('the Google verification file is the token for its own filename', async () => {
  const text = await readFile(new URL('../googleb1ff1a6eb8d3e7af.html', import.meta.url), 'utf8');
  assert.equal(text.trim(), 'google-site-verification: googleb1ff1a6eb8d3e7af.html');
});

// The site serves these files straight from the repository, so after a deploy
// they must match byte for byte. It cannot run on every build: the live site is
// one deploy behind on every pull request, and this suite has to pass offline.
// Run it after a deploy with `npm run test:live`.
test('the deployed verification files match the repository', { skip: process.env.CHECK_LIVE_VERIFICATION !== '1' }, async () => {
  for (const file of ['BingSiteAuth.xml', 'googleb1ff1a6eb8d3e7af.html']) {
    const local = await readFile(new URL(`../${file}`, import.meta.url));
    const response = await fetch(`https://zakaa-ai.net/${file}`);
    assert.equal(response.status, 200, `${file}: the site returned ${response.status}`);
    const live = Buffer.from(await response.arrayBuffer());
    assert.ok(live.equals(local), `${file}: the site serves different bytes from the repository`);
  }
});
