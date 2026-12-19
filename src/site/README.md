# Site source

The pages at the repository root are generated. Edit the sources here, run
`npm run build`, and commit both the sources and the regenerated pages.

## Layout

```
src/site/site.json                   shared strings: brand, nav items, footer links, socials,
                                     and the Organization + WebSite JSON-LD identity
src/site/layouts/page.html           the document skeleton (html/head/body, slots for the rest)
src/site/partials/site-header.html   skip link + header + nav, one copy for every page
src/site/partials/site-footer.html   footer, one copy for every page
src/site/pages/<path>.html           one file per page; the path mirrors the output path
```

`src/site/pages/ar/about.html` builds to `ar/about.html`, and so on. The
`assets` directory in `wrangler.jsonc` stays the repository root, so the build
writes each page exactly where it is served from today.

Every page gets the same header, nav and footer: the seven nav items and the
five footer links live in `site.json` and nowhere else. The Arabic pages use the
Arabic label of each item, the English pages the English one.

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
| `base` | `""` for the English pages at the root, `"/ar"` for the Arabic pages |
| `home` | the home link in the header and the footer logo (`/` or `/en/`) |
| `langToggle` | `{ "href", "lang", "label" }` for the language switch |
| `cta` | the "let's talk" link |
| `overrides` | replaces one link target, `{ "academy": "/ar/academy" }` |
| `layout` | skeleton to use, `page` (the default) or `card` for the `/card/<slug>` pages, which have no header, nav or footer |

Adding a page: copy the closest page file, change the path, the head block and
the content, then `npm run build`.

## Commands

```
npm run build          regenerate the pages at the repository root
npm run build:check    exit 1 if a committed page is out of date with its source
npm run compare        compare the built pages against a git ref (default main)
npm test               the SEO tests
```

`npm run compare` ignores the footer social link it knows about and reports the
rest page by page as `identical`, `cosmetic` (whitespace between tags, attribute
order inside a tag, self-closing form only) or `changed`.

## Notes

- The Organization and WebSite JSON-LD nodes are written once, under `schema` in
  `site.json`, and the build puts them in front of every page's own graph. A page
  file therefore carries only its own nodes (WebPage, BreadcrumbList, Product,
  FAQPage); adding an Organization node by hand in a page has no effect. Founders,
  founding year, address and the name variants change in one place.
- Keep the partials on one line. The rendered markup is the site's markup byte
  for byte, and a line break between two inline elements is a space.
- The header's aria labels (nav, theme button, menu button) are English on every
  page, including the Arabic ones. If they should follow the page language, add
  `ar` values to `navLabel` and friends in `site.json` and pick them by
  `labels`, the way `skip` and `cta` already do.
- The generators in `scripts/*.py` are retired. They wrote the same pages
  directly, which is what left the footer duplicated in 46 files.
