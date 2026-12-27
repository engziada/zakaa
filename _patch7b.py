def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:80]!r}, found {n}'
    return t.replace(old, new)

TRABEZA = '''
    <div class="spec-box" data-slug="trabeza">
      <span class="bento-badge"><span class="" data-en="RESTAURANTS · GUEST RETENTION" data-ar="مطاعم · ولاء الضيوف">مطاعم · ولاء الضيوف</span></span>
      <h3>Trabeza</h3>
      <p><span class="" data-en="From one scan to a repeat guest: a QR code on the table opens a guest journey on the web, with no app to install and no login, and the restaurant reviews it before it goes live." data-ar="من مسح واحد لعميل دائم: كود QR على الترابيزة يفتح رحلة ضيف على الويب، من غير تطبيق ومن غير تسجيل دخول، والمطعم بيراجعها قبل النشر.">من مسح واحد لعميل دائم: كود QR على الترابيزة يفتح رحلة ضيف على الويب، من غير تطبيق ومن غير تسجيل دخول، والمطعم بيراجعها قبل النشر.</span></p>
      <ul class="spec-list">
        <li><span class="" data-en="Short sign-up: name, number and birthday in under half a minute" data-ar="تسجيل قصير: اسم ورقم وتاريخ ميلاد في أقل من نص دقيقة">تسجيل قصير: اسم ورقم وتاريخ ميلاد في أقل من نص دقيقة</span></li>
        <li><span class="" data-en="A menu assistant that answers ingredient and allergy questions from the restaurant's own menu" data-ar="مساعد منيو بيرد على أسئلة المكوّنات والحساسية من منيو المطعم نفسه">مساعد منيو بيرد على أسئلة المكوّنات والحساسية من منيو المطعم نفسه</span></li>
        <li><span class="" data-en="Visit-based rewards and timed messages: a win-back reminder, a birthday, a return offer" data-ar="مكافآت بالزيارات ورسائل في وقتها: تذكير بعد غياب، وعيد ميلاد، وعرض رجوع">مكافآت بالزيارات ورسائل في وقتها: تذكير بعد غياب، وعيد ميلاد، وعرض رجوع</span></li>
        <li><span class="" data-en="Product status: demo and plan, no production version yet" data-ar="حالة المنتج: ديمو وخطة، من غير نسخة إنتاج">حالة المنتج: ديمو وخطة، من غير نسخة إنتاج</span></li>
      </ul>
    </div>
'''

AUTOSTOP = '''    <div class="spec-box" data-slug="autostop">
      <span class="bento-badge"><span class="" data-en="COMMUNITY CARPOOL" data-ar="مشاوير مشتركة">مشاوير مشتركة</span></span>
      <h3><a href="/ar/autostop">AutoStop</a></h3>
      <p><span class="" data-en="A community carpool coordination app for Madinaty: drivers share a planned route and time window, riders search for routes near both ends of their journey, and the pickup is arranged in a request-linked chat." data-ar="تطبيق تنسيق مشاوير لمجتمع مدينتي: السايق بينشر مساره ووقته، والراكب بيدوّر على مسار قريب من أول رحلته وآخرها، والاتفاق على نقطة اللمّ في شات مرتبط بالطلب.">تطبيق تنسيق مشاوير لمجتمع مدينتي: السايق بينشر مساره ووقته، والراكب بيدوّر على مسار قريب من أول رحلته وآخرها، والاتفاق على نقطة اللمّ في شات مرتبط بالطلب.</span></p>
      <ul class="spec-list">
        <li><span class="" data-en="Route matching: a pickup within 800 m of the route, and 1 to 3 seats on each trip" data-ar="مطابقة المسار: استلام في نطاق ٨٠٠ متر من المسار، ومن مقعد لثلاثة في الرحلة">مطابقة المسار: استلام في نطاق ٨٠٠ متر من المسار، ومن مقعد لثلاثة في الرحلة</span></li>
        <li><span class="" data-en="Saved places: home, work, the club and up to 10 places in total" data-ar="أماكن محفوظة: البيت والشغل والنادي، وحتى ١٠ أماكن">أماكن محفوظة: البيت والشغل والنادي، وحتى ١٠ أماكن</span></li>
        <li><span class="" data-en="An SOS button that reaches emergency contacts and 122 / 123" data-ar="زر SOS بيوصل جهات الطوارئ و١٢٢ / ١٢٣">زر SOS بيوصل جهات الطوارئ و١٢٢ / ١٢٣</span></li>
      </ul>
      <a class="btn" href="/ar/autostop"><span class="" data-en="What AutoStop is ↗" data-ar="أوتو ستوب: إيه هو ↗">أوتو ستوب: إيه هو ↗</span></a>
    </div>
'''

f = 'src/site/pages/ar/products.html'
t = open(f, encoding='utf-8').read()

anchor = '''      <a class="btn" href="/ar/gathering"><span class="" data-en="View Liqaa Technical Specs ↗" data-ar="الباقات والأسعار لـ لقاء ↗">الباقات والأسعار لـ لقاء ↗</span></a>
    </div>
'''
t = rep(t, anchor, anchor + TRABEZA, where=f)

t = rep(t, 'id="in-development"', 'id="mobile-apps"', where=f)
t = rep(t, '<h2 class="" data-en="IN DEVELOPMENT" data-ar="قيد التطوير">قيد التطوير</h2>',
        '<h2 class="" data-en="MOBILE APPS" data-ar="برامج الموبايل">برامج الموبايل</h2>', where=f)
t = rep(t, '<p class="" data-en="A product being built now. No price and no launch date yet." data-ar="منتج بيتعمل دلوقتي. لسه مفيش له سعر ولا موعد إطلاق.">منتج بيتعمل دلوقتي. لسه مفيش له سعر ولا موعد إطلاق.</p>',
        '<p class="" data-en="Mobile apps from ZAKAA for the community and the city." data-ar="تطبيقات موبايل من ذكاء للمجتمع والمدينة.">تطبيقات موبايل من ذكاء للمجتمع والمدينة.</p>', where=f)

dalili = '''      <a class="btn" href="/ar/dalili"><span class="" data-en="Dalili: what it is and where it stands ↗" data-ar="دليلي: إيه هو ووصل لفين ↗">دليلي: إيه هو ووصل لفين ↗</span></a>
    </div>
'''
t = rep(t, dalili, dalili + AUTOSTOP, where=f)
open(f, 'w', encoding='utf-8').write(t)
print('products AR grid updated')
