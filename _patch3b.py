def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:70]!r}, found {n}'
    return t.replace(old, new)

Q = '\\"'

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
NEW_LEAD_AR = OLD_LEAD_AR.replace('أربعة أنظمة متخصصة', 'أنظمة متخصصة')
NEW_H1_EN = 'Smart Solutions'
NEW_H1_AR = 'حلولنا الذكية'
NEW_LEAD_EN = ('Dedicated systems for operations and sales, workforce analytics, '
               'spaces and subscriptions, and Arabic event management.')

BODY_OLD = ('data-title-en=' + Q + 'Our Products' + Q + ' data-title-ar=' + Q + 'منتجاتنا' + Q + ' '
            'data-description-en=' + Q + 'Focused software for business operations, spaces and events.' + Q + ' '
            'data-description-ar=' + Q + 'برمجيات متخصصة لتشغيل الأعمال وإدارة المساحات والفعاليات.' + Q)
BODY_NEW = ('data-title-en=' + Q + 'Smart Solutions' + Q + ' data-title-ar=' + Q + 'حلولنا الذكية' + Q + ' '
            'data-description-en=' + Q + 'Systems from ZAKAA for sales and inventory, workforce analytics, space management and Arabic event organisation.' + Q + ' '
            'data-description-ar=' + Q + 'أنظمة من ذكاء ZAKAA للمبيعات والمخزون، وتحليلات فرق العمل، وإدارة المساحات، وتنظيم الفعاليات بالعربية.' + Q)

# ---- English products page
f = 'src/site/pages/products.html'
t = open(f, encoding='utf-8').read()
t = rep(t, BODY_OLD, BODY_NEW, where=f)
t = rep(t, '<title>' + OLD_EN_TITLE + '</title>', '<title>' + EN_TITLE + '</title>', where=f)
t = rep(t, 'content="' + OLD_EN_TITLE + '"', 'content="' + EN_TITLE + '"', count=2, where=f)
t = rep(t, 'content="' + OLD_EN_DESC + '"', 'content="' + EN_DESC + '"', count=3, where=f)
t = rep(t, 'data-en="' + OLD_H1_EN + '" data-ar="' + OLD_H1_AR + '">' + OLD_H1_EN + '</h1>',
        'data-en="' + NEW_H1_EN + '" data-ar="' + NEW_H1_AR + '">' + NEW_H1_EN + '</h1>', where=f)
t = rep(t, 'data-en="' + OLD_LEAD_EN + '" data-ar="' + OLD_LEAD_AR + '">' + OLD_LEAD_EN + '</p>',
        'data-en="' + NEW_LEAD_EN + '" data-ar="' + NEW_LEAD_AR + '">' + NEW_LEAD_EN + '</p>', where=f)
t = rep(t, '"name":"Our Products"', '"name":"Smart Solutions"', where=f)
t = rep(t, '"numberOfItems":5,', '', where=f)
t = rep(t, '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/dalili"}',
        '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/dalili"},'
        '{"@type":"ListItem","position":6,"name":"AutoStop","url":"https://zakaa-ai.net/autostop"}', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products EN done')

# ---- Arabic products page
f = 'src/site/pages/ar/products.html'
t = open(f, encoding='utf-8').read()
t = rep(t, BODY_OLD, BODY_NEW, where=f)
t = rep(t, '<title>' + OLD_AR_TITLE + '</title>', '<title>' + AR_TITLE + '</title>', where=f)
t = rep(t, 'content="' + OLD_AR_TITLE + '"', 'content="' + AR_TITLE + '"', count=2, where=f)
t = rep(t, 'content="' + OLD_AR_DESC + '"', 'content="' + AR_DESC + '"', count=3, where=f)
t = rep(t, 'data-en="' + OLD_H1_EN + '" data-ar="' + OLD_H1_AR + '">' + OLD_H1_AR + '</h1>',
        'data-en="' + NEW_H1_EN + '" data-ar="' + NEW_H1_AR + '">' + NEW_H1_AR + '</h1>', where=f)
t = rep(t, 'data-en="' + OLD_LEAD_EN + '" data-ar="' + OLD_LEAD_AR + '">' + OLD_LEAD_AR + '</p>',
        'data-en="' + NEW_LEAD_EN + '" data-ar="' + NEW_LEAD_AR + '">' + NEW_LEAD_AR + '</p>', where=f)
t = rep(t, '"name":"Our Products"', '"name":"Smart Solutions"', where=f)
t = rep(t, '"numberOfItems":5,', '', where=f)
t = rep(t, '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/ar/dalili"}',
        '{"@type":"ListItem","position":5,"name":"Dalili","url":"https://zakaa-ai.net/ar/dalili"},'
        '{"@type":"ListItem","position":6,"name":"AutoStop","url":"https://zakaa-ai.net/ar/autostop"}', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products AR done')

# ---- pricing page metadata
AR_P_DESC_OLD = 'أسعار البداية المعلنة لـERP360 وWorkTracker وYourSpace ولقاء Liqaa وAutoStop بالجنيه المصري.'
AR_P_DESC_NEW = 'أسعار البداية المعلنة لمنتجات ذكاء ZAKAA بالجنيه المصري، غير شاملة ضريبة القيمة المضافة.'
EN_P_DESC_OLD = 'Published starting prices for ERP360, WorkTracker, YourSpace, Liqaa and AutoStop, in Egyptian pounds.'
EN_P_DESC_NEW = 'Published starting prices for ZAKAA products in Egyptian pounds, excluding VAT (14%).'

f = 'src/site/pages/ar/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, '<title>' + OLD_AR_TITLE + '</title>', '<title>الأسعار والباقات | ذكاء ZAKAA</title>', where=f)
t = rep(t, 'content="' + OLD_AR_TITLE + '"', 'content="الأسعار والباقات | ذكاء ZAKAA"', count=2, where=f)
t = rep(t, 'content="' + OLD_AR_DESC + '"', 'content="' + AR_P_DESC_NEW + '"', count=3, where=f)
t = rep(t, 'data-description-ar=' + Q + AR_P_DESC_OLD + Q, 'data-description-ar=' + Q + AR_P_DESC_NEW + Q, where=f)
t = rep(t, 'data-title-ar=' + Q + 'الباقات والأسعار لكل المنتجات' + Q, 'data-title-ar=' + Q + 'الأسعار والباقات' + Q, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing AR metadata done')

f = 'src/site/pages/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, 'content="' + EN_P_DESC_OLD + '"', 'content="' + EN_P_DESC_NEW + '"', count=3, where=f)
t = rep(t, 'data-description-en=' + Q + EN_P_DESC_OLD + Q, 'data-description-en=' + Q + EN_P_DESC_NEW + Q, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing EN metadata done')
