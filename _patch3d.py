def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:70]!r}, found {n}'
    return t.replace(old, new)

Q = '\\"'

OLD_P_TITLE = 'أسعار وباقات ERP360 وWorkTracker وYourSpace ولقاء | ذكاء ZAKAA'
NEW_P_TITLE = 'الأسعار والباقات | ذكاء ZAKAA'
OLD_P_DESC = 'أسعار البداية المعلنة لـERP360 وWorkTracker وYourSpace ولقاء Liqaa وAutoStop بالجنيه المصري.'
NEW_P_DESC = 'أسعار البداية المعلنة لمنتجات ذكاء ZAKAA بالجنيه المصري، غير شاملة ضريبة القيمة المضافة.'
EN_P_DESC_OLD = 'Published starting prices for ERP360, WorkTracker, YourSpace, Liqaa and AutoStop, in Egyptian pounds.'
EN_P_DESC_NEW = 'Published starting prices for ZAKAA products in Egyptian pounds, excluding VAT (14%).'

f = 'src/site/pages/ar/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, '<title>' + OLD_P_TITLE + '</title>', '<title>' + NEW_P_TITLE + '</title>', where=f)
t = rep(t, 'content="' + OLD_P_TITLE + '"', 'content="' + NEW_P_TITLE + '"', count=2, where=f)
t = rep(t, 'content="' + OLD_P_DESC + '"', 'content="' + NEW_P_DESC + '"', count=3, where=f)
t = rep(t, 'data-description-ar=' + Q + OLD_P_DESC + Q, 'data-description-ar=' + Q + NEW_P_DESC + Q, where=f)
t = rep(t, 'data-title-ar=' + Q + 'الباقات والأسعار لكل المنتجات' + Q, 'data-title-ar=' + Q + 'الأسعار والباقات' + Q, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing AR metadata done')

f = 'src/site/pages/pricing.html'
t = open(f, encoding='utf-8').read()
t = rep(t, 'content="' + EN_P_DESC_OLD + '"', 'content="' + EN_P_DESC_NEW + '"', count=3, where=f)
t = rep(t, 'data-description-en=' + Q + EN_P_DESC_OLD + Q, 'data-description-en=' + Q + EN_P_DESC_NEW + Q, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('pricing EN metadata done')
