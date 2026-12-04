"""Build the two comparison pages (EN + AR) from the product-page chrome.

Run: python3 scripts/build_comparison_pages.py
Writes employee-monitoring-arabic-interface.html, event-registration-egypt-prices.html
and their /ar twins. Does not touch the sitemap.
"""
from pathlib import Path
import re, html, json

R = Path(__file__).resolve().parents[1]
esc = lambda s: html.escape(str(s), quote=True)
SOCIALS = ["https://www.youtube.com/@ZAKAA-AI-Net", "https://www.tiktok.com/@zakaa.tech",
           "https://www.instagram.com/zakaa.ai.net2026/",
           "https://www.linkedin.com/in/muhammad-ziada-ba6a75450"]

def t(en, ar, tag="span", cls=""):
    return f'<{tag} class="{cls}" data-en="{esc(en)}" data-ar="{esc(ar)}">{esc(en)}</{tag}>'

def para(en, ar, cls=""):
    return t(en, ar, "p", cls)

def h2(en, ar):
    return t(en, ar, "h2")

def ul(items, cls="plain-list"):
    lis = "".join("<li>" + t(e, a) + "</li>" for e, a in items)
    return f'<ul class="{cls}">{lis}</ul>'

def facts(items):
    return '<div class="fact-strip">' + "".join("<div>" + t(e, a) + "</div>" for e, a in items) + "</div>"

def table(headers, rows):
    th = "".join('<th scope="col">' + t(e, a) + "</th>" for e, a in headers)
    body = ""
    for label, cells in rows:
        body += '<tr><th scope="row">' + t(*label) + "</th>" + "".join("<td>" + t(e, a) + "</td>" for e, a in cells) + "</tr>"
    return ('<div class="compare-wrap"><table class="compare-table"><thead><tr>' + th + "</tr></thead><tbody>"
            + body + "</tbody></table></div>")

def sources(items):
    lis = "".join('<li><a href="' + u + '" rel="noopener" target="_blank">' + esc(label) + "</a> &mdash; " + t(e, a) + "</li>"
                  for u, label, (e, a) in items)
    return '<ul class="plain-list">' + lis + "</ul>"

def faq_html(items):
    return "".join('<div class="faq-item"><h3>' + t(q[0], q[1], "h3") + "</h3>" + para(a[0], a[1]) + "</div>"
                   for q, a in items)

def section(inner, cls="wrap"):
    return f'<section class="{cls}">' + inner + "</section>"

# ------------------------------------------------------------------ page A
A_SLUG = "employee-monitoring-arabic-interface"
A_TITLE = ("Employee monitoring with an Arabic interface: WorkTracker vs Insightful, ActivTrak, Hubstaff and Teramind",
           "متابعة نشاط الموظفين بواجهة عربية: WorkTracker مقابل Insightful وActivTrak وHubstaff وTeramind")
A_DESC = ("Compare employee monitoring tools for Arabic-speaking teams in Egypt: WorkTracker from EGP 149 per device, "
          "against Insightful, ActivTrak, Hubstaff and Teramind, with the published prices and where each one is stated.",
          "مقارنة أدوات متابعة نشاط الموظفين للفرق العربية في مصر: WorkTracker من 149 ج.م للجهاز مقابل Insightful وActivTrak "
          "وHubstaff وTeramind، بالأسعار المنشورة ومصدر كل رقم.")
A_FAQ = [
    (("Does WorkTracker have an Arabic interface?", "هل WorkTracker بواجهة عربية؟"),
     ("Yes. The admin dashboard and the reports are in Arabic, and support runs on WhatsApp in Arabic. That is the reason this "
      "page exists: the tools we compare it with do not state an Arabic interface on the pricing pages we read.",
      "نعم. لوحة الإدارة والتقارير بالعربي، والدعم على واتساب بالعربي. وده سبب الصفحة دي: الأدوات اللي بنقارنها بيها "
      "مش بتذكر واجهة عربية في صفحات أسعارها اللي قريناها.")),
    (("How does the price compare with the others?", "السعر مقارنة بالآخرين إيه؟"),
     ("WorkTracker starts at EGP 149 per device per month, or EGP 1,490 per device per year, in EGP. The others publish in dollars "
      "except Teramind, which localises to EGP: Insightful from $8 per seat per month billed annually, ActivTrak from about $10 "
      "per worker per month, Hubstaff from $4.99 per seat per month, Teramind from E£740 per seat per month billed annually.",
      "WorkTracker من 149 ج.م للجهاز شهريًا، أو 1,490 ج.م للجهاز سنويًا، بالجنيه المصري. الباقي بينشر بالدولار ما عدا Teramind "
      "اللي بيعرض بالجنيه: Insightful من 8 دولار للمقعد شهريًا بالدفع السنوي، وActivTrak من حوالي 10 دولار للعامل شهريًا، "
      "وHubstaff من 4.99 دولار للمقعد شهريًا، وTeramind من 740 ج.م للمقعد شهريًا بالدفع السنوي.")),
    (("Can we try it before paying?", "نقدر نجرّبه قبل الدفع؟"),
     ("We run a seven-day demo on your own devices and your own data, arranged by contact. There is no self-serve trial link, and no "
      "credit card is needed to start the conversation.",
      "بنعمل تجربة سبعة أيام على أجهزتك وبياناتك، بالتنسيق المباشر. مفيش رابط تجربة ذاتية، ومش مطلوب كارت للبدء في الكلام.")),
]

A_TABLE_HEAD = [("", ""), ("WorkTracker", "WorkTracker"), ("Insightful", "Insightful"), ("ActivTrak", "ActivTrak"),
                ("Hubstaff", "Hubstaff"), ("Teramind", "Teramind")]
A_ROWS = [
    (("Published price", "السعر المنشور"),
     [("EGP 149 / device / month, or EGP 1,490 / device / year", "149 ج.م للجهاز شهريًا أو 1,490 ج.م للجهاز سنويًا"),
      ("$8 / seat / month billed annually, $10 monthly; Insights $24 / seat / month with a 50-seat minimum",
       "8 دولار للمقعد شهريًا بالدفع السنوي، و10 دولار شهريًا؛ وباقة Insights بـ24 دولار للمقعد بحد أدنى 50 مقعدًا"),
      ("Free up to 3 people; paid tiers about $10, $15 and $17 / worker / month billed annually, plus $4 for AI Insights",
       "مجاني حتى 3 أفراد؛ والباقات المدفوعة حوالي 10 و15 و17 دولار للعامل شهريًا بالدفع السنوي، و+4 دولار لمزايا AI Insights"),
      ("$4.99 Starter, $7.50 Grow, $10 Team, $25 Enterprise / seat / month", "4.99 دولار Starter و7.50 Grow و10 Team و25 Enterprise للمقعد شهريًا"),
      ("E£740 Starter, E£1,480 UAM, E£1,728 DLP / seat / month billed annually", "740 ج.م Starter و1,480 UAM و1,728 DLP للمقعد شهريًا بالدفع السنوي")]),
    (("Currency on the price page", "العملة في صفحة السعر"),
     [("EGP", "جنيه مصري"), ("USD", "دولار"), ("USD", "دولار"), ("USD", "دولار"), ("EGP", "جنيه مصري")]),
    (("Minimum commitment", "أقل التزام"),
     [("One device, monthly or annual", "جهاز واحد، شهري أو سنوي"),
      ("The Insights tier needs 50 seats and annual billing", "باقة Insights بتحتاج 50 مقعدًا ودفع سنوي"),
      ("The free plan is limited to 3 people", "الخطة المجانية محدودة بـ3 أفراد"),
      ("2-seat minimum on Starter, Grow and Team", "حد أدنى مقعدين في Starter وGrow وTeam"),
      ("Prices shown are billed annually, 8% saving", "الأسعار المعروضة بالدفع السنوي بخصم 8%")]),
    (("Arabic interface stated", "واجهة عربية مذكورة"),
     [("Yes: Arabic dashboard and Arabic reports", "نعم: لوحة وتقارير بالعربي"),
      ("Not stated on the pricing page we read", "غير مذكورة في صفحة السعر اللي قريناها"),
      ("Not stated on the pricing page we read", "غير مذكورة في صفحة السعر اللي قريناها"),
      ("Not stated on the pricing page we read", "غير مذكورة في صفحة السعر اللي قريناها"),
      ("Not stated on the pricing page we read", "غير مذكورة في صفحة السعر اللي قريناها")]),
    (("Ways to start", "طرق البدء"),
     [("Seven-day demo on your own data, by contact", "تجربة سبعة أيام على بياناتك، بالتنسيق المباشر"),
      ("Free trial offered on the pricing page", "تجربة مجانية معروضة في صفحة السعر"),
      ("Free plan for up to 3 people", "خطة مجانية حتى 3 أفراد"),
      ("14-day free trial", "تجربة مجانية 14 يومًا"),
      ("Free trial offered on the pricing page", "تجربة مجانية معروضة في صفحة السعر")]),
]
A_SOURCES = [
    ("https://www.insightful.io/pricing", "insightful.io/pricing",
     ("Plan prices, monthly and annual, and the 50-seat minimum on Insights.", "أسعار الباقات الشهرية والسنوية وحد 50 مقعدًا في Insights.")),
    ("https://www.activtrak.com/pricing/", "activtrak.com/pricing",
     ("Free plan for 3 people, the paid tier prices and the $4 AI Insights add-on.", "الخطة المجانية لـ3 أفراد وأسعار الباقات و+4 دولار لمزايا AI Insights.")),
    ("https://hubstaff.com/pricing", "hubstaff.com/pricing",
     ("Starter, Grow, Team and Enterprise prices and the 2-seat minimum.", "أسعار Starter وGrow وTeam وEnterprise والحد الأدنى مقعدين.")),
    ("https://www.teramind.co/services/price/", "teramind.co/services/price",
     ("Starter, UAM and DLP prices shown in EGP with annual billing.", "أسعار Starter وUAM وDLP بالجنيه المصري بالدفع السنوي.")),
]

def page_a_main(lang):
    ar = lang == "ar"
    def pick(pair):
        return pair[1] if ar else pair[0]
    out = []
    out.append('<section class="product-intro wrap">')
    out.append(t(pick(("COMPARISON", "مقارنة")), pick(("COMPARISON", "مقارنة")), "p", "eyebrow"))
    out.append(t(pick(A_TITLE), pick(A_TITLE), "h1"))
    out.append(para(
        "Workforce analytics tools are built in English first and priced in dollars. WorkTracker is built for Arabic-speaking teams in "
        "Egypt: an Arabic dashboard and Arabic reports, a light Windows agent, cloud or your own server, and a price published in EGP.",
        "أدوات تحليلات فرق العمل بتتبني بالإنجليزي الأول وبتتسعّر بالدولار. WorkTracker مبني للفرق العربية في مصر: لوحة وتقارير "
        "بالعربي، وتطبيق ويندوز خفيف، وسحابي أو على سيرفرك، وسعر منشور بالجنيه المصري."))
    out.append(facts([("Arabic dashboard and reports", "لوحة وتقارير بالعربي"),
                      ("Windows agent, low resource use", "تطبيق ويندوز خفيف"),
                      ("Cloud or your own server", "سحابي أو على سيرفرك"),
                      ("From EGP 149 / device / month", "من 149 ج.م للجهاز شهريًا")]))
    out.append("</section>")
    out.append(section(h2("The short answer", "الإجابة المختصرة") + ul([
        ("WorkTracker is the only tool in this table that publishes an Arabic interface and a price in EGP on its own page.",
         "WorkTracker هو الأداة الوحيدة في الجدول اللي بتذكر واجهة عربية وسعر بالجنيه في صفحتها."),
        ("Insightful, ActivTrak and Hubstaff publish in dollars. Teramind localises its page to EGP. None of the four states an Arabic "
         "interface on the pricing page we read, so ask them directly before you assume one.",
         "Insightful وActivTrak وHubstaff بينشروا بالدولار، وTeramind بيعرض صفحته بالجنيه. ولا واحد من الأربعة ذكر واجهة عربية في "
         "صفحة السعر اللي قريناها، فاسألهم مباشرة قبل ما تفترض."),
        ("If you are comparing on price alone, do the arithmetic per device per month: WorkTracker is EGP 149, and the dollar prices "
         "above are per seat, so the exchange rate and the seat count both move the number.",
         "لو المقارنة على السعر لوحده، احسبها للجهاز في الشهر: WorkTracker بـ149 ج.م، والأسعار بالدولار فوق للمقعد، فسعر الصرف "
         "وعدد المقاعد بيتحركوا الرقم."),
    ])))
    out.append(section(h2("Side by side", "جنب لجنب") + table(A_TABLE_HEAD, A_ROWS)))
    out.append(section(h2("Where these numbers come from", "مصادر الأرقام") + sources(A_SOURCES) + para(
        "Prices and plan names are what those pages published on 4 December 2026. We did not buy or test these products; we read "
        "their pricing pages. Vendors change prices and limits, so confirm with the vendor before you commit. Where a page did not "
        "state an Arabic interface we wrote that it did not state one, rather than assume.",
        "الأسعار وأسماء الباقات هي اللي كانت منشورة على الصفحات دي في 4 ديسمبر 2026. إحنا مقرناش ولا جربنا المنتجات دي؛ قرينا "
        "صفحات أسعارها. الشركات بتغيّر الأسعار والحدود، فاتأكد من المورّد قبل الالتزام. ولو صفحة مذكرتش واجهة عربية بنكتب إنها "
        "مذكرتش، مش بنفترض.")))
    out.append(section(h2("Questions we get asked", "أسئلة بتتكرر") + faq_html([(q, a) for q, a in A_FAQ])))
    return "".join(out)

# ------------------------------------------------------------------ page B
B_SLUG = "event-registration-egypt-prices"
B_TITLE = ("Event registration in Egypt with published prices: Liqaa vs Hadath, Tick8 / Sara Events and Eventbrite",
           "تسجيل الفعاليات في مصر بأسعار منشورة: لقاء Liqaa مقابل حَدَث وTick8 وSara Events وEventbrite")
B_DESC = ("Which event platforms in Egypt publish a price? Liqaa publishes EGP 9,900 per event for up to 300 guests. We compare it "
          "with Hadath, Tick8 / Sara Events and Eventbrite, and show exactly what each one publishes.",
          "مين منصات الفعاليات في مصر بتنشر سعرها؟ لقاء Liqaa بتنشر 9,900 ج.م للفعالية حتى 300 ضيف. بنقارنها بحَدَث وTick8 وSara "
          "Events وEventbrite، وبنوضح كل واحدة بتنشر إيه بالظبط.")
B_FAQ = [
    (("How much does Liqaa cost?", "لقاء Liqaa بكام؟"),
     ("EGP 9,900 per event for up to 300 guests, one payment per event. That covers the branded Arabic registration page, QR badges on "
      "WhatsApp or email, check-in from up to two phones, an attendance report and the live draw.",
      "9,900 ج.م للفعالية حتى 300 ضيف، دفعة واحدة لكل فعالية. بيشمل صفحة تسجيل عربية بهوية الفعالية، وبطاقات QR على واتساب أو "
      "الإيميل، وتسجيل حضور من جهازين، وتقرير حضور، والسحب المباشر.")),
    (("Why do the other platforms not show a price?", "ليه المنصات التانية مش بتعرض سعر؟"),
     ("Hadath explains on its pricing page that it does not publish a fixed price because a 300-guest event is not a 30,000-guest "
      "event. Tick8 and Sara Events ask you to request a quote. Eventbrite charges a percentage of each paid ticket instead of a flat "
      "fee, so its cost depends on your ticket revenue.",
      "حَدَث بتوضح في صفحة أسعارها إنها مش بتنشر سعر ثابت لأن فعالية بـ300 زائر مش زي فعالية بـ30 ألف. وTick8 وSara Events "
      "بتطلب منك طلب عرض سعر. وEventbrite بتاخد نسبة من كل تذكرة مدفوعة بدل مبلغ ثابت، فتكلفتها بتعتمد على إيراد التذاكر.")),
    (("Can we try it before paying?", "نقدر نجرّبه قبل الدفع؟"),
     ("We run a seven-day demo on your own event data, arranged by contact. No self-serve trial link, and no card needed to talk to us.",
      "بنعمل تجربة سبعة أيام على بيانات فعاليتك، بالتنسيق المباشر. مفيش رابط تجربة ذاتية، ومش مطلوب كارت للكلام معانا.")),
]
B_TABLE_HEAD = [("", ""), ("Liqaa", "لقاء Liqaa"), ("Hadath", "حَدَث"), ("Tick8 / Sara Events", "Tick8 وSara Events"),
                ("Eventbrite", "Eventbrite")]
B_ROWS = [
    (("Published price", "السعر المنشور"),
     [("EGP 9,900 per event, up to 300 guests", "9,900 ج.م للفعالية حتى 300 ضيف"),
      ("None. The pricing page explains that it does not publish a fixed price and asks you to request a quote",
       "لا يوجد. صفحة الأسعار بتوضح إنها مش بتنشر سعر ثابت وبتطلب منك طلب عرض سعر"),
      ("None on tick8.co or saraevent.com. Both ask you to request a quote", "لا يوجد على tick8.co ولا saraevent.com. الاتنين بيطلبا عرض سعر"),
      ("A per-ticket fee instead of a flat price: 3.7% + $1.79 per paid ticket and 2.9% payment processing per order; "
       "Eventbrite Pro from $15 / month",
       "عمولة على كل تذكرة بدل سعر ثابت: 3.7% + 1.79 دولار لكل تذكرة مدفوعة، و2.9% معالجة دفع لكل طلب؛ وEventbrite Pro من 15 دولار شهريًا")]),
    (("Currency on the page we read", "العملة في الصفحة اللي قريناها"),
     [("EGP", "جنيه مصري"), ("Quote, no price shown", "عرض سعر، من غير رقم"), ("Quote, no price shown", "عرض سعر، من غير رقم"), ("USD", "دولار")]),
    (("What you are paying for", "بتدفع مقابل إيه"),
     [("One event, one payment, up to 300 guests", "فعالية واحدة بدفعة واحدة حتى 300 ضيف"),
      ("A scope agreed per event in the quote", "نطاق متفق عليه لكل فعالية في عرض السعر"),
      ("A scope agreed per event in the quote", "نطاق متفق عليه لكل فعالية في عرض السعر"),
      ("A share of every paid ticket, so the cost grows with ticket revenue", "نسبة من كل تذكرة مدفوعة، فالتكلفة بتزيد مع إيراد التذاكر")]),
    (("Arabic registration page", "صفحة تسجيل عربية"),
     [("Yes, Arabic and RTL, with the event's own branding", "نعم، عربي وRTL بهوية الفعالية"),
      ("Arabic site; we did not test the registration flow", "الموقع عربي؛ وإحنا مجربناش مسار التسجيل"),
      ("Arabic site (saraevent.com/ar); we did not test the registration flow", "الموقع عربي (saraevent.com/ar)؛ وإحنا مجربناش مسار التسجيل"),
      ("Not stated on the fee page we read", "غير مذكورة في صفحة العمولة اللي قريناها")]),
    (("Ways to start", "طرق البدء"),
     [("Seven-day demo on your own event data, by contact", "تجربة سبعة أيام على بيانات فعاليتك، بالتنسيق المباشر"),
      ("Request a quote", "طلب عرض سعر"),
      ("Request a quote", "طلب عرض سعر"),
      ("Free for free events; per-ticket fee on paid tickets", "مجاني للفعاليات المجانية؛ وعمولة على التذاكر المدفوعة")]),
]
B_SOURCES = [
    ("https://hadath.events/pricing/", "hadath.events/pricing",
     ("States that no single price fits every event and asks for a quote.", "بتوضح إن مفيش سعر واحد يناسب كل فعالية وبتطلب عرض سعر.")),
    ("https://tick8.co/", "tick8.co",
     ("No price list on the site; ticketing and check-in services by enquiry.", "مفيش قائمة أسعار على الموقع؛ خدمات التذاكر وتسجيل الحضور بالتواصل.")),
    ("https://saraevent.com/ar/", "saraevent.com/ar",
     ("Arabic ticketing page under Sara Communications; quote requested.", "صفحة تذاكر عربية تحت Sara Communications؛ الأسعار بعرض سعر.")),
    ("https://www.eventbrite.com/organizer/pricing/", "eventbrite.com/organizer/pricing",
     ("Per-ticket service fee plus payment processing; Pro from $15 per month.", "عمولة لكل تذكرة زائد معالجة الدفع؛ وPro من 15 دولار شهريًا.")),
]

def page_b_main(lang):
    ar = lang == "ar"
    def pick(pair):
        return pair[1] if ar else pair[0]
    out = []
    out.append('<section class="product-intro wrap">')
    out.append(t("COMPARISON", "مقارنة", "p", "eyebrow"))
    out.append(t(pick(B_TITLE), pick(B_TITLE), "h1"))
    out.append(para(
        "Most event platforms in the region answer a price question with \"request a quote\". Liqaa publishes one: EGP 9,900 per event "
        "for up to 300 guests, with an Arabic registration page, QR badges on WhatsApp, check-in from a phone camera and a live draw.",
        "أغلب منصات الفعاليات في المنطقة بترد على سؤال السعر بـ«اطلب عرض سعر». لقاء Liqaa بتنشر السعر: 9,900 ج.م للفعالية حتى 300 "
        "ضيف، مع صفحة تسجيل عربية، وبطاقات QR على واتساب، وتسجيل حضور بكاميرا الموبايل، وسحب مباشر."))
    out.append(facts([("Arabic registration page, RTL", "صفحة تسجيل عربية وRTL"),
                      ("QR badge by WhatsApp or email", "بطاقة QR على واتساب أو الإيميل"),
                      ("Check-in from a phone camera", "تسجيل حضور بكاميرا الموبايل"),
                      ("EGP 9,900 per event, up to 300 guests", "9,900 ج.م للفعالية حتى 300 ضيف")]))
    out.append("</section>")
    out.append(section(h2("The short answer", "الإجابة المختصرة") + ul([
        ("Liqaa is the only platform in this table that publishes a price in EGP on its own site: one event, one payment, up to 300 guests.",
         "لقاء Liqaa هي المنصة الوحيدة في الجدول اللي بتنشر سعر بالجنيه على موقعها: فعالية واحدة، دفعة واحدة، حتى 300 ضيف."),
        ("Hadath, Tick8 and Sara Events price by quote, which is fine for large or unusual events and hard when you are budgeting a "
         "300-person conference next month.",
         "حَدَث وTick8 وSara Events بتسعّر بعرض سعر، وده مناسب للفعاليات الكبيرة أو غير المعتادة وصعب لما بتكون بتحسب ميزانية "
         "مؤتمر 300 شخص الشهر الجاي."),
        ("Eventbrite does publish a price, but as a percentage of each paid ticket plus payment processing, so the total depends on your "
         "ticket revenue and on the country schedule that applies to you.",
         "Eventbrite بتنشر سعر فعلًا، لكن كنسبة من كل تذكرة مدفوعة زائد معالجة الدفع، فالإجمالي بيعتمد على إيراد تذاكرك وعلى جدول "
         "الرسوم الخاص ببلدك."),
    ])))
    out.append(section(h2("Side by side", "جنب لجنب") + table(B_TABLE_HEAD, B_ROWS)))
    out.append(section(h2("Where these numbers come from", "مصادر الأرقام") + sources(B_SOURCES) + para(
        "Everything above was read on 4 December 2026. We did not test the other platforms; we read what they publish. Eventbrite's fee "
        "schedule differs by country and currency, and the figures above are from the schedule its organizer pricing page showed us, so "
        "check the fee that applies to your country before you budget.",
        "كل اللي فوق مقروء في 4 ديسمبر 2026. إحنا مجربناش المنصات التانية؛ قرينا اللي بتنشره. جدول رسوم Eventbrite بيختلف حسب "
        "البلد والعملة، والأرقام فوق من الجدول اللي صفحة أسعار المنظمين عرضته، فاتأكد من الرسوم اللي تنطبق على بلدك قبل الميزانية.")))
    out.append(section(h2("Questions we get asked", "أسئلة بتتكرر") + faq_html([(q, a) for q, a in B_FAQ])))
    return "".join(out)

# ------------------------------------------------------------------ assembly
def build(slug, template_path, lang, title, desc, main_html, faq_items, crumb_name):
    s = (R / template_path).read_text(encoding="utf-8")
    base = "https://zakaa-ai.net/" + slug
    base_ar = "https://zakaa-ai.net/ar/" + slug
    full_title = title + " | ذكاء ZAKAA"
    s = re.sub(r"<title>.*?</title>", "<title>" + esc(full_title) + "</title>", s, count=1)
    s = re.sub(r'(<meta name="description" id="meta-description" content=")[^"]*"', lambda m: m.group(1) + esc(desc) + '"', s, count=1)
    for attr in ['property="og:title"', 'name="twitter:title"']:
        s = re.sub(r"<meta " + attr + r' content="[^"]*">', '<meta ' + attr + ' content="' + esc(full_title) + '">', s, count=1)
    for attr in ['property="og:description"', 'name="twitter:description"']:
        s = re.sub(r"<meta " + attr + r' content="[^"]*">', '<meta ' + attr + ' content="' + esc(desc) + '">', s, count=1)
    s = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="' + base + '">', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="' + base + '">', s, count=1)
    s = re.sub(r'<link rel="alternate" hreflang="en" href="[^"]*">', '<link rel="alternate" hreflang="en" href="' + base + '">', s, count=1)
    s = re.sub(r'<link rel="alternate" hreflang="ar" href="[^"]*">', '<link rel="alternate" hreflang="ar" href="' + base_ar + '">', s, count=1)
    s = re.sub(r'<link rel="alternate" hreflang="x-default" href="[^"]*">', '<link rel="alternate" hreflang="x-default" href="' + base + '">', s, count=1)
    s = re.sub(r'data-title-en="[^"]*"', 'data-title-en="' + esc(title) + '"', s, count=1)
    s = re.sub(r'data-description-en="[^"]*"', 'data-description-en="' + esc(desc) + '"', s, count=1)
    # main content up to the contact band
    i = s.index('<main id="main">') + len('<main id="main">')
    j = s.index('<section class="contact-band"')
    s = s[:i] + main_html + s[j:]
    # schema
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": "https://zakaa-ai.net/#organization", "name": "ذكاء ZAKAA",
         "alternateName": ["ذكاء", "ZAKAA", "Zaka2", "Zaka"], "url": "https://zakaa-ai.net/",
         "telephone": "+201026655008", "logo": "https://zakaa-ai.net/assets/brand-original.webp",
         "sameAs": SOCIALS},
        {"@type": "WebPage", "name": title, "description": desc, "url": base,
         "isPartOf": {"@type": "WebSite", "name": "ذكاء ZAKAA", "url": "https://zakaa-ai.net/"},
         "publisher": {"@type": "Organization", "name": "ذكاء ZAKAA", "url": "https://zakaa-ai.net/",
                       "telephone": "+201026655008", "logo": "https://zakaa-ai.net/assets/brand-original.webp",
                       "sameAs": SOCIALS},
         "@id": base + "#webpage", "breadcrumb": {"@id": base + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": base + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ذكاء ZAKAA", "item": "https://zakaa-ai.net/"},
            {"@type": "ListItem", "position": 2, "name": "Products", "item": "https://zakaa-ai.net/products"},
            {"@type": "ListItem", "position": 3, "name": crumb_name, "item": base}]},
        {"@type": "FAQPage", "@id": base + "#faq", "mainEntity": [
            {"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": a[0]}} for q, a in faq_items]},
    ]}
    ld = '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + "</script>"
    s = re.sub(r'<script type="application/ld\+json">.*?</script>', ld, s, count=1, flags=re.S)
    out = R / (slug + ".html" if lang == "en" else "ar/" + slug + ".html")
    out.write_text(s, encoding="utf-8")
    print("wrote", out.relative_to(R))

build(A_SLUG, "worktracker.html", "en", A_TITLE[0], A_DESC[0], page_a_main("en"), A_FAQ, "Employee monitoring with an Arabic interface")
build(A_SLUG, "ar/worktracker.html", "ar", A_TITLE[1], A_DESC[1], page_a_main("ar"), A_FAQ, "متابعة نشاط الموظفين بواجهة عربية")
build(B_SLUG, "gathering.html", "en", B_TITLE[0], B_DESC[0], page_b_main("en"), B_FAQ, "Event registration in Egypt with published prices")
build(B_SLUG, "ar/gathering.html", "ar", B_TITLE[1], B_DESC[1], page_b_main("ar"), B_FAQ, "تسجيل الفعاليات في مصر بأسعار منشورة")
