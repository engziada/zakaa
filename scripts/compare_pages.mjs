#!/usr/bin/env node
/**
 * Compare the built pages against a git ref and report, page by page, what
 * changed.
 *
 *   node scripts/compare_pages.mjs               # compare against main
 *   node scripts/compare_pages.mjs --ref origin/main
 *
 * The one change this refactor is allowed to make is the new social link in the
 * footer, so that anchor is set aside before comparing. Outcomes per page:
 *   identical  the bytes match
 *   cosmetic   same markup, text and attributes; differs only in whitespace
 *              between tags, attribute order inside a tag, or the self-closing
 *              form of a tag (renders identically)
 *   changed    something else differs, printed with its context
 */
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, dirname, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';

const site = JSON.parse(readFileSync(join(dirname(fileURLToPath(import.meta.url)), '..', 'src', 'site', 'site.json'), 'utf8'));
const social = site.socials[0];
const EXPECTED_LINK = `<a class="text-link social-link" href="${social.href}" rel="me noopener" target="_blank">${social.label}</a>`;

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const PAGES_DIR = join(ROOT, 'src', 'site', 'pages');

const refArg = process.argv.indexOf('--ref');
const REF = refArg > -1 ? process.argv[refArg + 1] : 'main';

function pages(dir = PAGES_DIR) {
  const out = [];
  for (const entry of readdirSync(dir).sort()) {
    const full = join(dir, entry);
    if (statSync(full).isDirectory()) out.push(...pages(full));
    else if (entry.endsWith('.html')) out.push(relative(PAGES_DIR, full).split(sep).join('/'));
  }
  return out;
}

/** Split HTML into tags and text, keeping <script>/<style> bodies opaque. */
function tokenize(html) {
  const out = [];
  let i = 0;
  while (i < html.length) {
    if (html[i] === '<') {
      let j = i + 1;
      let quote = null;
      while (j < html.length) {
        const ch = html[j];
        if (quote) { if (ch === quote) quote = null; }
        else if (ch === '"' || ch === "'") quote = ch;
        else if (ch === '>') break;
        j += 1;
      }
      const raw = html.slice(i, j + 1);
      out.push({ type: 'tag', raw });
      i = j + 1;
      const name = (raw.match(/^<\/?\s*([a-zA-Z0-9:-]+)/) || [])[1];
      if (name && /^(script|style)$/i.test(name) && !raw.startsWith('</')) {
        const close = html.toLowerCase().indexOf(`</${name.toLowerCase()}`, i);
        const end = close === -1 ? html.length : close;
        out.push({ type: 'text', raw: html.slice(i, end), opaque: true });
        i = end;
      }
    } else {
      let j = html.indexOf('<', i);
      if (j === -1) j = html.length;
      out.push({ type: 'text', raw: html.slice(i, j) });
      i = j;
    }
  }
  return out;
}

function canonicalTag(raw) {
  const m = raw.match(/^<(\/?)\s*([a-zA-Z0-9:-]+)([\s\S]*?)(\/?)>$/);
  if (!m) return raw;
  const [, closing, name, rest, selfClose] = m;
  const attrs = [];
  const re = /([^\s=]+)(?:\s*=\s*("([^"]*)"|'([^']*)'|([^\s"'>]+)))?/g;
  let a;
  while ((a = re.exec(rest))) {
    const value = a[3] !== undefined ? a[3] : a[4] !== undefined ? a[4] : a[5] !== undefined ? a[5] : '';
    attrs.push(`${a[1].toLowerCase()}=${JSON.stringify(value)}`);
  }
  attrs.sort();
  const tag = `<${closing}${name.toLowerCase()}${attrs.length ? ' ' + attrs.join(' ') : ''}>`;
  return selfClose && !closing ? tag.replace('>', ' />') : tag;
}

/** Structural fingerprint: attribute order and inter-tag whitespace removed. */
function fingerprint(html) {
  const normalized = html.replace(/<([a-zA-Z][a-zA-Z0-9:-]*)((?:[^>"']|"[^"]*"|'[^']*')*?)\s*\/>/g, '<$1$2></$1>');
  return tokenize(normalized)
    .map((t) => (t.type === 'tag' ? canonicalTag(t.raw) : t.opaque ? `<opaque>${t.raw}</opaque>` : t.raw.replace(/\s+/g, ' ').trim()))
    .filter((s) => s.trim() !== '')
    .join('\n');
}

function firstDifference(a, b) {
  let i = 0;
  while (i < a.length && i < b.length && a[i] === b[i]) i += 1;
  return {
    at: i,
    before: a.slice(Math.max(0, i - 60), i),
    expected: a.slice(i, i + 120),
    actual: b.slice(i, i + 120),
  };
}

export { tokenize, canonicalTag, fingerprint };

const results = [];
for (const page of pages()) {
  let original;
  try {
    original = execFileSync('git', ['show', `${REF}:${page}`], { cwd: ROOT, encoding: 'utf8' });
  } catch {
    results.push({ page, status: 'missing', detail: `not present at ${REF}` });
    continue;
  }
  const built = readFileSync(join(ROOT, page), 'utf8');
  const links = built.split(EXPECTED_LINK).length - 1;
  if (links !== 1) { results.push({ page, status: 'link-count', detail: `${links} copies of the new social link` }); continue; }
  const comparable = built.replace(EXPECTED_LINK, '');
  if (original === comparable) { results.push({ page, status: 'identical' }); continue; }
  if (fingerprint(original) === fingerprint(comparable)) { results.push({ page, status: 'cosmetic' }); continue; }
  results.push({ page, status: 'changed', detail: firstDifference(fingerprint(original), fingerprint(comparable)) });
}

const counts = results.reduce((acc, r) => ({ ...acc, [r.status]: (acc[r.status] || 0) + 1 }), {});
for (const r of results) {
  if (r.status === 'identical') continue;
  if (r.status === 'cosmetic') { console.log(`cosmetic  ${r.page}`); continue; }
  console.log(`${r.status.padEnd(9)} ${r.page}  ${JSON.stringify(r.detail)}`);
}
console.log('');
console.log(`compared ${results.length} pages against ${REF}: ` +
  Object.entries(counts).map(([k, v]) => `${v} ${k}`).join(', '));
if (counts.changed || counts.missing || counts['link-count']) process.exit(1);
