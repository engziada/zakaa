# AGENTS.md

## What this is

Static marketing site for Zakaa (zakaa-ai.net): product and service pages, pricing, initiatives, projects, and the digital founder cards. Arabic is the first market; English is served alongside it. No framework, no application server.

## Stack

- Plain HTML, CSS and vanilla JS. No bundler, no CSS framework, no CDN.
- Node 20+ for the page generator and the tests only. The published site has no runtime dependency on Node.
- One Cloudflare Worker (`src/index.js`) serves the static assets and the chat endpoint (`src/chat.js`) behind an `AI` binding.

## Entry points

- `src/site/` is the source of truth: `site.json` (brand, nav, footer, socials, JSON-LD), `layouts/page.html`, `partials/site-header.html`, `partials/site-footer.html`, `pages/<path>.html`.
- `scripts/build_pages.mjs` is the build. It writes each page from `src/site/pages/` to the same path at the repository root.
- Root `*.html`, `ar/*.html`, `en/index.html` and `card/*` are generated output. Commit the sources and the regenerated pages together.
- `src/index.js` is the Worker entry; `_headers` holds the `/card/*` vCard download rules; `wrangler.jsonc` holds the asset and Worker configuration.

## Run

- `npm run build` regenerates every page at the repository root.
- `npm run build:check` exits 1 when a committed page is out of date with its source.
- `npm run compare` diffs the built pages against a git ref (default `main`).
- There is no dev server in the repo. To preview, serve the repository root with any static file server (for example `python3 -m http.server`).

## Test

- `npm test` runs `node --test tests/*.test.mjs` (SEO and chat tests).
- `npm run test:live` sets `CHECK_LIVE_VERIFICATION=1` and additionally checks the live site.
- After any page change, run `npm run build:check` before committing.

## Deploy

- Cloudflare Worker with static assets; the asset directory is the repository root, so a page is served from exactly where the build writes it.
- Pushes to `main` deploy. `zakaa-ai.net` is the custom domain.
- `.assetsignore` keeps `src/`, `scripts/`, `tests/`, `node_modules`, `wrangler.jsonc`, `index_old*.html`, `zakaa-portfolio-selected.html` and every `*.md` out of the published assets.
- No secrets in the repo. Anything the Worker needs is set as a Worker binding or secret, never committed.

## Conventions

- Edit `src/site/`, never a generated page. A hand edit is lost at the next build.
- Nav items and footer links live in `site.json` and nowhere else.
- A page source uses the `<!--#head-->`, `<!--#content-->` and `<!--#tail-->` markers; the build strips them.
- Language pairing: the home page is Arabic at `/` and English at `/en/`. The inner pages are English at the root with an Arabic twin under `/ar/`. Keep both sides in step when a page changes.
- This is a public repository and the marketing site. Nothing internal goes in: no deploy credentials, no admin or internal endpoints, no customer names, no licence keys, no notes about unpublished work.
- Keep `sitemap.xml`, `robots.txt` and `llms.txt` in step with the page list.

## Current state

- Active. Last commit 2026-12-19; 277 commits on `main`.
- `index_old.html`, `index_old2.html`, `index_old3.html` and `zakaa-portfolio-selected.html` are legacy drafts kept for history and excluded from the published assets. Leave them alone.
- `UI_Enhancements.md` and `seo_plan.md` are working notes, not contracts.

## Pointers

- `src/site/README.md` the generator contract, front matter keys, and how to add a page.
- `scripts/` the build and the one-off Python builders that produced the current pages.
- `tests/` SEO and chat tests.
- `wrangler.jsonc`, `_headers`, `.assetsignore` hosting rules.
- There is no README at the repository root. This file is the entry point.
