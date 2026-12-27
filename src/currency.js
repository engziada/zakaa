/**
 * Currency for the price display.
 *
 * The rule the owner set: a visitor sees one currency and only one. An Egyptian
 * IP gets the pound price, every other country gets the dollar price, and a
 * country we cannot read (XX, Tor, no cf object, a late lookup) gets dollars
 * too. Nothing is hidden while a lookup runs and nothing swaps afterwards, so
 * the attribute has to be in the HTML before the page leaves the edge: this
 * module writes it there.
 *
 * The static file keeps its dollars default for anything served without the
 * Worker (see assets/currency.css), so a page that misses this path still shows
 * exactly one currency.
 */

/** "EGP" for Egypt, "USD" for every other country and for an unknown one. */
export function currencyFor(country) {
  return country === "EG" ? "EGP" : "USD";
}

/** The visitor's country from Cloudflare, or null when it cannot be read. */
export function countryFrom(request) {
  const raw = (request.cf && request.cf.country) || "";
  return /^[A-Z]{2}$/.test(raw) && raw !== "XX" ? raw : null;
}

/**
 * Put data-currency on <html> of an HTML response. Vary on the country header
 * keeps a cached page from being handed to a visitor in another country.
 */
export async function withCurrency(response, country) {
  if (response.status !== 200) return response;
  const type = response.headers.get("content-type") || "";
  if (!type.includes("text/html")) return response;

  const html = await response.text();

  // A page must never be held at the edge: a deploy has to be visible on the
  // plain URL immediately, so HTML revalidates on every request while the
  // static assets keep their own caching.
  const headers = new Headers(response.headers);
  headers.set("vary", "CF-IPCountry");
  headers.set("cache-control", "no-cache");

  if (!html.includes("<html") || html.includes("data-currency=")) {
    return new Response(html, { status: response.status, headers });
  }
  const body = html.replace(/<html\s/, `<html data-currency="${currencyFor(country)}" `);
  return new Response(body, { status: response.status, headers });
}
