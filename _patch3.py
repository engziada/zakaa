import re, glob

def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:70]!r}, found {n}'
    return t.replace(old, new)

def cut_section(t, marker, where):
    """Remove the <section ...> block whose opening tag precedes `marker`."""
    i = t.find(marker)
    assert i > 0, f'{where}: marker not found'
    start = t.rfind('<section', 0, i)
    end = t.find('</section>', i) + len('</section>')
    assert start > 0 and end > start
    return t[:start] + t[end:]

# ---------------------------------------------------------------- 1. contact links
for f in sorted(glob.glob('src/site/pages/**/*.html', recursive=True)):
    t = open(f, encoding='utf-8').read()
    t = t.replace('https://wa.me/201026655008', '{{wa}}')
    t = t.replace('tel:+201026655008', '{{tel}}')
    t = t.replace('+20 102 665 5008', '{{contactDisplay}}')
    open(f, 'w', encoding='utf-8').write(t)

# ---------------------------------------------------------------- 2. homepage
AR_NOTE = ('<p class="plan-note">الأسعار بالجنيه المصري داخل مصر، وبالدولار خارجها، '
           'غير شاملة ضريبة القيمة المضافة (14%) التي تُضاف على الفاتورة. '
           'الدفع السنوي بقيمة عشرة شهور.</p>')
EN_NOTE = ('<p class="plan-note">Prices are in Egyptian pounds inside Egypt and in US dollars outside it, '
           'excluding VAT (14%), which is added on the invoice. Annual billing costs ten months.</p>')

f = 'src/site/pages/index.html'
t = open(f, encoding='utf-8').read()
t = rep(t, '<h2>أربعة أنظمة جاهزة، وسعر كل واحد معلن.</h2>',
        '<h2>أنظمة جاهزة، وسعر كل واحد معلن.</h2>', where=f)
t = rep(t, '<p>أسعار البداية بالجنيه المصري، غير شاملة ضريبة القيمة المضافة (14%)، وتُضاف على الفاتورة، والدفع السنوي بقيمة عشرة شهور.</p>',
        '', where=f)
t = rep(t, '</article></div><div class="offer-grid">', '</article></div>' + AR_NOTE + '<div class="offer-grid">', where=f)
t = cut_section(t, 'id="pricing"', f)
assert 'id="pricing"' not in t
open(f, 'w', encoding='utf-8').write(t)
print('homepage AR done')

f = 'src/site/pages/en/index.html'
t = open(f, encoding='utf-8').read()
t = rep(t, '<h2>Four ready systems, each with a published price.</h2>',
        '<h2>Ready systems, each with a published price.</h2>', where=f)
t = rep(t, '<p>Starting prices in Egyptian pounds, excluding VAT (14%), which is added on the invoice. Annual billing costs ten months.</p>',
        '', where=f)
t = rep(t, '</article></div><div class="offer-grid">', '</article></div>' + EN_NOTE + '<div class="offer-grid">', where=f)
t = cut_section(t, 'id="pricing"', f)
assert 'id="pricing"' not in t
open(f, 'w', encoding='utf-8').write(t)
print('homepage EN done')

# ---------------------------------------------------------------- 3+4. products pages
EN_TITLE = 'Smart Solutions | ERP, Spaces, Workforce &amp; Events'
EN_DESC = ('Systems from ذكاء ZAKAA for sales and inventory, workforce analytics, '
           'space management and Arabic event organisation.')
AR_TITLE = 'حلولنا الذكية | أنظمة ERP وإدارة أعمال — ذكاء ZAKAA'
AR_DESC = ('أنظمة من ذكاء ZAKAA للمبيعات والمخزون، وتحليلات فرق العمل، '
           'وإدارة المساحات، وتنظيم الفعاليات بالعربية.')

OLD_EN_TITLE = 'ذكاء ZAKAA Software Products | ERP360, WorkTracker &amp; More'
OLD_EN_DESC = ('Four software systems from ذكاء ZAKAA: ERP360 for sales, inventory and accounting, '
               'WorkTracker, YourSpace and Liqaa for Arabic event management.')
OLD_AR_TITLE = 'منتجاتنا | أنظمة ERP وإدارة أعمال — ذكاء ZAKAA'
OLD_AR_DESC = ('أربعة أنظمة من ذكاء ZAKAA: ERP360 للمبيعات والمخزون والمحاسبة من 1,490 ج.م شهريًا، '
               'وWorkTracker، وYourSpace للمساحات، ولقاء Liqaa لتسجيل الفعاليات.')

OLD_H1_EN = 'Engineered for Scale. Designed for Simplicity.'
OLD_H1_AR = 'منتجات ذكاء: ERP360 وWorkTracker وYourSpace ولقاء'
OLD_LEAD_EN = ('Four dedicated software systems for retail operations, workforce performance, '
               'physical spaces, and Arabic event journeys.')
OLD_LEAD_AR = ('أربعة أنظمة متخصصة لإدارة العمليات والمبيعات، وتحليلات فرق العمل، '
               'وإدارة المساحات والاشتراكات، وتنظيم الفعاليات بالعربية.')
NEW_H1_EN = 'Smart Solutions'
NEW_H1_AR = 'حلولنا الذكية'
NEW_LEAD_EN = ('Dedicated systems for operations and sales, workforce analytics, '
               'spaces and subscriptions, and Arabic event management.')

BODY_OLD = ('data-title-en="Our Products" data-title-ar="منتجاتنا" '
            'data-description-en="Focused software for business operations, spaces and events." '
            'data-description-ar="برمجيات متخصصة لتشغيل الأعمال وإدارة المساحات والفعاليات."')
BODY_NEW = ('data-title-en="Smart Solutions" data-title-ar="حلولنا الذكية" '
            'data-description-en="Systems from ZAKAA for sales and inventory, workforce analytics, space management and Arabic event organisation." '
            'data-description-ar="أنظمة من ذكاء ZAKAA للمبيعات والمخزون، وتحليلات فرق العمل، وإدارة المساحات، وتنظيم الفعاليات بالعربية."')

# English page
f = 'src/site/pages/products.html'
t = open(f, encoding='utf-8').read()
t = rep(t, BODY_OLD, BODY_NEW, where=f)
t = rep(t, f'<title>{OLD_EN_TITLE}</title>', f'<title>{EN_TITLE}</title>', where=f)
t = rep(t, f'content="{OLD_EN_TITLE}"', f'content="{EN_TITLE}"', count=2, where=f)  # og + twitter title
t = rep(t, f'content="{OLD_EN_DESC}"', f'content="{EN_DESC}"', count=3, where=f)   # meta + og + twitter description
t = rep(t, f'data-en="{OLD_H1_EN}" data-ar="{OLD_H1_AR}">{OLD_H1_EN}</h1>',
        f'data-en="{NEW_H1_EN}" data-ar="{NEW_H1_AR}">{NEW_H1_EN}</h1>', where=f)
t = rep(t, f'data-en="{OLD_LEAD_EN}" data-ar="{OLD_LEAD_AR}">{OLD_LEAD_EN}</p>',
        f'data-en="{NEW_LEAD_EN}" data-ar="{OLD_LEAD_AR.replace("أربعة أنظمة متخصصة", "أنظمة متخصصة")}">{NEW_LEAD_EN}</p>', where=f)
t = rep(t, '"name":"Our Products"', '"name":"Smart Solutions"', where=f)
t = rep(t, '"numberOfItems":5,', '', where=f)
t = rep(t, '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/dalili"}',
        '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/dalili"},'
        '{"@type":"ListItem","position":6,"name":"AutoStop","url":"https://zakaa-ai.net/autostop"}', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products EN done')

# Arabic page
f = 'src/site/pages/ar/products.html'
t = open(f, encoding='utf-8').read()
t = rep(t, BODY_OLD, BODY_NEW, where=f)
t = rep(t, f'<title>{OLD_AR_TITLE}</title>', f'<title>{AR_TITLE}</title>', where=f)
t = rep(t, f'content="{OLD_AR_TITLE}"', f'content="{AR_TITLE}"', count=2, where=f)
t = rep(t, f'content="{OLD_AR_DESC}"', f'content="{AR_DESC}"', count=3, where=f)
t = rep(t, f'data-en="{OLD_H1_EN}" data-ar="{OLD_H1_AR}">{OLD_H1_AR}</h1>',
        f'data-en="{NEW_H1_EN}" data-ar="{NEW_H1_AR}">{NEW_H1_AR}</h1>', where=f)
t = rep(t, f'data-en="{OLD_LEAD_EN}" data-ar="{OLD_LEAD_AR}">{OLD_LEAD_AR}</p>',
        f'data-en="{NEW_LEAD_EN}" data-ar="{OLD_LEAD_AR.replace("أربعة أنظمة متخصصة", "أنظمة متخصصة")}">{OLD_LEAD_AR.replace("أربعة أنظمة متخصصة", "أنظمة متخصصة")}</p>', where=f)
t = rep(t, '"name":"Our Products"', '"name":"Smart Solutions"', where=f)
t = rep(t, '"numberOfItems":5,', '', where=f)
t = rep(t, '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/ar/dalili"}',
        '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/ar/dalili"},'
        '{"@type":"ListItem","position":6,"name":"AutoStop","url":"https://zakaa-ai.net/ar/autostop"}', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products AR done')

# ---------------------------------------------------------------- 4. pricing page metadata
f = 'src/site/pages/ar/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, f'<title>{OLD_AR_TITLE}</title>', '<title>الأسعار والباقات | ذكاء ZAKAA</title>', where=f)
t = rep(t, f'content="{OLD_AR_TITLE}"', 'content="الأسعار والباقات | ذكاء ZAKAA"', count=2, where=f)
t = rep(t, f'content="{OLD_AR_DESC}"', 'content="أسعار البداية المعلنة لمنتجات ذكاء ZAKAA بالجنيه المصري، غير شاملة ضريبة القيمة المضافة."', count=3, where=f)
t = rep(t, 'data-description-ar="أسعار البداية المعلنة لـERP360 وWorkTracker وYourSpace ولقاء Liqaa وAutoStop بالجنيه المصري."',
        'data-description-ar="أسعار البداية المعلنة لمنتجات ذكاء ZAKAA بالجنيه المصري، غير شاملة ضريبة القيمة المضافة."', where=f)
t = rep(t, 'data-title-ar="الباقات والأسعار لكل المنتجات"', 'data-title-ar="الأسعار والباقات"', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing AR metadata done')

f = 'src/site/pages/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, 'content="Published starting prices for ERP360, WorkTracker, YourSpace, Liqaa and AutoStop, in Egyptian pounds."',
        'content="Published starting prices for ZAKAA products in Egyptian pounds, excluding VAT (14%)."', count=3, where=f)
t = rep(t, 'data-description-en="Published starting prices for ERP360, WorkTracker, YourSpace, Liqaa and AutoStop, in Egyptian pounds."',
        'data-description-en="Published starting prices for ZAKAA products in Egyptian pounds, excluding VAT (14%)."', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing EN metadata done')
