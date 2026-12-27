p = 'src/index.js'
t = open(p, encoding='utf-8').read()

old = 'import chat from "./chat.js";'
new = 'import chat from "./chat.js";\nimport { countryFrom, withCurrency } from "./currency.js";'
assert t.count(old) == 1
t = t.replace(old, new)

old = """    // Country for the price display: Egypt shows the EGP price, everywhere else
    // the USD price. Cloudflare resolves the country from the visitor's IP, so
    // a VPN or a foreign mobile network reads as that country. A country we
    // cannot resolve (XX, Tor, no cf object) comes back as null and the page
    // shows both prices."""
new = """    // Country for the price display, for a page that somehow arrived without
    // the attribute below: Egypt is the EGP price, everywhere else the USD
    // price. Cloudflare resolves the country from the visitor's IP, so a VPN or
    // a foreign mobile network reads as that country. A country we cannot
    // resolve (XX, Tor, no cf object) comes back as null and the caller shows
    // dollars."""
assert t.count(old) == 1
t = t.replace(old, new)

old = "    return env.ASSETS.fetch(request);"
new = """    // Every page leaves the edge with its currency already decided, so the
    // first paint shows one price and nothing is hidden or swapped afterwards.
    const assetResponse = await env.ASSETS.fetch(request);
    return withCurrency(assetResponse, countryFrom(request));"""
assert t.count(old) == 1
t = t.replace(old, new)

open(p, 'w', encoding='utf-8').write(t)
print('src/index.js patched')
