"""Product buying-page content: YourSpace, Liqaa and AutoStop."""

F = lambda en, ar: (en, ar)

P = {}

P["yourspace"] = dict(
    h1=("YourSpace", "YourSpace — حجوزات وباقات واشتراكات"),
    eyebrow=F("SPACES, PACKAGES & SUBSCRIPTIONS", "المساحات والباقات والاشتراكات"),
    lead=F(
        "Bookings, packages and recurring subscriptions for institutes, clubs and co-working spaces: rooms, members, renewals, invoices and attendance in one place.",
        "حجوزات وباقات واشتراكات متكررة للمعاهد والنوادي ومساحات العمل: قاعات وأعضاء وتجديدات وفواتير وحضور في مكان واحد.",
    ),
    price_from=F("From EGP 2,900 / month", "من 2,900 ج.م / شهر"),
    facts=[
        F("One calendar for rooms, slots and equipment", "تقويم واحد للقاعات والمواعيد والمعدات"),
        F("Package and subscription engine", "محرك باقات واشتراكات"),
        F("Invoices and collections in EGP", "فواتير وتحصيل بالجنيه"),
        F("Arabic interface, cloud or your server", "واجهة عربية، سحابي أو على سيرفرك"),
    ],
    who_title=F("Who it is for", "المنتج ده لمين"),
    who=[
        F("Training institutes and learning centres selling packages of sessions", "معاهد تدريب ومراكز تعليمية بتبيع باقات حصص"),
        F("Clubs and academies with memberships and renewals", "نوادي وأكاديميات عندها عضويات وتجديدات"),
        F("Co-working spaces renting desks and meeting rooms", "مساحات عمل مشتركة بتأجر مكاتب وقاعات اجتماعات"),
    ],
    outcomes_title=F("What changes in your week", "اللي بيتغير في شغلك"),
    outcomes=[
        F("No double-booked room, and no booking lost in a WhatsApp group", "مفيش قاعة محجوزة مرتين ولا حجز ضايع في جروب واتساب"),
        F("Renewals and grace periods run themselves", "التجديدات وفترات السماح بتمشي لوحدها"),
        F("One invoice per member, collections visible", "فاتورة لكل عضو والتحصيل واضح"),
        F("Attendance and usage per member, not per sheet", "حضور واستخدام لكل عضو مش شيتات"),
    ],
    packages_title=F("Packages and prices", "الباقات والأسعار"),
    packages=[
        dict(
            name=F("Studio", "Studio"),
            price=F("EGP 2,900", "2,900 ج.م"),
            per=F("per month, one location", "شهريًا لموقع واحد"),
            annual=F("EGP 29,000 per year (two months free)", "29,000 ج.م سنويًا (شهرين مجانًا)"),
            features=[
                F("Up to 300 members", "حتى 300 عضو"),
                F("Room and slot calendar", "تقويم القاعات والمواعيد"),
                F("Packages and prices", "الباقات والأسعار"),
                F("Invoices and receipts", "فواتير وإيصالات"),
                F("Arabic WhatsApp support", "دعم واتساب بالعربي"),
            ],
        ),
        dict(
            name=F("Growth", "Growth"),
            price=F("EGP 5,900", "5,900 ج.م"),
            per=F("per month, up to 3 locations", "شهريًا حتى 3 مواقع"),
            annual=F("EGP 59,000 per year (two months free)", "59,000 ج.م سنويًا (شهرين مجانًا)"),
            featured=True,
            features=[
                F("Up to 1,000 members", "حتى 1,000 عضو"),
                F("Everything in Studio", "كل حاجة في Studio"),
                F("Recurring subscriptions with grace periods", "اشتراكات متكررة بفترات سماح"),
                F("Attendance and check-in per session", "حضور وتسجيل لكل حصة"),
                F("Staff roles and permissions", "صلاحيات للموظفين"),
                F("Setup and data import included", "الإعداد واستيراد البيانات مشمولين"),
            ],
        ),
        dict(
            name=F("Enterprise", "Enterprise"),
            price=F("From EGP 11,900", "من 11,900 ج.م"),
            per=F("per month", "شهريًا"),
            annual=F("Annual contract, quoted with scope", "عقد سنوي بعرض سعر حسب النطاق"),
            features=[
                F("Unlimited locations and members", "مواقع وأعضاء بلا حد"),
                F("Everything in Growth", "كل حاجة في Growth"),
                F("REST API and webhooks", "REST API وWebhooks"),
                F("Custom reports and exports", "تقارير وتصدير مخصص"),
                F("On-premise option and SLA", "خيار محلي واتفاقية مستوى خدمة"),
            ],
        ),
    ],
    price_note=F(
        "Prices are in Egyptian pounds, excluding VAT, per month unless stated. Annual billing costs ten months. Extra location on Growth: EGP 1,500 per month.",
        "الأسعار بالجنيه المصري، غير شاملة ضريبة القيمة المضافة، وشهرية إلا لو مكتوب غير كده. الدفع السنوي بقيمة عشرة شهور. موقع إضافي على Growth: 1,500 ج.م شهريًا.",
    ),
    compare_title=F("How YourSpace compares", "YourSpace مقابل السوق"),
    compare_head=[
        F("", ""),
        F("YourSpace", "YourSpace"),
        F("OfficeRnD Flex", "OfficeRnD Flex"),
        F("Nexudus", "Nexudus"),
    ],
    compare_rows=[
        dict(label=F("Arabic interface", "الواجهة العربية"), cells=[
            F("Native, full RTL", "أصلية وRTL كامل"),
            F("Not advertised on their site", "غير معلنة على موقعهم"),
            F("Not advertised on their site", "غير معلنة على موقعهم"),
        ]),
        dict(label=F("Deployment", "التشغيل"), cells=[
            F("Cloud or on-premise", "سحابي أو محلي"),
            F("Cloud", "سحابي"),
            F("Cloud", "سحابي"),
        ]),
        dict(label=F("Published price", "السعر المعلن"), cells=[
            F("From EGP 2,900 / month for 300 members", "من 2,900 ج.م/شهر لـ300 عضو"),
            F("From USD 99 / month, annual billing", "من 99 دولار شهريًا بالدفع السنوي"),
            F("From USD 349 / month per location", "من 349 دولار شهريًا لكل موقع"),
        ]),
        dict(label=F("Support", "الدعم"), cells=[
            F("Arabic, WhatsApp", "عربي على واتساب"),
            F("English, email and chat", "إنجليزي، إيميل وشات"),
            F("English, email and screen sharing", "إنجليزي، إيميل ومشاركة شاشة"),
        ]),
        dict(label=F("Priced per", "طريقة التسعير"), cells=[
            F("Location and members", "الموقع وعدد الأعضاء"),
            F("Location and members", "الموقع وعدد الأعضاء"),
            F("Location and active users", "الموقع والمستخدمين النشطين"),
        ]),
    ],
    compare_note=F(
        "Competitor details from officernd.com/pricing/flex and nexudus.com/coworking-pricing, read on 4 December 2026. Prices change; check before quoting.",
        "بيانات المنافسين من officernd.com/pricing/flex وnexudus.com/coworking-pricing بتاريخ 4 ديسمبر 2026. الأسعار بتتغير، راجعها قبل أي عرض.",
    ),
    addons_title=F("Add-ons", "إضافات"),
    addons=[
        F("Extra location on Growth: EGP 1,500 per month", "موقع إضافي على Growth: 1,500 ج.م شهريًا"),
        F("Member mobile portal: quoted per case", "بوابة موبايل للأعضاء: بعرض سعر"),
        F("Door or turnstile integration: quoted per site", "ربط بوابة أو بوابات دخول: بعرض سعر لكل موقع"),
        F("Data migration from an old system: quoted per case", "نقل بيانات من نظام قديم: بعرض سعر"),
    ],
    faq=[
        dict(q=F("Does it handle packages of sessions?", "بيتعامل مع باقات الحصص؟"), a=F(
            "Yes. A member buys a package with a number of sessions or a time window, and the system deducts attendance, shows what is left and reminds before it expires.",
            "أيوه. العضو بيشتري باقة بعدد حصص أو بمدة، والنظام بيخصم الحضور وبيوضح المتبقي وبيذكّر قبل الانتهاء.",
        )),
        dict(q=F("Can we take payment in EGP?", "بنقدر نحصّل بالجنيه؟"), a=F(
            "Yes. Invoices are issued in EGP and collections are recorded against the member. Card and wallet collection is set up during onboarding through a payment provider you choose.",
            "أيوه. الفواتير بتصدر بالجنيه والتحصيل بيتسجل على العضو. تحصيل الكارت والمحفظة بيتم إعداده وقت التشغيل عبر مزوّد دفع تختاره.",
        )),
        dict(q=F("What if a member freezes or cancels?", "لو العضو جمّد أو ألغى؟"), a=F(
            "Freezes and cancellations follow the rules you set: grace days, freeze limits and proration. The system applies them and keeps the history.",
            "التجميد والإلغاء بيمشوا على القواعد اللي تحددها: أيام السماح وحدود التجميد والتقسيم. النظام بيطبقها وبيحفظ السجل.",
        )),
        dict(q=F("How long does setup take?", "الإعداد بياخد وقت قد إيه؟"), a=F(
            "A single location with up to 300 members is usually live in about a week, including package setup and data import.",
            "الموقع الواحد حتى 300 عضو عادة بيبقى شغال في حوالي أسبوع، بما فيهم إعداد الباقات واستيراد البيانات.",
        )),
    ],
    meta=F(
        "YourSpace by ZAKAA: bookings, packages and subscriptions for institutes, clubs and co-working spaces in Egypt. Arabic interface, from EGP 2,900 per month.",
        "YourSpace من ذكاء ZAKAA: حجوزات وباقات واشتراكات للمعاهد والنوادي ومساحات العمل في مصر. واجهة عربية، من 2,900 ج.م شهريًا.",
    ),
)

P["gathering"] = dict(
    h1=("Liqaa", "لقاء Liqaa — منصة الفعاليات"),
    eyebrow=F("ARABIC EVENT PLATFORM", "منصة فعاليات عربية"),
    lead=F(
        "Liqaa runs the Arabic event journey end to end: a branded registration page, QR badges on WhatsApp, camera check-in, attendance reports and a live prize draw.",
        "لقاء Liqaa بتدير رحلة الفعالية بالعربي من الأول للآخر: صفحة تسجيل بهوية الفعالية، بطاقات QR على واتساب، تسجيل حضور بالكاميرا، تقارير حضور، وسحب جوائز مباشر.",
    ),
    price_from=F("From EGP 9,900 / event", "من 9,900 ج.م / فعالية"),
    facts=[
        F("Arabic registration pages, RTL", "صفحات تسجيل عربية وRTL"),
        F("QR badges by WhatsApp and email", "بطاقات QR على واتساب والإيميل"),
        F("Check-in from a phone camera", "تسجيل حضور بكاميرا الموبايل"),
        F("Live draw on screen", "سحب مباشر على الشاشة"),
    ],
    who_title=F("Who it is for", "المنتج ده لمين"),
    who=[
        F("Conference and exhibition organisers in Egypt and the Gulf", "منظمي مؤتمرات ومعارض في مصر والخليج"),
        F("Companies running annual events, launches and staff days", "شركات بتعمل فعاليات سنوية وإطلاق منتجات ويوم للفريق"),
        F("Universities, associations and communities with large guest lists", "جامعات وجمعيات ومجتمعات عندها قوائم ضيوف كبيرة"),
    ],
    outcomes_title=F("What changes on event day", "اللي بيتغير يوم الفعالية"),
    outcomes=[
        F("Registration closes with a clean guest list, not a spreadsheet mess", "التسجيل بيتقفل بقائمة ضيوف نضيفة مش شيتات متلخبطة"),
        F("Badges arrive on WhatsApp before the guest asks", "البطاقة بتوصل على واتساب قبل ما الضيف يسأل"),
        F("Check-in moves faster with a phone camera instead of paper lists", "تسجيل الحضور أسرع بكاميرا الموبايل بدل قوائم ورق"),
        F("The draw runs live on screen, with a recorded result", "السحب بيتم مباشر على الشاشة بنتيجة مسجلة"),
    ],
    packages_title=F("Packages and prices", "الباقات والأسعار"),
    packages=[
        dict(
            name=F("Event", "Event"),
            price=F("EGP 9,900", "9,900 ج.م"),
            per=F("per event, up to 300 guests", "للفعالية حتى 300 ضيف"),
            annual=F("One event, one payment", "فعالية واحدة بدفعة واحدة"),
            features=[
                F("Branded Arabic registration page", "صفحة تسجيل عربية بهوية الفعالية"),
                F("QR badge by WhatsApp or email", "بطاقة QR على واتساب أو الإيميل"),
                F("Check-in from up to 2 phones", "تسجيل حضور من جهازين"),
                F("Attendance report after the event", "تقرير حضور بعد الفعالية"),
                F("Setup call before the event", "مكالمة إعداد قبل الفعالية"),
            ],
        ),
        dict(
            name=F("Event Plus", "Event Plus"),
            price=F("EGP 19,900", "19,900 ج.م"),
            per=F("per event, up to 1,000 guests", "للفعالية حتى 1,000 ضيف"),
            annual=F("One event, one payment", "فعالية واحدة بدفعة واحدة"),
            featured=True,
            features=[
                F("Everything in Event", "كل حاجة في Event"),
                F("Live prize draw on screen", "سحب جوائز مباشر على الشاشة"),
                F("Excel guest list import", "استيراد قائمة الضيوف من Excel"),
                F("Up to 6 check-in devices", "حتى 6 أجهزة تسجيل حضور"),
                F("Custom fields and guest categories", "حقول مخصصة وفئات للضيوف"),
                F("On-site support in Cairo and Giza", "دعم ميداني في القاهرة والجيزة"),
            ],
        ),
        dict(
            name=F("Annual organiser", "منظم سنوي"),
            price=F("EGP 59,000", "59,000 ج.م"),
            per=F("per year, up to 6,000 registrations", "سنويًا حتى 6,000 تسجيل"),
            annual=F("Unlimited events within the registration pool", "فعاليات غير محدودة داخل رصيد التسجيلات"),
            features=[
                F("Everything in Event Plus", "كل حاجة في Event Plus"),
                F("Unlimited events", "فعاليات غير محدودة"),
                F("Reusable event templates", "قوالب فعاليات قابلة لإعادة الاستخدام"),
                F("Three events with an on-site team", "ثلاث فعاليات بفريق ميداني"),
                F("Priority support on event days", "دعم أولوية أيام الفعاليات"),
            ],
        ),
        dict(
            name=F("White-label", "وايت ليبل"),
            price=F("From EGP 150,000", "من 150,000 ج.م"),
            per=F("per year", "سنويًا"),
            annual=F("Quoted with scope", "بعرض سعر حسب النطاق"),
            features=[
                F("Your own domain and brand", "دومين وهوية باسمك"),
                F("API and webhooks", "API وWebhooks"),
                F("On-premise or private cloud", "محلي أو سحابة خاصة"),
                F("Multi-tenant for several clients", "متعدد العملاء"),
            ],
        ),
    ],
    price_note=F(
        "Prices are in Egyptian pounds, excluding VAT. Registrations above the package limit: EGP 15 each. Badge printing and on-site staff are quoted per event.",
        "الأسعار بالجنيه المصري، غير شاملة ضريبة القيمة المضافة. التسجيلات الزيادة عن حد الباقة: 15 ج.م لكل تسجيل. طباعة البطاقات والفريق الميداني بعرض سعر لكل فعالية.",
    ),
    compare_title=F("How Liqaa compares", "لقاء Liqaa مقابل السوق"),
    compare_head=[
        F("", ""),
        F("Liqaa", "لقاء Liqaa"),
        F("Frontiers", "Frontiers"),
        F("evenclo", "evenclo"),
    ],
    compare_rows=[
        dict(label=F("Arabic-first registration", "تسجيل عربي أولًا"), cells=[
            F("Arabic pages, RTL, Arabic forms", "صفحات عربية وRTL ونماذج عربية"),
            F("11 languages including Arabic", "11 لغة منها العربية"),
            F("Arabic-first, built in Egypt", "عربي أولًا، مبني في مصر"),
        ]),
        dict(label=F("QR badges on WhatsApp", "بطاقات QR على واتساب"), cells=[
            F("Included in every package", "مشمولة في كل باقة"),
            F("Email, SMS and WhatsApp campaigns", "حملات إيميل وSMS وواتساب"),
            F("Not stated on their site", "غير معلن على موقعهم"),
        ]),
        dict(label=F("Live prize draw", "سحب جوائز مباشر"), cells=[
            F("Included from Event Plus", "مشمول من Event Plus"),
            F("Not listed", "غير مدرج"),
            F("Not listed", "غير مدرج"),
        ]),
        dict(label=F("Published price", "السعر المعلن"), cells=[
            F("From EGP 9,900 per event (300 guests)", "من 9,900 ج.م للفعالية (300 ضيف)"),
            F("From USD 1 per registration", "من 1 دولار لكل تسجيل"),
            F("Quote; you connect your own Paymob account", "بعرض سعر؛ بتربط حساب Paymob بتاعك"),
        ]),
        dict(label=F("Support", "الدعم"), cells=[
            F("Arabic, WhatsApp, event-day priority", "عربي على واتساب وأولوية يوم الفعالية"),
            F("English and Arabic support", "دعم إنجليزي وعربي"),
            F("Local Egyptian team", "فريق مصري محلي"),
        ]),
    ],
    compare_note=F(
        "Competitor details from frontiers.events/pricing and evenclo.com, read on 4 December 2026. Prices change; check before quoting.",
        "بيانات المنافسين من frontiers.events/pricing وevenclo.com بتاريخ 4 ديسمبر 2026. الأسعار بتتغير، راجعها قبل أي عرض.",
    ),
    addons_title=F("Add-ons", "إضافات"),
    addons=[
        F("Extra registrations: EGP 15 each", "تسجيلات إضافية: 15 ج.م لكل تسجيل"),
        F("Badge printing on site: quoted per event", "طباعة بطاقات في الموقع: بعرض سعر لكل فعالية"),
        F("Check-in team on site: quoted per event", "فريق تسجيل حضور ميداني: بعرض سعر لكل فعالية"),
        F("Custom domain for registration: EGP 5,000 per event", "دومين مخصص للتسجيل: 5,000 ج.م للفعالية"),
    ],
    faq=[
        dict(q=F("Do guests need an app?", "الضيوف محتاجين تطبيق؟"), a=F(
            "No. Guests register from a browser, receive the badge on WhatsApp or email, and show the QR at the door. Your team checks them in from a phone camera.",
            "لأ. الضيف بيسجل من المتصفح، وبيستلم البطاقة على واتساب أو الإيميل، وبيعرض الـQR على الباب. فريقك بيسجل الحضور بكاميرا الموبايل.",
        )),
        dict(q=F("What happens if the internet drops at the venue?", "لو الإنترنت قطع في القاعة؟"), a=F(
            "Check-in devices keep the guest list loaded, so scanning continues during a short outage and syncs when the connection returns. Tell us the venue and we test it in the setup call.",
            "أجهزة تسجيل الحضور بتحتفظ بقائمة الضيوف، فالمسح بيكمل أثناء انقطاع قصير ويزامن لما الإنترنت يرجع. قولنا على القاعة وبنختبرها في مكالمة الإعداد.",
        )),
        dict(q=F("Can we sell tickets?", "بنقدر نبيع تذاكر؟"), a=F(
            "Registration is included. Paid ticketing is quoted per event and connected to a payment provider during setup; it is not part of the listed packages.",
            "التسجيل مشمول. بيع التذاكر بعرض سعر لكل فعالية وبيتربط بمزوّد دفع وقت الإعداد، ومش جزء من الباقات المعلنة.",
        )),
        dict(q=F("How early should we book?", "نحجز قبل الفعالية بقد إيه؟"), a=F(
            "Two weeks is comfortable for a 300-guest event. Larger events with on-site staff need three to four weeks.",
            "أسبوعين كافيين لفعالية 300 ضيف. الفعاليات الأكبر بفريق ميداني محتاجة ثلاثة لأربعة أسابيع.",
        )),
    ],
    meta=F(
        "Liqaa by ZAKAA: Arabic event registration, QR badges on WhatsApp, camera check-in and live prize draws in Egypt. From EGP 9,900 per event.",
        "لقاء Liqaa من ذكاء ZAKAA: تسجيل فعاليات بالعربي وبطاقات QR على واتساب وتسجيل حضور بالكاميرا وسحب جوائز مباشر في مصر. من 9,900 ج.م للفعالية.",
    ),
)

P["autostop"] = dict(
    eyebrow=F("COMMUNITY INITIATIVE · FREE", "مبادرة مجتمعية · مجانًا"),
    h1=("AutoStop", "AutoStop — مشاركة رحلات للمجتمع"),
    lead=F(
        "AutoStop coordinates shared journeys inside a residential community: planned routes, offered seats, verified residents and an admin view. ذكاء ZAKAA runs it as a free community initiative across Egypt, with no subscription and no commission.",
        "AutoStop بينظم الرحلات المشتركة داخل المجتمع السكني: مسارات مخططة ومقاعد متاحة وسكان موثّقين ولوحة إدارة. ذكاء بتشغله كمبادرة مجتمعية مجانية في كل مصر، بدون اشتراك وبدون عمولة.",
    ),
    price_from=F("Free for communities and residents", "مجانًا للمجتمعات والسكان"),
    facts=[
        F("No subscription, no commission", "بدون اشتراك وبدون عمولة"),
        F("Open to any community in Egypt", "متاح لأي مجتمع في مصر"),
        F("Verified residents only", "سكان موثّقين فقط"),
        F("Arabic app and admin dashboard", "تطبيق ولوحة إدارة بالعربي"),
    ],
    who_title=F("Who it is for", "المبادرة دي لمين"),
    who=[
        F("Residential compounds and gated communities", "كمبوندات ومجتمعات سكنية مغلقة"),
        F("Property developers running community services", "مطورين عقاريين بيقدموا خدمات مجتمعية"),
        F("Residents associations coordinating school and work trips", "جمعيات سكان بتنسق رحلات المدارس والشغل"),
    ],
    outcomes_title=F("What changes in the community", "اللي بيتغير في المجتمع"),
    outcomes=[
        F("Trips are planned in advance, so seats fill before the morning rush", "الرحلات بتتخطط مسبقًا فالمقاعد بتتملي قبل زحمة الصبح"),
        F("Fewer cars leaving the gate at the same hour", "عربيات أقل بتخرج من البوابة في نفس الساعة"),
        F("Residents share fuel cost without cash negotiations", "السكان بيتشاركوا تكلفة البنزين بدون فصال كاش"),
        F("The community office sees demand and usage, not rumours", "إدارة المجتمع بتشوف الطلب والاستخدام مش كلام"),
    ],
    packages=[],
    free_title=F("Free, and it stays free", "مجانًا، وهتفضل مجانًا"),
    free_body=F(
        "There is no subscription, no per-ride commission and no payment to ذكاء ZAKAA. Any community in Egypt can request AutoStop and use it at no cost. When a resident rides with a neighbour, they share fuel and tolls at cost inside the app.",
        "مفيش اشتراك ولا عمولة على الرحلات ولا أي مبلغ لذكاء. أي مجتمع في مصر يقدر يطلب AutoStop ويستخدمه مجانًا. ولما الساكن يركب مع جاره بيتشاركوا البنزين والطرق بسعر التكلفة داخل التطبيق.",
    ),
    request_title=F("How to request it", "إزاي تطلبها"),
    request_steps=[
        F("Message us on WhatsApp and tell us the community name and size", "راسلنا على واتساب وقولنا اسم المجتمع وحجمه"),
        F("A setup call, then a resident list from the community office", "مكالمة إعداد، وبعدها قائمة السكان من مكتب المجتمع"),
        F("The community office sends the launch message and residents start planning trips", "مكتب المجتمع بيبعت رسالة التعريف والسكان بيبدأوا يخططوا رحلاتهم"),
    ],
    compare_title=F("How AutoStop compares", "AutoStop مقابل السوق"),
    compare_head=[
        F("", ""),
        F("AutoStop", "AutoStop"),
        F("Careem", "كريم"),
        F("SAWA", "SAWA"),
    ],
    compare_rows=[
        dict(label=F("Model", "النموذج"), cells=[
            F("Free community initiative", "مبادرة مجتمعية مجانية"),
            F("Fare per ride, booked on demand", "أجرة لكل رحلة بالطلب الفوري"),
            F("Free app, seat priced as a share of fuel and tolls", "تطبيق مجاني، والمقعد بحصة من البنزين والطرق"),
        ]),
        dict(label=F("Who pays", "مين بيدفع"), cells=[
            F("Nobody pays ذكاء ZAKAA; residents share fuel at cost", "محدش بيدفع لذكاء؛ والسكان بيتشاركوا البنزين بسعر التكلفة"),
            F("The passenger per ride", "الراكب لكل رحلة"),
            F("The passenger, at cost", "الراكب بسعر التكلفة"),
        ]),
        dict(label=F("Scope", "النطاق"), cells=[
            F("Inside one residential community, verified residents", "داخل مجتمع سكني واحد بسكان موثّقين"),
            F("City-wide, public", "على مستوى المدينة وللجميع"),
            F("Intercity routes across Egypt", "مسارات بين المحافظات في مصر"),
        ]),
        dict(label=F("Arabic interface", "الواجهة العربية"), cells=[
            F("Native, Arabic-first", "أصيلة وعربية أولًا"),
            F("Arabic and English", "عربي وإنجليزي"),
            F("Arabic and English", "عربي وإنجليزي"),
        ]),
        dict(label=F("Cost", "التكلفة"), cells=[
            F("Free", "مجانًا"),
            F("Per-ride fare set by the app", "أجرة لكل رحلة بيحددها التطبيق"),
            F("App free; contribution per seat", "التطبيق مجاني؛ مساهمة لكل مقعد"),
        ]),
    ],
    compare_note=F(
        "Competitor details from careem.com and sawa-app.com/faq, read on 4 December 2026.",
        "بيانات المنافسين من careem.com وsawa-app.com/faq بتاريخ 4 ديسمبر 2026.",
    ),
    addons=[],
    faq=[
        dict(q=F("Is AutoStop really free?", "AutoStop مجانية فعلًا؟"), a=F(
            "Yes. It is a community initiative from ذكاء ZAKAA: no subscription for the community, no commission on rides, and no payment from residents. Fuel and tolls are shared between neighbours at cost.",
            "أيوه. هي مبادرة مجتمعية من ذكاء: مفيش اشتراك على المجتمع ولا عمولة على الرحلات ولا دفع من السكان. البنزين والطرق بيتشاركوا بين الجيران بسعر التكلفة.",
        )),
        dict(q=F("Is this a taxi or ride-hailing app?", "ده تطبيق تاكسي أو نقل؟"), a=F(
            "No. AutoStop is a coordination tool for residents making journeys they already planned, inside their own community. It does not dispatch drivers or set fares.",
            "لأ. AutoStop أداة تنسيق بين سكان بيعملوا رحلات مخططة أصلًا داخل مجتمعهم. مش بيوزع سائقين ولا بيحدد أجرة.",
        )),
        dict(q=F("Who is allowed to join?", "مين اللي يقدر ينضم؟"), a=F(
            "Residents verified by the community office, usually by phone number and unit number. Outsiders cannot see or join trips.",
            "السكان الموثّقين من مكتب المجتمع، عادة برقم الموبايل ورقم الوحدة. اللي من بره ما بيشوفوش الرحلات ولا بينضموا ليها.",
        )),
        dict(q=F("What does it cost residents?", "بيكلف السكان قد إيه؟"), a=F(
            "Nothing. When a resident rides with a neighbour, they share fuel and tolls at cost; AutoStop takes no commission.",
            "ولا حاجة. لما الساكن يركب مع جاره بيتشاركوا البنزين والطرق بسعر التكلفة، وAutoStop ما بتاخدش عمولة.",
        )),
    ],
    meta=F(
        "AutoStop by ZAKAA: a free community carpool initiative for residential compounds in Egypt, with verified residents and no ride commission.",
        "AutoStop من ذكاء ZAKAA: مبادرة مجانية لمشاركة الرحلات في المجتمعات السكنية في مصر، بسكان موثّقين وبدون عمولة.",
    ),
)
