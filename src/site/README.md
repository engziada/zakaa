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

## ERP360 business trial requests

The ERP360 pages have a private-company trial form. This does **not** create a
tenant or start the 30-day clock. It stores a request, asks the applicant to
verify their email, then notifies the configured operator for manual approval.
The verified email will be the owner login in the separate ERP provisioning
flow; no password or payment information belongs on this form.

Enable the feature in the deployment environment only after configuring:

- A dedicated D1 database with the `TRIAL_REQUESTS` Worker binding. Add its
  actual D1 database name and ID to the deployment's `d1_databases` configuration,
  and apply `migrations/0001_erp360_trial_requests.sql`. Use a separate database
  in preview/staging; do not point previews at production customer records.
- `TRIAL_PUBLIC_ORIGIN`: the exact canonical origin of that environment,
  without trailing slash. `TRIAL_TURNSTILE_SITE_KEY` is the public key for an
  allowed hostname, and `TRIAL_TURNSTILE_SECRET_KEY` its server-side secret.
  Configure a Cloudflare rate limit for the public request endpoint in addition
  to its bot check. The application keeps one open request per normalized email;
  an operator must check company identity and previous trials before approval.
- `RESEND_API_KEY` (sending-only secret), `TRIAL_FROM_EMAIL` (a verified
  sender identity) and `TRIAL_NOTIFY_EMAIL` (the authorized operator inbox).
  Store these settings in the Worker environment, not in source or browser JS.
- Optional automatic WhatsApp notification: `TRIAL_WA_API_VERSION`,
  `TRIAL_WA_PHONE_ID`, `TRIAL_WA_RECIPIENT`, `TRIAL_WA_TOKEN`,
  `TRIAL_WA_TEMPLATE` and `TRIAL_WA_LANGUAGE`. The approved template needs
  one body parameter, the request reference. Use the operator's opted-in
  recipient number. If this isn't configured, the applicant can use the
  separately labeled click-to-chat link after verification. That is **not**
  equivalent to automatic WhatsApp delivery.

Until the binding and mandatory configuration are available, the form fails
closed and shows an unavailable message rather than falsely claiming a request
was sent. The endpoint accepts only requests from the configured origin, has
bounded payloads, validates inputs and verifies Turnstile server-side.
Verification links expire after 24 hours; clicking a link alone on GET does
not send an operator email. The explicit confirmation action is safe to retry
with the same reference, and the notification uses a Resend idempotency key.
Never log, forward or paste verification tokens. Operator notifications carry
only data entered by the applicant. Keep this data access-restricted and
apply a retention/cleanup policy for rejected and stale unverified requests.

### Verification checklist

1. In an isolated preview with real, authorized test credentials and synthetic
   business data, start at the homepage in Arabic and English. Open ERP360,
   select the business trial and submit the form.
2. Verify the applicant receives the email, not merely an API acceptance.
   Confirm it with the button. Check that the exact reference appears in the
   authorized operator inbox. For WhatsApp, check the same reference on the
   authorized receiving phone; provider acceptance isn't delivery.
3. Verify D1 stores one request, verified timestamp, and provider message IDs;
   duplicate submissions, bot/malformed input, expired links and provider
   failures must not create tenants or misreport success.
4. Only after this test and operator approval should the new route be enabled
   for production. The separate ERP360 invitation, owner-selected password,
   company-level approval and paid subscription continuity still require
   their own UAT.

Run `npm test`. The D1 SQL integration tests use Node's built-in SQLite
adapter when available (Node 22.13 or newer); the production Worker uses D1.
