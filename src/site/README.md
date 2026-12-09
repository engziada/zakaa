# Site source

The pages at the repository root are generated. Edit the sources here, run
`npm run build`, and commit both the sources and the regenerated pages.

## Layout

```
src/site/site.json              shared strings: brand, nav items, footer links, socials
src/site/layouts/page.html      the document skeleton (html/head/body, slots for the rest)
src/site/partials/site-header.html   skip link + header + nav, once for the whole site
src/site/partials/site-footer.html   footer, once for the whole site
src/site/partials/legacy-*.html      the older shell, used by two pages only
src/site/pages/<path>.html      one file per page; the path mirrors the output path
```

`src/site/pages/ar/about.html` builds to `ar/about.html`, and so on. The
`assets` directory in `wrangler.jsonc` stays the repository root, so the build
writes each page exactly where it is served from today.

## A page file

```
---
{ front matter JSON }
---
<!--#head-->      everything that goes inside <head>
<!--#content-->   everything between </header> and <footer> (the <main> block)
<!--#tail-->      everything after </footer> (scripts, chat widget)
```

The three markers are only in the source; the build strips them.

## Front matter

| key | meaning |
| --- | --- |
| `lang`, `dir`, `theme` | the `<html>` attributes |
| `bodyAttrs` | the raw attribute string for `<body>`, page-specific metadata lives here |
| `labels` | `en` or `ar`: which language the header and footer text is written in |
| `brand` | overrides the brand name in the header, footer and copyright line |
| `base` | `""` for the English pages at the root, `"/ar"` for the Arabic pages |
| `home` | the home link in the header (`/` or `/en/`) |
| `footerHome` | the home link in the footer, when it differs from `home` |
| `langToggle` | `{ "href", "lang", "label" }` for the language switch |
| `cta` | the "let's talk" link |
| `footerLinks` | which footer links to show, by key from `site.json` (default `about, services, pricing, academy`) |
| `labelOverrides` | replaces one footer link's labels, `{ "about": { "en": "...", "ar": "..." } }` |
| `overrides` | replaces one link target, `{ "academy": "/ar/academy" }` |
| `layout` | `legacy` for the two pages that still use the older shell |

Adding a page: copy the closest page file, change the path, the head block and
the content, then `npm run build`.

## Commands

```
npm run build          regenerate the pages at the repository root
npm run build:check    exit 1 if a committed page is out of date with its source
npm run compare        compare the built pages against a git ref (default main)
npm test               the existing SEO tests
```

`npm run compare` ignores the new footer social link and reports the rest page
by page as `identical`, `cosmetic` (whitespace between tags, attribute order
inside a tag, self-closing form only) or `changed`.

## Notes

- Keep the partials on one line. The rendered markup is the site's current
  markup byte for byte, and a line break between two inline elements is a space.
- `ar/academy.html` and `ar/ai-software.html` still use `legacy-header.html` and
  `legacy-footer.html`: their shell is an older generation with plain Arabic
  labels and a different footer link set. Switching them to the shared shell is
  a one-line front matter change, but it changes how they look.
- The generators in `scripts/*.py` are retired. They wrote the same pages
  directly, which is what left the footer duplicated in 46 files.
