import urllib.parse

def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:80]!r}, found {n}'
    return t.replace(old, new)

TRIAL_EN = 'Hello ZAKAA, I would like a trial of ERP360. Name: ____ | Company: ____ | Email: ____'
TRIAL_HREF = '{{wa}}?text=' + urllib.parse.quote(TRIAL_EN, safe='')

TRIAL_BUTTON = (
    '<a class="btn outline" href="' + TRIAL_HREF + '" data-contact data-kind="trial" data-request="ERP360">'
    '<span class="" data-en="Request a trial ↗" data-ar="اطلب تجربة ↗">'
)
TRIAL_EN_SPAN = TRIAL_BUTTON + 'Request a trial ↗</span></a>'
TRIAL_AR_SPAN = TRIAL_BUTTON + 'اطلب تجربة ↗</span></a>'

QUOTE_EN_OLD = ('<span class="" data-en="Ask for a quote ↗" data-ar="اطلب عرض سعر ↗">Ask for a quote ↗</span></a></div>')
QUOTE_AR_OLD = ('<span class="" data-en="Ask for a quote ↗" data-ar="اطلب عرض سعر ↗">اطلب عرض سعر ↗</span></a></div>')

f = 'src/site/pages/erp360.html'
t = open(f, encoding='utf-8').read()
t = rep(t, QUOTE_EN_OLD, QUOTE_EN_OLD[:-len('</div>')] + TRIAL_EN_SPAN + '</div>', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('trial button added', f)

f = 'src/site/pages/ar/erp360.html'
t = open(f, encoding='utf-8').read()
t = rep(t, QUOTE_AR_OLD, QUOTE_AR_OLD[:-len('</div>')] + TRIAL_AR_SPAN + '</div>', where=f)
open(f, 'w', encoding='utf-8').write(t)
print('trial button added', f)

# ---------------------------------------------------------------- products grid
TRABEZA_EN = '''
    <div class="spec-box" data-slug="trabeza">
      <span class="bento-badge"><span class="" data-en="RESTAURANTS · GUEST RETENTION" data-ar="مطاعم · ولاء الضيوف">RESTAURANTS · GUEST RETENTION</span></span>
      <h3>Trabeza</h3>
      <p><span class="" data-en="From one scan to a repeat guest: a QR code on the table opens a guest journey on the web, with no app to install and no login, and the restaurant reviews it before it goes live." data-ar="من مسح واحد لعميل دائم: كود QR على الترابيزة يفتح رحلة ضيف على الويب، من غير تطبيق ومن غير تسجيل دخول، والمطعم بيراجعها قبل النشر.">From one scan to a repeat guest: a QR code on the table opens a guest journey on the web, with no app to install and no login, and the restaurant reviews it before it goes live.</span></p>
      <ul class="spec-list">
        <li><span class="" data-en="Short sign-up: name, number and birthday in under half a minute" data-ar="تسجيل قصير: اسم ورقم وتاريخ ميلاد في أقل من نص دقيقة">Short sign-up: name, number and birthday in under half a minute</span></li>
        <li><span class="" data-en="A menu assistant that answers ingredient and allergy questions from the restaurant's own menu" data-ar="مساعد منيو بيرد على أسئلة المكوّنات والحساسية من منيو المطعم نفسه">A menu assistant that answers ingredient and allergy questions from the restaurant's own menu</span></li>
        <li><span class="" data-en="Visit-based rewards and timed messages: a win-back reminder, a birthday, a return offer" data-ar="مكافآت بالزيارات ورسائل في وقتها: تذكير بعد غياب، وعيد ميلاد، وعرض رجوع">Visit-based rewards and timed messages: a win-back reminder, a birthday, a return offer</span></li>
        <li><span class="" data-en="Product status: demo and plan, no production version yet" data-ar="حالة المنتج: ديمو وخطة، من غير نسخة إنتاج">Product status: demo and plan, no production version yet</span></li>
      </ul>
    </div>
'''

AUTOSTOP_EN = '''    <div class="spec-box" data-slug="autostop">
      <span class="bento-badge"><span class="" data-en="COMMUNITY CARPOOL" data-ar="مشاوير مشتركة">COMMUNITY CARPOOL</span></span>
      <h3><a href="/autostop">AutoStop</a></h3>
      <p><span class="" data-en="A community carpool coordination app for Madinaty: drivers share a planned route and time window, riders search for routes near both ends of their journey, and the pickup is arranged in a request-linked chat." data-ar="تطبيق تنسيق مشاوير لمجتمع مدينتي: السايق بينشر مساره ووقته، والراكب بيدوّر على مسار قريب من أول رحلته وآخرها، والاتفاق على نقطة اللمّ في شات مرتبط بالطلب.">A community carpool coordination app for Madinaty: drivers share a planned route and time window, riders search for routes near both ends of their journey, and the pickup is arranged in a request-linked chat.</span></p>
      <ul class="spec-list">
        <li><span class="" data-en="Route matching: a pickup within 800 m of the route, and 1 to 3 seats on each trip" data-ar="مطابقة المسار: استلام في نطاق ٨٠٠ متر من المسار، ومن مقعد لثلاثة في الرحلة">Route matching: a pickup within 800 m of the route, and 1 to 3 seats on each trip</span></li>
        <li><span class="" data-en="Saved places: home, work, the club and up to 10 places in total" data-ar="أماكن محفوظة: البيت والشغل والنادي، وحتى ١٠ أماكن">Saved places: home, work, the club and up to 10 places in total</span></li>
        <li><span class="" data-en="An SOS button that reaches emergency contacts and 122 / 123" data-ar="زر SOS بيوصل جهات الطوارئ و١٢٢ / ١٢٣">An SOS button that reaches emergency contacts and 122 / 123</span></li>
      </ul>
      <a class="btn" href="/autostop"><span class="" data-en="What AutoStop is ↗" data-ar="أوتو ستوب: إيه هو ↗">What AutoStop is ↗</span></a>
    </div>
'''

# English products page
f = 'src/site/pages/products.html'
t = open(f, encoding='utf-8').read()
anchor = '''      <a class="btn" href="/gathering"><span class="" data-en="Packages and prices for Liqaa ↗" data-ar="المواصفات الفنية لـ لقاء ↗">Packages and prices for Liqaa ↗</span></a>
    </div>
'''
t = rep(t, anchor, anchor + TRABEZA_EN, where=f)
t = rep(t, 'id="in-development"', 'id="mobile-apps"', where=f)
t = rep(t, '<h2 class="" data-en="IN DEVELOPMENT" data-ar="قيد التطوير">IN DEVELOPMENT</h2>',
        '<h2 class="" data-en="MOBILE APPS" data-ar="برامج الموبايل">MOBILE APPS</h2>', where=f)
t = rep(t, '<p class="" data-en="A product being built now. No price and no launch date yet." data-ar="منتج بيتعمل دلوقتي. لسه مفيش له سعر ولا موعد إطلاق.">A product being built now. No price and no launch date yet.</p>',
        '<p class="" data-en="Mobile apps from ZAKAA for the community and the city." data-ar="تطبيقات موبايل من ذكاء للمجتمع والمدينة.">Mobile apps from ZAKAA for the community and the city.</p>', where=f)
dalili_en = '''      <a class="btn" href="/dalili"><span class="" data-en="Dalili: what it is and where it stands ↗" data-ar="دليلي: إيه هو ووصل لفين ↗">Dalili: what it is and where it stands ↗</span></a>
    </div>
'''
t = rep(t, dalili_en, dalili_en + AUTOSTOP_EN, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products EN grid updated')

# Arabic products page
TRABEZA_AR = TRABEZA_EN.replace('>From one scan to a repeat guest: a QR code on the table opens a guest journey on the web, with no app to install and no login, and the restaurant reviews it before it goes live.</span>',
                                '>من مسح واحد لعميل دائم: كود QR على الترابيزة يفتح رحلة ضيف على الويب، من غير تطبيق ومن غير تسجيل دخول، والمطعم بيراجعها قبل النشر.</span>')
for en, ar in (
    ('>Short sign-up: name, number and birthday in under half a minute</span>', '>تسجيل قصير: اسم ورقم وتاريخ ميلاد في أقل من نص دقيقة</span>'),
    ('>A menu assistant that answers ingredient and allergy questions from the restaurant\'s own menu</span>', '>مساعد منيو بيرد على أسئلة المكوّنات والحساسية من منيو المطعم نفسه</span>'),
    ('>Visit-based rewards and timed messages: a win-back reminder, a birthday, a return offer</span>', '>مكافآت بالزيارات ورسائل في وقتها: تذكير بعد غياب، وعيد ميلاد، وعرض رجوع</span>'),
    ('>Product status: demo and plan, no production version yet</span>', '>حالة المنتج: ديمو وخطة، من غير نسخة إنتاج</span>'),
    ('>RESTAURANTS · GUEST RETENTION</span>', '>مطاعم · ولاء الضيوف</span>'),
):
    TRABEZA_AR = TRABEZA_AR.replace(en, ar)

AUTOSTOP_AR = AUTOSTOP_EN
for en, ar in (
    ('>COMMUNITY CARPOOL</span>', '>مشاوير مشتركة</span>'),
    ('>A community carpool coordination app for Madinaty: drivers share a planned route and time window, riders search for routes near both ends of their journey, and the pickup is arranged in a request-linked chat.</span>',
     '>تطبيق تنسيق مشاوير لمجتمع مدينتي: السايق بينشر مساره ووقته، والراكب بيدوّر على مسار قريب من أول رحلته وآخرها، والاتفاق على نقطة اللمّ في شات مرتبط بالطلب.</span>'),
    ('>Route matching: a pickup within 800 m of the route, and 1 to 3 seats on each trip</span>',
     '>مطابقة المسار: استلام في نطاق ٨٠٠ متر من المسار، ومن مقعد لثلاثة في الرحلة</span>'),
    ('>Saved places: home, work, the club and up to 10 places in total</span>',
     '>أماكن محفوظة: البيت والشغل والنادي، وحتى ١٠ أماكن</span>'),
    ('>An SOS button that reaches emergency contacts and 122 / 123</span>',
     '>زر SOS بيوصل جهات الطوارئ و١٢٢ / ١٢٣</span>'),
    ('>What AutoStop is ↗</span>', '>أوتو ستوب: إيه هو ↗</span>'),
):
    AUTOSTOP_AR = AUTOSTOP_AR.replace(en, ar)

f = 'src/site/pages/ar/products.html'
t = open(f, encoding='utf-8').read()
anchor = '''      <a class="btn" href="/gathering"><span class="" data-en="Packages and prices for Liqaa ↗" data-ar="المواصفات الفنية لـ لقاء ↗">المواصفات الفنية لـ لقاء ↗</span></a>
    </div>
'''
t = rep(t, anchor, anchor + TRABEZA_AR, where=f)
t = rep(t, 'id="in-development"', 'id="mobile-apps"', where=f)
t = rep(t, '<h2 class="" data-en="IN DEVELOPMENT" data-ar="قيد التطوير">قيد التطوير</h2>',
        '<h2 class="" data-en="MOBILE APPS" data-ar="برامج الموبايل">برامج الموبايل</h2>', where=f)
t = rep(t, '<p class="" data-en="A product being built now. No price and no launch date yet." data-ar="منتج بيتعمل دلوقتي. لسه مفيش له سعر ولا موعد إطلاق.">منتج بيتعمل دلوقتي. لسه مفيش له سعر ولا موعد إطلاق.</p>',
        '<p class="" data-en="Mobile apps from ZAKAA for the community and the city." data-ar="تطبيقات موبايل من ذكاء للمجتمع والمدينة.">تطبيقات موبايل من ذكاء للمجتمع والمدينة.</p>', where=f)
dalili_ar = '''      <a class="btn" href="/ar/dalili"><span class="" data-en="Dalili: what it is and where it stands ↗" data-ar="دليلي: إيه هو ووصل لفين ↗">دليلي: إيه هو ووصل لفين ↗</span></a>
    </div>
'''
t = rep(t, dalili_ar, dalili_ar + AUTOSTOP_AR, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products AR grid updated')
