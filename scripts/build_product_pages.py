"""Generate the five product buying pages (EN + AR) and the prices hub.

Run: python3 scripts/build_product_pages.py
Only writes: erp360.html, worktracker.html, yourspace.html, gathering.html,
autostop.html, pricing.html and their /ar twins, plus sitemap entries.
"""
from pathlib import Path
import re, html, json, urllib.parse
from product_data import PRODUCTS

R = Path(__file__).resolve().parents[1]
esc = lambda s: html.escape(str(s), quote=True)

def t(en, ar, tag='span', cls=''):
    return f'<{tag} class="{cls}" data-en="{esc(en)}" data-ar="{esc(ar)}">{esc(en)}</{tag}>'

def link(url, en, ar, cls='text-link'):
    return f'<a class="{cls}" href="{url}">' + t(en, ar) + '</a>'

def _pair(v):
    return v if isinstance(v, tuple) else (v, v)

def _t(v, tag='span', cls=''):
    en, ar = _pair(v)
    return t(en, ar, tag, cls)

def _wa(msg):
    return 'https://wa.me/201026655008?text=' + urllib.parse.quote(msg)

# ---------------------------------------------------------------- page chrome
brand = ('<a class="brand" href="/en/" aria-label="ذكاء ZAKAA home"><span class="brand-art" aria-hidden="true">'
         '<svg class="wordmark wordmark-en" viewBox="190 598 680 260"><image href="/assets/brand-original.webp" width="1050" height="1050"/></svg>'
         '<svg class="wordmark wordmark-ar" viewBox="190 178 680 422"><image href="/assets/brand-original.webp" width="1050" height="1050"/></svg>'
         '</span></a>')

navs = [('/en/', 'Home', 'الرئيسية'), ('/about', 'About us', 'من نحن'), ('/services', 'Services', 'الخدمات'),
        ('/products', 'Products', 'المنتجات'), ('/academy', 'Academy', 'الأكاديمية'),
        ('/initiatives', 'Initiatives', 'المبادرات'), ('/projects', 'Projects', 'المشاريع')]

header = ('<header class="header"><nav class="nav wrap" aria-label="Main navigation">' + brand
          + '<div class="navlinks" id="navlinks">' + ''.join(link(*n, cls='') for n in navs) + '</div>'
          + '<div class="nav-actions"><button class="theme-toggle" id="theme-toggle" type="button" aria-label="Switch theme">☾</button>'
          + '<a class="lang" id="lang-toggle" href="{LANGHREF}" lang="{LANGC}" hreflang="{LANGC}">{LANGTXT}</a>'
          + link('/en/#contact', 'Let’s talk ↗', 'لنتحدث ↗', 'nav-cta')
          + '<button class="menu" id="menu-toggle" type="button" aria-label="Open menu" aria-controls="navlinks" aria-expanded="false">☰</button></div></nav></header>')

contact = ('<section class="contact-band" id="contact"><div class="wrap contact-inner"><div>'
           + t('LET’S START WITH YOUR NEXT STEP', 'لنبدأ بخطوتك القادمة', 'p', 'eyebrow')
           + t('What would you like to build?', 'ماذا تريد أن تبني؟', 'h2')
           + t('A product, a team capability or a stronger community. Tell us what you have in mind.',
               'منتج أو مهارة لفريقك أو مجتمع أكثر ترابطًا. أخبرنا بما تفكر فيه.', 'p')
           + '</div><div class="contact-links">'
           + link('https://wa.me/201026655008', 'Talk on WhatsApp ↗', 'تواصل عبر واتساب ↗', 'btn')
           + '<a dir="ltr" href="tel:+201026655008">+20 102 665 5008</a>'
           + '<a href="mailto:Hello@Zakaa-AI.net">Hello@Zakaa-AI.net</a></div></div></section>')

footer = ('<footer class="site-footer"><div class="wrap"><div class="footer-links">' + brand.replace('href="/en/"', 'href="/"')
          + link('/about', 'About us', 'من نحن') + link('/services', 'Services', 'الخدمات')
          + link('/products', 'Products', 'المنتجات') + link('/pricing', 'Prices', 'الأسعار')
          + link('/academy', 'Learning experiences', 'تجارب التعلم')
          + '<a href="mailto:Support@Zakaa-AI.net">Support@Zakaa-AI.net</a></div>'
          + '<p>© <span id="year"></span> ذكاء ZAKAA · ' + t('Intelligence by design.', 'ذكاء يصنع الفرق.') + '</p></div></footer>')

chat = ('<button class="assistant-link" id="zakaa-chat-toggle" type="button" aria-haspopup="dialog" '
        'aria-controls="zakaa-chat-panel" aria-expanded="false"><span>' + t('Ask ذكاء ZAKAA', 'اسأل ذكاء') + '</span></button>')

SCRIPTS = ('<script src="/assets/restored-copy.js" defer></script><script src="/assets/site.js" defer></script>'
           '<script src="/assets/motion.js" defer></script><script src="/assets/theme-toggle.js" defer></script>'
           '<script src="/assets/chat.js" defer></script>')

def head_for(slug, title, desc, schema):
    head = (R / 'scripts/head-template.html').read_text(encoding='utf-8')
    full_title = title + ' | ذكاء ZAKAA'
    head = re.sub(r'<title>.*?</title>', '<title>' + esc(full_title) + '</title>', head)
    head = re.sub(r'(<meta name="description" id="meta-description" content=")[^"]*"',
                  lambda m: m.group(1) + esc(desc) + '"', head, 1)
    head = re.sub(r'<link rel="canonical" href="[^"]*">',
                  '<link rel="canonical" href="https://zakaa-ai.net/' + slug + '">'
                  + '<link rel="alternate" hreflang="en" href="https://zakaa-ai.net/' + slug + '">'
                  + '<link rel="alternate" hreflang="ar" href="https://zakaa-ai.net/ar/' + slug + '">'
                  + '<link rel="alternate" hreflang="x-default" href="https://zakaa-ai.net/' + slug + '">',
                  head, 1)
    for attr in ['property="og:title"', 'name="twitter:title"']:
        head = re.sub(r'<meta ' + attr + r' content="[^"]*">', '<meta ' + attr + ' content="' + esc(full_title) + '">', head, 1)
    for attr in ['property="og:description"', 'name="twitter:description"']:
        head = re.sub(r'<meta ' + attr + r' content="[^"]*">', '<meta ' + attr + ' content="' + esc(desc) + '">', head, 1)
    head = re.sub(r'<meta property="og:url" content="[^"]*">',
                  '<meta property="og:url" content="https://zakaa-ai.net/' + slug + '">', head, 1)
    head = head.replace('<link rel="stylesheet" href="/assets/catalog.css">',
                        '<link rel="stylesheet" href="/assets/catalog.css">\n<link rel="stylesheet" href="/assets/pricing.css">')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': 'https://zakaa-ai.net/#organization', 'name': 'ذكاء ZAKAA',
         'alternateName': ['ذكاء', 'ZAKAA', 'Zaka2', 'Zaka'],
         'url': 'https://zakaa-ai.net/', 'telephone': '+201026655008',
         'logo': 'https://zakaa-ai.net/assets/brand-original.webp'},
        {'@type': 'WebPage', 'name': title, 'description': desc,
         'url': 'https://zakaa-ai.net/' + slug,
         'isPartOf': {'@type': 'WebSite', 'name': 'ذكاء ZAKAA', 'url': 'https://zakaa-ai.net/'},
         'publisher': {'@type': 'Organization', 'name': 'ذكاء ZAKAA', 'url': 'https://zakaa-ai.net/',
                       'telephone': '+201026655008', 'logo': 'https://zakaa-ai.net/assets/brand-original.webp'},
         '@id': 'https://zakaa-ai.net/' + slug + '#webpage',
         'breadcrumb': {'@id': 'https://zakaa-ai.net/' + slug + '#breadcrumb'}},
        {'@type': 'BreadcrumbList', '@id': 'https://zakaa-ai.net/' + slug + '#breadcrumb',
         'itemListElement': [
             {'@type': 'ListItem', 'position': 1, 'name': 'ذكاء ZAKAA', 'item': 'https://zakaa-ai.net/'},
             {'@type': 'ListItem', 'position': 2, 'name': 'Products', 'item': 'https://zakaa-ai.net/products'},
             {'@type': 'ListItem', 'position': 3, 'name': title.split(':')[0], 'item': 'https://zakaa-ai.net/' + slug}]},
    ] + schema}
    head = head.rstrip() + '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script></head>'
    return head

def render(slug, title, title_ar, desc, desc_ar, body, schema):
    head = head_for(slug, title, desc, schema)
    hdr = header.replace('{LANGHREF}', '/ar/' + slug).replace('{LANGC}', 'ar').replace('{LANGTXT}', 'عربي')
    doc = (head + '<body class="catalog-site" data-title-en="' + esc(title) + '" data-title-ar="' + esc(title_ar)
           + '" data-description-en="' + esc(desc) + '" data-description-ar="' + esc(desc_ar) + '">'
           + '<a class="skip" href="#main">' + t('Skip to content', 'تجاوز إلى المحتوى') + '</a>'
           + hdr + '<main id="main">' + body + contact + '</main>' + footer + chat + SCRIPTS + '</body></html>')
    (R / (slug + '.html')).write_text(doc, encoding='utf-8')
    return doc

PAIRED = ['about', 'services', 'products', 'pricing', 'initiatives', 'projects', 'ai-software', 'erp360',
          'academy', 'worktracker', 'yourspace', 'gathering', 'madinaty-ai', 'autostop', 'loqma',
          'eduflow', 'masar', 'souk-el-kanto', 'consulting', 'websites-ecommerce']

def twin(h, slug):
    """Build the Arabic page from the English one, same approach as build_ar_twins.py."""
    t_ar = html.unescape(re.search(r'data-title-ar="([^"]*)"', h).group(1))
    d_ar = html.unescape(re.search(r'data-description-ar="([^"]*)"', h).group(1))
    title = t_ar + ' | ذكاء ZAKAA'
    en = 'https://zakaa-ai.net/' + slug
    ar = 'https://zakaa-ai.net/ar/' + slug
    a = re.sub(r'(<(\w+)[^>]*?\sdata-en="[^"]*"[^>]*?\sdata-ar="([^"]*)"[^>]*>)(?:(?!</\2>).)*?(</\2>)',
               lambda m: m.group(1) + m.group(3) + m.group(4), h, flags=re.S)
    a = a.replace('<html lang="en" dir="ltr"', '<html lang="ar" dir="rtl"', 1)
    a = a.replace('}catch(e){document.documentElement.dataset.theme="light"}</script>',
                  '}catch(e){document.documentElement.dataset.theme="light"}try{localStorage.setItem("zakaa-lang","ar")}catch(e){}</script>', 1)
    a = re.sub(r'(<meta name="description" id="meta-description" content=")[^"]*"', lambda m: m.group(1) + d_ar + '"', a, 1)
    a = a.replace('<link rel="canonical" href="' + en + '">', '<link rel="canonical" href="' + ar + '">')
    a = a.replace('<meta property="og:url" content="' + en + '">', '<meta property="og:url" content="' + ar + '">')
    for k in ['og:title', 'twitter:title']:
        a = re.sub(r'(<meta (?:property|name)="' + k + r'" content=")[^"]*"', lambda m: m.group(1) + esc(title) + '"', a, 1)
    for k in ['og:description', 'twitter:description']:
        a = re.sub(r'(<meta (?:property|name)="' + k + r'" content=")[^"]*"', lambda m: m.group(1) + d_ar + '"', a, 1)
    a = re.sub(r'<title>[^<]*</title>', '<title>' + esc(title) + '</title>', a, 1)
    a = a.replace('<meta property="og:locale" content="en_US">', '<meta property="og:locale" content="ar_EG">')
    a = a.replace('<meta property="og:locale:alternate" content="ar_EG">', '<meta property="og:locale:alternate" content="en_US">')
    a = re.sub(r'<a class="lang" id="lang-toggle"[^>]*>[^<]*</a>',
               '<a class="lang" id="lang-toggle" href="/' + slug + '" hreflang="en" lang="en">English</a>', a, 1)
    a = re.sub(r'(href=")/(' + '|'.join(map(re.escape, PAIRED)) + r')((?:[?#][^"]*)?")',
               lambda m: m.group(1) + '/ar/' + m.group(2) + m.group(3), a)
    a = a.replace('id="lang-toggle" href="/ar/' + slug + '"', 'id="lang-toggle" href="/' + slug + '"')
    a = a.replace('href="/en/#contact"', 'href="/#contact"').replace('href="/en/"', 'href="/"')

    def ld(m):
        s = m.group(1).replace(en, ar).replace('"@type":"WebPage",', '"@type":"WebPage","inLanguage":"ar",', 1)
        return '<script type="application/ld+json">' + s + '</script>'
    a = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, a, flags=re.S)
    (R / 'ar' / (slug + '.html')).write_text(a, encoding='utf-8')
    return a

# ---------------------------------------------------------------- components
def price_card(x, pk):
    cls = 'price-card featured' if pk.get('featured') else 'price-card'
    feats = ''.join(_t(f, 'li') for f in pk['features'])
    msg = 'Hello ذكاء ZAKAA, I would like to ask about ' + x['name'] + ' — ' + pk['name'][0]
    return ('<article class="' + cls + '">' + _t(pk['name'], 'h3')
            + '<p class="price-amount">' + _t(pk['price']) + '</p>'
            + '<p class="price-per">' + _t(pk['per']) + '</p>'
            + '<p class="price-annual">' + _t(pk['annual']) + '</p>'
            + '<ul class="price-list">' + feats + '</ul>'
            + link(_wa(msg), 'Ask about this package ↗', 'اسأل عن الباقة ↗', 'btn') + '</article>')

def compare_table(d):
    head = ''.join('<th scope="col">' + _t(h) + '</th>' if i == 0 else '<th scope="col">' + _t(h) + '</th>'
                   for i, h in enumerate(d['compare_head']))
    rows = ''
    for r in d['compare_rows']:
        rows += '<tr><th scope="row">' + _t(r['label']) + '</th>' + ''.join('<td>' + _t(c) + '</td>' for c in r['cells']) + '</tr>'
    return ('<div class="compare-wrap"><table class="compare-table"><thead><tr>' + head
            + '</tr></thead><tbody>' + rows + '</tbody></table></div>')

def demo_band(x):
    msg = 'Hello ذكاء ZAKAA, I would like to book a demo of ' + x['name']
    return ('<section class="demo-band wrap" id="demo"><div class="demo-copy">'
            + t('DEMO', 'الديمو', 'p', 'eyebrow')
            + t('Demo by contact only', 'الديمو بالاتصال فقط', 'h2')
            + t('There is no trial or demo link. The demo runs for 7 days by arrangement, set up on your own data, with us on the call.',
                'مفيش لينك تجربة ولا لينك ديمو. الديمو بيتم لمدة 7 أيام بالتنسيق المسبق، وبيتجهز على بياناتك، وإحنا معاك على المكالمة.', 'p')
            + '</div><div class="demo-actions">'
            + link(_wa(msg), 'Book the demo on WhatsApp ↗', 'احجز الديمو على واتساب ↗', 'btn')
            + '<a class="text-link" href="mailto:Hello@Zakaa-AI.net?subject=' + urllib.parse.quote('Demo request: ' + x['name']) + '">'
            + t('Please contact us by email', 'أو راسلنا على الإيميل') + '</a>'
            + '</div></section>')

def request_band(x, d):
    msg = 'Hello ذكاء ZAKAA, I would like to request ' + x['name'] + ' for our community'
    steps = ''.join('<li>' + _t(st, 'span') + '</li>' for st in d.get('request_steps', []))
    return ('<section class="demo-band wrap" id="request"><div class="demo-copy">'
            + t('REQUEST IT', 'اطلبها', 'p', 'eyebrow')
            + _t(d.get('request_title', ('Request it', 'اطلبها')), 'h2')
            + t('AutoStop is free for any community in Egypt. Message us and we set it up with the community office, at no cost.',
                'AutoStop مجانية لأي مجتمع في مصر. راسلنا وبنجهزها مع مكتب المجتمع، بدون أي تكلفة.', 'p')
            + '</div><div class="demo-actions">'
            + link(_wa(msg), 'Request it on WhatsApp ↗', 'اطلبها على واتساب ↗', 'btn')
            + '<a class="text-link" href="mailto:Hello@Zakaa-AI.net?subject=' + urllib.parse.quote('AutoStop request: community') + '">'
            + t('Please contact us by email', 'أو راسلنا على الإيميل') + '</a>'
            + '</div></section>'
            + ('<section class="catalog-section wrap"><div class="section-heading">'
               + t('Steps to start', 'خطوات البداية', 'h2') + '</div><ol class="plain-list steps-list">' + steps + '</ol></section>'
               if steps else ''))

def product_body(x, d):
    name = x['name']
    b = ('<section class="page-intro wrap product-intro">' + _t(d['eyebrow'], 'p', 'eyebrow') + _t(d.get('h1', name), 'h1')
         + _t(d['lead'], 'p', 'lead') + '<div class="intro-badges"><span class="price-from">' + _t(d['price_from']) + '</span>'
         + (link(_wa('Hello ذكاء ZAKAA, I would like to request AutoStop for our community'),
                 'Request it for your community ↗', 'اطلبها لمجتمعك ↗', 'btn') if not d.get('packages')
            else link(_wa('Hello ذكاء ZAKAA, I would like to ask about ' + name), 'Ask for a quote ↗', 'اطلب عرض سعر ↗', 'btn'))
         + '</div><ul class="fact-strip">' + ''.join('<li>' + _t(f) + '</li>' for f in d['facts']) + '</ul></section>')

    b += ('<section class="catalog-section wrap who-grid"><div>' + _t(d['who_title'], 'h2')
          + '<ul class="plain-list">' + ''.join(_t(i, 'li') for i in d['who']) + '</ul></div><div>'
          + _t(d['outcomes_title'], 'h2') + '<ul class="plain-list check">' + ''.join(_t(i, 'li') for i in d['outcomes'])
          + '</ul></div></section>')

    if d.get('packages'):
        b += ('<section class="catalog-section wrap" id="pricing"><div class="section-heading">' + _t(d['packages_title'], 'h2')
              + t('Fixed monthly prices. No per-seat surprises.', 'أسعار شهرية ثابتة. بدون مفاجآت لكل مستخدم.', 'p')
              + '</div><div class="price-grid">' + ''.join(price_card(x, pk) for pk in d['packages']) + '</div>'
              + '<p class="price-note">' + _t(d['price_note']) + '</p></section>')
    else:
        b += ('<section class="catalog-section wrap" id="cost"><div class="section-heading">' + _t(d['free_title'], 'h2')
              + '</div><p class="free-note">' + _t(d['free_body']) + '</p></section>')

    b += ('<section class="catalog-section wrap" id="compare"><div class="section-heading">' + _t(d['compare_title'], 'h2')
          + t('Features, support, Arabic support and published price, side by side.',
              'الميزات والدعم والدعم العربي والسعر المعلن، جنب بعض.', 'p')
          + '</div>' + compare_table(d) + '<p class="price-note">' + _t(d['compare_note']) + '</p></section>')

    if d.get('addons'):
        b += ('<section class="catalog-section wrap"><div class="section-heading">' + _t(d['addons_title'], 'h2')
              + t('Everything outside the package, priced or quoted.', 'كل حاجة خارج الباقة، بسعر أو بعرض.', 'p')
              + '</div><ul class="plain-list addons">' + ''.join(_t(i, 'li') for i in d['addons']) + '</ul></section>')

    b += demo_band(x) if d.get('packages') else request_band(x, d)

    faq = ''.join('<details class="faq-item"><summary>' + _t(q['q']) + '</summary><p>' + _t(q['a']) + '</p></details>'
                  for q in d['faq'])
    b += ('<section class="catalog-section wrap" id="faq"><div class="section-heading">'
          + t('Questions buyers ask', 'أسئلة بتتكرر من المشترين', 'h2')
          + t('Short answers, before you talk to us.', 'إجابات مباشرة قبل ما تكلمنا.', 'p')
          + '</div><div class="faq-list">' + faq + '</div></section>')

    b += '<div class="wrap back-link">' + link('/products', 'All products ↗', 'كل المنتجات ↗') + '</div>'

    schema = [
        {'@type': 'Product', 'name': name, 'description': d['meta'][0],
         'url': 'https://zakaa-ai.net/' + x['slug'], 'brand': {'@type': 'Brand', 'name': 'ذكاء ZAKAA'},
         'offers': [{'@type': 'Offer',
                     'name': d['packages'][0]['name'][0] if d.get('packages') else 'Free',
                     'price': re.sub(r'[^0-9.]', '', d['packages'][0]['price'][0]) if d.get('packages') else '0',
                     'priceCurrency': 'EGP', 'availability': 'https://schema.org/InStock',
                     'url': 'https://zakaa-ai.net/' + x['slug'] + ('#pricing' if d.get('packages') else '#cost')}]},
        {'@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q['q'][0], 'acceptedAnswer': {'@type': 'Answer', 'text': q['a'][0]}}
            for q in d['faq']]},
    ]
    return b, schema

# ---------------------------------------------------------------- prices hub
PRICING_ROWS = [
    ('ERP360', 'Sales, inventory and accounting for retail and restaurants', 'مبيعات ومخزون ومحاسبة للتجزئة والمطاعم', '/erp360'),
    ('WorkTracker', 'Workforce analytics on Windows with an admin dashboard', 'تحليلات فرق العمل على ويندوز بلوحة إدارة', '/worktracker'),
    ('YourSpace', 'Bookings, packages and subscriptions for spaces and institutes', 'حجوزات وباقات واشتراكات للمساحات والمعاهد', '/yourspace'),
    ('Liqaa', 'Arabic event registration, QR badges and check-in', 'تسجيل فعاليات بالعربي وبطاقات QR وتسجيل حضور', '/gathering'),
]

def pricing_page():
    rows = []
    for slug, d in PRODUCTS.items():
        if not d.get('packages'):
            continue
        x = next(i for i in ITEMS if i['slug'] == slug)
        who = next(r for r in PRICING_ROWS if r[3] == '/' + slug)
        rows.append((x['name'], (who[1], who[2]), d['price_from'][0], d['price_from'][1], '/' + slug))
    body = ('<section class="page-intro wrap product-intro">' + t('PRICES', 'الأسعار', 'p', 'eyebrow')
            + t('Packages and prices', 'الباقات والأسعار', 'h1')
            + t('Published starting prices for every ZAKAA product, in Egyptian pounds, excluding VAT. Each product page lists the packages, what is included and how it compares with the market.',
                'أسعار البداية المعلنة لكل منتج من ذكاء ZAKAA، بالجنيه المصري، غير شاملة ضريبة القيمة المضافة. كل صفحة منتج فيها الباقات والتفاصيل والمقارنة مع السوق.', 'p', 'lead')
            + '</section>')
    trs = ''
    for name, who, pf_en, pf_ar, href in rows:
        trs += ('<tr><th scope="row"><a href="' + href + '">' + name + '</a></th><td>' + _t(who) + '</td>'
                + '<td>' + _t((pf_en, pf_ar)) + '</td><td><a class="text-link" href="' + href + '">'
                + t('Details ↗', 'التفاصيل ↗') + '</a></td></tr>')
    body += ('<section class="catalog-section wrap"><div class="compare-wrap"><table class="compare-table"><thead><tr>'
             + '<th scope="col">' + t('Product', 'المنتج') + '</th><th scope="col">' + t('What it does', 'بيعمل إيه')
             + '</th><th scope="col">' + t('From', 'يبدأ من') + '</th><th scope="col">' + t('Details', 'التفاصيل') + '</th></tr></thead><tbody>'
             + trs + '</tbody></table></div>'
             + '<p class="price-note">' + t('Prices are monthly unless the product page says otherwise, in EGP and excluding VAT. Annual billing costs ten months. Demo by contact only, for 7 days.',
                                           'الأسعار شهرية إلا لو صفحة المنتج مكتوب فيها غير كده، بالجنيه وغير شاملة ضريبة القيمة المضافة. الدفع السنوي بقيمة عشرة شهور. الديمو بالاتصال فقط، لمدة 7 أيام.') + '</p>'
             + '<p class="free-note">' + t('AutoStop is not in this list because it is free: a community initiative from ذكاء ZAKAA with no subscription and no commission.',
                                           'AutoStop مش في القائمة دي لأنه مجاني: مبادرة مجتمعية من ذكاء بدون اشتراك وبدون عمولة.') + ' '
             + link('/autostop', 'AutoStop initiative ↗', 'مبادرة AutoStop ↗') + '</p></section>')
    body += demo_band({'name': 'ذكاء ZAKAA products'})
    body += '<div class="wrap back-link">' + link('/products', 'All products ↗', 'كل المنتجات ↗') + '</div>'
    schema = [{'@type': 'ItemList', 'name': 'ZAKAA product prices',
               'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'url': 'https://zakaa-ai.net' + h}
                                   for i, (n, w, pe, pa, h) in enumerate(rows)]}]
    return body, schema

# ---------------------------------------------------------------- build
ITEMS = [
    dict(slug='erp360', name='ERP360', en=''),
    dict(slug='worktracker', name='WorkTracker', en=''),
    dict(slug='yourspace', name='YourSpace', en=''),
    dict(slug='gathering', name='Liqaa', en=''),
    dict(slug='autostop', name='AutoStop', en=''),
]

written = []
for it in ITEMS:
    d = PRODUCTS[it['slug']]
    body, schema = product_body(it, d)
    if d.get('packages'):
        title, title_ar = it['name'] + ': packages, prices and comparison', it['name'] + ': الباقات والأسعار والمقارنة'
    else:
        title, title_ar = it['name'] + ': free community initiative from ZAKAA', it['name'] + ': مبادرة مجتمعية مجانية من ذكاء ZAKAA'
    doc = render(it['slug'], title, title_ar, d['meta'][0], d['meta'][1], body, schema)
    twin(doc, it['slug'])
    written.append(it['slug'])

body, schema = pricing_page()
doc = render('pricing', 'Packages and prices for every product', 'الباقات والأسعار لكل المنتجات',
             'Published starting prices for ERP360, WorkTracker, YourSpace, Liqaa and AutoStop, in Egyptian pounds.',
             'أسعار البداية المعلنة لـERP360 وWorkTracker وYourSpace ولقاء Liqaa وAutoStop بالجنيه المصري.',
             body, schema)
twin(doc, 'pricing')
written.append('pricing')

print('wrote', ', '.join(written))
