#!/usr/bin/env node
/**
 * Build the Zakaa site pages from shared layouts and partials.
 *
 *   node scripts/build_pages.mjs           # write the HTML pages
 *   node scripts/build_pages.mjs --check   # exit 1 if the committed HTML is stale
 *
 * Sources live in src/site/ (ignored by Cloudflare, see .assetsignore):
 *   src/site/site.json          shared strings: brand, nav, footer links, socials
 *   src/site/layouts/*.html     the document skeleton
 *   src/site/partials/*.html    the header + nav and the footer, once each
 *   src/site/pages/...          one file per page: front matter + head + content + tail
 *
 * Output paths mirror src/site/pages, so src/site/pages/ar/about.html is written
 * to ar/about.html. The assets directory in wrangler.jsonc is the repo root and
 * does not change: the built files land exactly where they are today.
 */
import { readFileSync, writeFileSync, readdirSync, statSync, existsSync, mkdirSync } from 'node:fs';
import { join, dirname, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const SITE_DIR = join(ROOT, 'src', 'site');
const PAGES_DIR = join(SITE_DIR, 'pages');

const SEGMENT = /<!--#(head|content|tail)-->/g;

function readText(path) {
  return readFileSync(path, 'utf8').replace(/\r\n/g, '\n');
}

function readTemplate(path) {
  return readText(path).replace(/\n+$/, '');
}

function lookup(ctx, path) {
  return path.split('.').reduce((acc, key) => (acc == null ? acc : acc[key]), ctx);
}

/**
 * Render a template: {{#each key}}...{{/each}} blocks first, then {{scalar}}
 * placeholders in a single pass, so substituted values are never re-parsed.
 */
export function render(template, ctx) {
  const withBlocks = template.replace(
    /\{\{#each ([\w.]+)\}\}([\s\S]*?)\{\{\/each\}\}/g,
    (_, key, body) => {
      const items = lookup(ctx, key);
      if (!Array.isArray(items)) throw new Error(`each: "${key}" is not a list`);
      return items.map((item) => render(body, item)).join('');
    },
  );
  return withBlocks.replace(/\{\{([\w.]+)\}\}/g, (whole, key) => {
    const value = lookup(ctx, key);
    if (value === undefined) throw new Error(`template placeholder "${key}" has no value`);
    return String(value);
  });
}

const ORGANIZATION_ID = 'https://zakaa-ai.net/#organization';
const WEBSITE_ID = 'https://zakaa-ai.net/#website';
const JSONLD_SCRIPT = /(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>)/g;

/**
 * Put the one Organization and WebSite identity from site.json into every
 * page's JSON-LD graph, in front of the page's own WebPage, BreadcrumbList,
 * Product and FAQ nodes. The identity is written once, in site.json, so the
 * 50 pages cannot drift apart on founders, address or name variants.
 */
function injectIdentity(head, site) {
  const { organization, website } = site.schema;
  return head.replace(JSONLD_SCRIPT, (whole, open, body, close) => {
    let data;
    try {
      data = JSON.parse(body);
    } catch {
      return whole;
    }
    if (!Array.isArray(data['@graph'])) return whole;
    const rest = data['@graph'].filter(
      (node) => node['@id'] !== ORGANIZATION_ID && node['@id'] !== WEBSITE_ID,
    );
    data['@graph'] = [organization, website, ...rest];
    return open + JSON.stringify(data) + close;
  });
}

function parsePageFile(file) {
  const raw = readText(file);
  const match = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!match) throw new Error(`${file}: missing --- front matter ---`);
  let front;
  try {
    front = JSON.parse(match[1]);
  } catch (error) {
    throw new Error(`${file}: front matter is not valid JSON (${error.message})`);
  }
  const segments = { head: [], content: [], tail: [] };
  const body = match[2];
  const marks = [...body.matchAll(SEGMENT)];
  if (marks.length !== 3) throw new Error(`${file}: expected 3 segment markers, found ${marks.length}`);
  for (let i = 0; i < 3; i += 1) {
    const start = marks[i].index + marks[i][0].length;
    const end = i + 1 < 3 ? marks[i + 1].index : body.length;
    segments[marks[i][1]] = body.slice(start, end);
  }
  return { front, ...segments };
}

export function loadSite() {
  return JSON.parse(readText(join(SITE_DIR, 'site.json')));
}

function pagePaths(dir = PAGES_DIR) {
  const out = [];
  for (const entry of readdirSync(dir).sort()) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) out.push(...pagePaths(full));
    else if (entry.endsWith('.html')) out.push(full);
  }
  return out;
}

function withBase(base, href) {
  if (!base) return href;
  if (href === '/') return base + '/';
  return base + href;
}

/** Turn one page's front matter into the values the partials need. */
export function buildContext(front, site) {
  const labels = front.labels === 'ar' ? 'ar' : 'en';
  const brand = site.brand;
  const contact = site.contact;
  if (!contact || !contact.whatsapp || !contact.phone) {
    throw new Error('site.json: a "contact" block with whatsapp and phone is required');
  }
  if (site.schema.organization.telephone !== contact.phone) {
    throw new Error(
      `site.json: schema telephone ${site.schema.organization.telephone} and contact phone ${contact.phone} disagree`,
    );
  }
  const base = front.base ?? '';
  const overrides = front.overrides || {};

  const navLinks = site.nav.map((item) => ({
    key: item.key,
    href: overrides[item.key] ?? (item.key === 'home' ? front.home : withBase(base, item.href)),
    en: item.en,
    ar: item.ar,
    label: item[labels],
    active: '',
  }));

  const footerKeys = front.footerLinks || site.footer.defaultLinks;
  const footerLinks = footerKeys.map((key) => {
    const item = site.footer.links[key];
    if (!item) throw new Error(`unknown footer link key "${key}"`);
    return {
      key,
      href: overrides[key] ?? withBase(base, item.href),
      en: item.en,
      ar: item.ar,
      label: item[labels],
    };
  });

  return {
    lang: front.lang,
    dir: front.dir,
    theme: front.theme,
    bodyAttrs: front.bodyAttrs || '',
    brand,
    brandLabel: `${brand} home`,
    // The wordmark crop: the Arabic ink on the Arabic pages, the Latin one on
    // the English pages, both white ink on transparent.
    // Keyed on the page's own language, not on the header labels: the Arabic
    // home page carries English header strings but is an Arabic page.
    wordmark:
      front.lang === 'ar'
        ? { src: '/assets/brand-word-ar.png', width: 634, height: 390 }
        : { src: '/assets/brand-word-en.png', width: 638, height: 231 },
    // One contact number for the whole site: every WhatsApp and telephone link
    // is built from site.json, never typed into a page.
    wa: `https://wa.me/${contact.whatsapp}`,
    tel: `tel:${contact.phone}`,
    contactPhone: contact.phone,
    contactDisplay: contact.display || contact.phone,
    navLabel: site.navLabel,
    skipLabel: site.skip[labels],
    ctaHref: front.cta,
    ctaLabel: site.cta[labels],
    home: front.home,
    langToggle: front.langToggle,
    navLinks,
    footerLinks,
    email: front.email || site.footer.email,
    tagline: site.footer.tagline[labels],
    legal: {
      companyName: site.footer.legal.companyName,
      taxRegistration: site.footer.legal.taxRegistration,
      commercialRegister: site.footer.legal.commercialRegister,
      registeredAddress: site.footer.legal.registeredAddress,
      taxLabel: site.footer.legal.labels.tax[labels],
      taxLabelEn: site.footer.legal.labels.tax.en,
      taxLabelAr: site.footer.legal.labels.tax.ar,
      commercialLabel: site.footer.legal.labels.commercial[labels],
      commercialLabelEn: site.footer.legal.labels.commercial.en,
      commercialLabelAr: site.footer.legal.labels.commercial.ar,
      addressLabel: site.footer.legal.labels.address[labels],
      addressLabelEn: site.footer.legal.labels.address.en,
      addressLabelAr: site.footer.legal.labels.address.ar,
    },
    socials: site.socials,
  };
}

export function renderPage(page, site) {
  const ctx = buildContext(page.front, site);
  const headerTpl = readTemplate(join(SITE_DIR, 'partials', 'site-header.html'));
  const footerTpl = readTemplate(join(SITE_DIR, 'partials', 'site-footer.html'));
  const formTpl = readTemplate(join(SITE_DIR, 'partials', 'contact-form.html'));
  // a page picks its skeleton with front matter "layout": "card" -> layouts/card.html
  // the layout keeps its single trailing newline: the built pages end with one
  const layoutName = page.front.layout || 'page';
  const layoutTpl = readText(join(SITE_DIR, 'layouts', `${layoutName}.html`)).replace(/\n+$/, '\n');

  const html = render(layoutTpl, {
    lang: ctx.lang,
    dir: ctx.dir,
    theme: ctx.theme,
    bodyAttrs: ctx.bodyAttrs,
    head: injectIdentity(page.head, site),
    header: render(headerTpl, ctx),
    content: render(page.content, ctx),
    footer: render(footerTpl, ctx),
    contactForm: render(formTpl, ctx),
    tail: page.tail,
  });
  return withWaFallback(html, ctx.wa, ctx.lang);
}

/**
 * The contact CTA without JavaScript.
 *
 * Every CTA with data-contact opens the dialog when the script runs. Without
 * it the link's own href is all a visitor has, and a bare wa.me link lands them
 * in an empty chat: the message the owner complained about. Pages that carry
 * their own ?text= keep it; a bare one gets one line in the page's language, so
 * the fallback still says what the visitor came for.
 */
const WA_FALLBACK = {
  en: 'Hello ذكاء ZAKAA, I would like to talk about my business.',
  ar: 'مرحباً ذكاء، عايز أتكلم معاكم بخصوص شغلي.',
};

function withWaFallback(html, wa, lang) {
  const bare = `href="${wa}"`;
  const text = `?text=${encodeURIComponent(WA_FALLBACK[lang] || WA_FALLBACK.en)}`;
  const filled = `${bare.slice(0, -1)}${text}"`;
  return html.replace(/<a\b[^>]*>/g, (tag) =>
    tag.includes('data-contact') && tag.includes(bare) ? tag.replace(bare, filled) : tag,
  );
}

export function build({ check = false } = {}) {
  const site = loadSite();
  const results = [];
  for (const file of pagePaths()) {
    const page = parsePageFile(file);
    const outPath = join(ROOT, relative(PAGES_DIR, file));
    const html = renderPage(page, site);
    const current = existsSync(outPath) ? readFileSync(outPath, 'utf8') : null;
    const changed = current !== html;
    if (!check && changed) {
      mkdirSync(dirname(outPath), { recursive: true });
      writeFileSync(outPath, html, 'utf8');
    }
    results.push({ page: relative(ROOT, outPath).split(sep).join('/'), changed });
  }
  return results;
}

const invokedDirectly = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (invokedDirectly) {
  const check = process.argv.includes('--check');
  const results = build({ check });
  const changed = results.filter((r) => r.changed);
  for (const r of changed) console.log(`${check ? 'stale' : 'wrote'} ${r.page}`);
  const verb = check ? 'stale' : 'written';
  console.log(`${results.length} pages, ${changed.length} ${verb}`);
  if (check && changed.length) process.exit(1);
}
