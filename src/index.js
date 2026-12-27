import chat from "./chat.js";
import { countryFrom, withCurrency } from "./currency.js";

/**
 * The visitor's language from Accept-Language, or null when the header does not
 * clearly prefer one. Arabic wins on a tie with English only when it is ranked
 * higher; a header with neither says nothing.
 */
function prefersArabic(header) {
  if (!header) return null;
  let arabic = 0;
  let other = 0;
  for (const part of header.split(",")) {
    const [tag, ...params] = part.trim().split(";");
    const q = params.map((p) => p.trim()).find((p) => p.startsWith("q="));
    const weight = q ? Number.parseFloat(q.slice(2)) || 0 : 1;
    const language = tag.trim().toLowerCase();
    if (language === "ar" || language.startsWith("ar-")) arabic = Math.max(arabic, weight);
    else if (language === "en" || language.startsWith("en-") || language === "*") other = Math.max(other, weight);
  }
  if (arabic === other) return null;
  return arabic > other;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/api/chat") {
      return chat.fetch(request, env);
    }

    // Country for the price display, for a page that somehow arrived without
    // the attribute below: Egypt is the EGP price, everywhere else the USD
    // price. Cloudflare resolves the country from the visitor's IP, so a VPN or
    // a foreign mobile network reads as that country. A country we cannot
    // resolve (XX, Tor, no cf object) comes back as null and the caller shows
    // dollars.
    if (url.pathname === "/api/geo") {
      const raw = (request.cf && request.cf.country) || "";
      const country = /^[A-Z]{2}$/.test(raw) && raw !== "XX" ? raw : null;
      return new Response(JSON.stringify({ country }), {
        headers: {
          "content-type": "application/json; charset=utf-8",
          "cache-control": "no-store",
          vary: "CF-IPCountry",
        },
      });
    }

    if (url.pathname === "/ar" || url.pathname === "/ar/" || url.pathname === "/ar/index.html" || url.pathname === "/index.html") {
      url.pathname = "/";
      return Response.redirect(url, 301);
    }

    // Serve the Google Search Console verification file directly: the assets
    // handler rewrites *.html paths with a 307, which breaks the file check.
    if (url.pathname === "/googleb1ff1a6eb8d3e7af.html") {
      return new Response("google-site-verification: googleb1ff1a6eb8d3e7af.html\n", {
        headers: {
          "content-type": "text/html; charset=utf-8",
          "cache-control": "public, max-age=3600",
        },
      });
    }

    // Digital founder cards: the printed QR opens /card/<slug> (English) and
    // /ar/card/<slug> is the Arabic twin. Send a visitor to the page in the
    // language their browser asks for, and leave everyone else where they are.
    const cardPath = url.pathname.match(/^\/(ar\/)?card\/([a-z]+)\/?$/);
    if (cardPath && (request.method === "GET" || request.method === "HEAD")) {
      const wantsArabic = prefersArabic(request.headers.get("accept-language"));
      if (wantsArabic !== null && wantsArabic !== Boolean(cardPath[1])) {
        url.pathname = wantsArabic ? `/ar/card/${cardPath[2]}` : `/card/${cardPath[2]}`;
        return Response.redirect(url.toString(), 302);
      }
    }

    const legacyRoutes = ["/index_old", "/index_old2", "/index_old3", "/zakaa-portfolio-selected"];
    const legacyPath = url.pathname.replace(/\.html$/, "");
    if (legacyRoutes.includes(legacyPath)) {
      url.pathname = "/";
      url.search = "";
      return Response.redirect(url, 301);
    }

    const retiredPages = {
      "/employee-monitoring-arabic-interface": "/worktracker",
      "/ar/employee-monitoring-arabic-interface": "/ar/worktracker",
    };
    const retiredPath = url.pathname.replace(/\.html$/, "").replace(/\/$/, "");
    if (retiredPages[retiredPath]) {
      url.pathname = retiredPages[retiredPath];
      url.search = "";
      return Response.redirect(url, 301);
    }

    if (url.pathname === "/en/index.html") {
      url.pathname = "/en/";
      return Response.redirect(url, 301);
    }

    if (url.pathname.startsWith("/ar/") || url.pathname === "/en" || url.pathname.startsWith("/en/")) {
      if (request.method !== "GET" && request.method !== "HEAD") {
        return new Response("Method not allowed", {
          status: 405,
          headers: { Allow: "GET, HEAD" },
        });
      }
    }

    // Every page leaves the edge with its currency already decided, so the
    // first paint shows one price and nothing is hidden or swapped afterwards.
    const assetResponse = await env.ASSETS.fetch(request);
    return withCurrency(assetResponse, countryFrom(request));
  },
};
