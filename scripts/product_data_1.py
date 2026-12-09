"""Product buying-page content: ERP360 and WorkTracker."""

F = lambda en, ar: (en, ar)

P = {}

P["erp360"] = dict(
    h1=("ERP360", "ERP360 — مبيعات ومخزون ومحاسبة"),
    eyebrow=F("RETAIL & SERVICE ERP", "نظام ERP للتجزئة والأعمال الخدمية"),
    lead=F(
        "Sales, inventory and accounting for retail, restaurants and service businesses. Cloud subscription or your own server.",
        "المبيعات والمخزون والمحاسبة لشركات التجزئة والمطاعم والأعمال الخدمية. اشتراك سحابي أو على سيرفرك.",
    ),
    price_from=F("From EGP 2,400 / month", "من 2,400 ج.م / شهر"),
    facts=[
        F("Cloud or on-premise (air-gapped)", "سحابي أو محلي معزول عن الإنترنت"),
        F("Arabic and English, full RTL", "عربي وإنجليزي بواجهة RTL كاملة"),
        F("Setup, data import and training included", "الإعداد واستيراد البيانات والتدريب مشمولين"),
        F("Arabic support on WhatsApp", "دعم بالعربي على واتساب"),
    ],
    who_title=F("Who it is for", "المنتج ده لمين"),
    who=[
        F("Shops and retail chains with a till, stock and a warehouse", "محلات وسلاسل تجزئة عندها كاشير ومخزون ومستودع"),
        F("Restaurants and cafes, single branch or several", "مطاعم وكافيهات، فرع واحد أو أكثر"),
        F("Service businesses that invoice customers and track collections", "أعمال خدمية بتصدر فواتير وبتتابع التحصيل"),
    ],
    outcomes_title=F("What changes in your week", "اللي بيتغير في شغلك"),
    outcomes=[
        F("One stock count instead of three spreadsheets", "جرد واحد بدل ثلاث شيتات"),
        F("Sales and profit per branch, the same day", "مبيعات وربح كل فرع في نفس اليوم"),
        F("The till keeps selling with barcode scanning and offline mode", "الكاشير بيكمل بيع بالباركود وبدون إنترنت"),
        F("Low-stock alerts before an item runs out", "تنبيهات قبل ما صنف يخلص من المخزن"),
    ],
    packages_title=F("Packages and prices", "الباقات والأسعار"),
    packages=[
        dict(
            name=F("Cloud Starter", "سحابي Starter"),
            price=F("EGP 2,400", "2,400 ج.م"),
            per=F("per month", "شهريًا"),
            annual=F("EGP 24,000 per year (two months free)", "24,000 ج.م سنويًا (شهرين مجانًا)"),
            features=[
                F("1 branch, 3 users", "فرع واحد و3 مستخدمين"),
                F("Point of sale with barcode and offline mode", "نقاط بيع بالباركود ووضع أوفلاين"),
                F("One warehouse and stock movements", "مستودع واحد وحركة مخزون"),
                F("Accounting, sales and profit reports", "محاسبة وتقارير مبيعات وأرباح"),
                F("Daily backup, Arabic WhatsApp support", "نسخ احتياطي يومي ودعم واتساب بالعربي"),
            ],
        ),
        dict(
            name=F("Cloud Growth", "سحابي Growth"),
            price=F("EGP 5,900", "5,900 ج.م"),
            per=F("per month", "شهريًا"),
            annual=F("EGP 59,000 per year (two months free)", "59,000 ج.م سنويًا (شهرين مجانًا)"),
            featured=True,
            features=[
                F("3 branches, 10 users", "3 فروع و10 مستخدمين"),
                F("Everything in Starter", "كل حاجة في Starter"),
                F("Purchasing and suppliers", "المشتريات والموردين"),
                F("Several warehouses with transfers", "أكثر من مستودع والتحويل بينهم"),
                F("Customer accounts and collections", "حسابات العملاء والتحصيل"),
                F("Roles and permissions per user", "صلاحيات لكل مستخدم"),
                F("Setup, data import and two training sessions", "الإعداد واستيراد البيانات وجلستي تدريب"),
            ],
        ),
        dict(
            name=F("Cloud Pro", "سحابي Pro"),
            price=F("EGP 11,900", "11,900 ج.م"),
            per=F("per month", "شهريًا"),
            annual=F("EGP 119,000 per year (two months free)", "119,000 ج.م سنويًا (شهرين مجانًا)"),
            features=[
                F("10 branches, 25 users", "10 فروع و25 مستخدم"),
                F("Everything in Growth", "كل حاجة في Growth"),
                F("REST API and webhooks for your other systems", "REST API وWebhooks لربط أنظمتك"),
                F("Priority support with a named contact", "دعم أولوية مع مسؤول حساب"),
                F("Quarterly operations review", "مراجعة تشغيل كل ثلاثة شهور"),
                F("One custom report per quarter", "تقرير مخصص كل ثلاثة شهور"),
            ],
        ),
        dict(
            name=F("On-premise licence", "ترخيص محلي"),
            price=F("From EGP 120,000", "من 120,000 ج.م"),
            per=F("one-time licence", "ترخيص لمرة واحدة"),
            annual=F("Support and updates: EGP 24,000 per year (20%)", "الدعم والتحديثات: 24,000 ج.م سنويًا (20%)"),
            features=[
                F("Up to 10 users on your own server", "حتى 10 مستخدمين على سيرفرك"),
                F("Works fully offline, air-gapped", "يعمل بدون إنترنت ومعزول"),
                F("12 months of updates included", "12 شهر تحديثات مشمولة"),
                F("Installation and training: EGP 20,000 (first time)", "التركيب والتدريب: 20,000 ج.م (أول مرة)"),
                F("Large licence, multi-branch or manufacturing: EGP 180,000, support and updates EGP 36,000 per year (20%)", "رخصة كبيرة، فروع متعددة أو تصنيع: 180,000 ج.م، والدعم والتحديثات 36,000 ج.م سنويًا (20%)"),
            ],
        ),
    ],
    price_note=F(
        "Prices are in Egyptian pounds, excluding VAT, and are monthly unless stated. Annual billing costs ten months. Extra branch: EGP 900 per month. Extra user: EGP 250 per month.",
        "الأسعار بالجنيه المصري، غير شاملة ضريبة القيمة المضافة، وشهرية إلا لو مكتوب غير كده. الدفع السنوي بقيمة عشرة شهور. فرع إضافي: 900 ج.م شهريًا. مستخدم إضافي: 250 ج.م شهريًا.",
    ),
    compare_title=F("How ERP360 compares", "ERP360 مقابل السوق"),
    compare_head=[
        F("", ""),
        F("ERP360", "ERP360"),
        F("Edara (Edrak, Egypt)", "إدارا (إدراك، مصر)"),
        F("Odoo", "Odoo"),
        F("ERPNext", "ERPNext"),
    ],
    compare_rows=[
        dict(label=F("Arabic interface", "الواجهة العربية"), cells=[
            F("Native, full RTL", "أصلية وRTL كامل"),
            F("Arabic and English", "عربي وإنجليزي"),
            F("Arabic translation available", "ترجمة عربية متاحة"),
            F("Arabic translation (community)", "ترجمة عربية (مجتمع)"),
        ]),
        dict(label=F("Deployment", "التشغيل"), cells=[
            F("Cloud or air-gapped on-premise", "سحابي أو محلي معزول"),
            F("Cloud", "سحابي"),
            F("Cloud, on-premise or Odoo.sh", "سحابي أو محلي أو Odoo.sh"),
            F("Self-hosted or Frappe Cloud", "استضافة ذاتية أو Frappe Cloud"),
        ]),
        dict(label=F("Support", "الدعم"), cells=[
            F("Arabic, WhatsApp, Cairo hours", "بالعربي على واتساب في مواعيد القاهرة"),
            F("Local Egyptian support", "دعم محلي من الشركة"),
            F("Email 24/5 in English, French, Spanish, Dutch", "إيميل 24/5 بالإنجليزية والفرنسية والإسبانية والهولندية"),
            F("Through implementation partners", "عبر شركاء التنفيذ"),
        ]),
        dict(label=F("Published price", "السعر المعلن"), cells=[
            F("From EGP 2,400 / month for 3 users", "من 2,400 ج.م/شهر لـ3 مستخدمين"),
            F("USD 29 base + USD 5 per user / month", "29 دولار أساس + 5 دولار لكل مستخدم شهريًا"),
            F("From CAD 44 per user / month", "من 44 دولار كندي لكل مستخدم شهريًا"),
            F("Software free, hosting from USD 10 / month", "البرنامج مجاني، الاستضافة من 10 دولار شهريًا"),
        ]),
        dict(label=F("Setup and training", "الإعداد والتدريب"), cells=[
            F("Included from Growth", "مشمول من باقة Growth"),
            F("Not stated on their pricing page", "غير معلن في صفحة أسعارهم"),
            F("Paid: Success Packs or a partner", "مدفوع: Success Packs أو شريك"),
            F("Partner or your own team", "شريك أو فريقك"),
        ]),
        dict(label=F("E-invoicing", "الفاتورة الإلكترونية"), cells=[
            F("Under construction, not available yet", "تحت التنفيذ، غير متاحة حاليًا"),
            F("Included", "مشمولة"),
            F("Not stated on their pricing page", "غير معلن في صفحة أسعارهم"),
            F("Not stated on their pricing page", "غير معلن في صفحة أسعارهم"),
        ]),
    ],
    compare_note=F(
        "Competitor details are from each vendor's own published page on 4 December 2026: getedara.com, getedara.com/pricing.html, odoo.com/pricing, frappe.io/erpnext/pricing. Prices change; check before quoting.",
        "بيانات المنافسين من صفحاتهم الرسمية في 4 ديسمبر 2026: getedara.com وgetedara.com/pricing.html وodoo.com/pricing وfrappe.io/erpnext/pricing. الأسعار بتتغير، راجعها قبل أي عرض.",
    ),
    addons_title=F("Add-ons", "إضافات"),
    addons=[
        F("Extra branch: EGP 900 per month", "فرع إضافي: 900 ج.م شهريًا"),
        F("Extra user: EGP 250 per month", "مستخدم إضافي: 250 ج.م شهريًا"),
        F("Online store or marketplace integration: quoted per case", "ربط متجر إلكتروني أو منصة: بعرض سعر"),
        F("Cashier hardware and barcode setup: quoted per site", "تركيب أجهزة كاشير وباركود: بعرض سعر"),
        F("On-site team training: EGP 6,000 per day", "تدريب فريق في مقركم: 6,000 ج.م يوميًا"),
    ],
    faq=[
        dict(q=F("Is electronic invoicing ready?", "الفاتورة الإلكترونية جاهزة؟"), a=F(
            "Not yet. E-invoicing is under construction while we settle the integration with the Egyptian Tax Authority, and we will not list it as available before it is tested. Until then ERP360 issues standard invoices, receipts and tax reports.",
            "لأ، لسه. الفاتورة الإلكترونية تحت التنفيذ لحد ما نحدد طريقة التكامل مع مصلحة الضرائب ونجربها. مش هنعلن إنها متاحة قبل ما تتجرب. لحد ساعتها النظام بيصدر فواتير عادية وإيصالات وتقارير ضريبية.",
        )),
        dict(q=F("Cloud or on-premise, which one?", "السحابي ولا المحلي؟"), a=F(
            "Cloud gets new modules and fixes immediately and costs less. On-premise runs fully offline on your server, which suits sites with weak internet or data that cannot leave the building.",
            "السحابي بيوصله كل جديد والإصلاحات فورًا وتكلفته أقل. المحلي بيعمل أوفلاين بالكامل على سيرفرك، وده مناسب لو الإنترنت ضعيف أو البيانات مينفعش تخرج من المبنى.",
        )),
        dict(q=F("Does the till work without internet?", "الكاشير بيشتغل بدون إنترنت؟"), a=F(
            "The on-premise licence works fully offline. In the cloud version the till keeps selling during a short outage and syncs when the connection returns.",
            "الترخيص المحلي بيعمل أوفلاين بالكامل. في النسخة السحابية الكاشير بيكمل بيع أثناء انقطاع قصير ويزامن لما الإنترنت يرجع.",
        )),
        dict(q=F("Where is my data?", "بياناتي بتتخزن فين؟"), a=F(
            "On our cloud, or on your own server with the on-premise licence. You can request a full export of your data at any time, and it is yours.",
            "على السحابة عندنا، أو على سيرفرك في الترخيص المحلي. تقدر تطلب نسخة كاملة من بياناتك في أي وقت، وهي ملكك.",
        )),
        dict(q=F("How long does setup take?", "التنفيذ بياخد وقت قد إيه؟"), a=F(
            "A single shop is usually live in one to two weeks including data import and training. Chains with several branches and old data take longer; we agree the dates before we start.",
            "المحل الواحد عادة بيبقى شغال في أسبوع لأسبوعين، بما فيهم استيراد البيانات والتدريب. السلاسل بفروع متعددة وبيانات قديمة بتاخد وقت أطول، وبنحدد المواعيد قبل ما نبدأ.",
        )),
    ],
    meta=F(
        "ERP360 by ZAKAA: sales, inventory and accounting for retail, restaurants and service businesses in Egypt. Cloud from EGP 2,400 per month, on-premise licence available. Arabic interface.",
        "ERP360 من ذكاء ZAKAA: مبيعات ومخزون ومحاسبة للتجزئة والمطاعم والأعمال الخدمية في مصر. سحابي من 2,400 ج.م شهريًا، وترخيص محلي. واجهة عربية.",
    ),
)

P["worktracker"] = dict(
    h1=("WorkTracker", "WorkTracker — تحليلات فرق العمل"),
    eyebrow=F("WORKFORCE ANALYTICS", "تحليلات فرق العمل"),
    lead=F(
        "A light Windows agent and an admin dashboard that show how work actually happens: active hours, applications, idle time. Consent-first, no hidden surveillance.",
        "تطبيق خفيف على ويندوز ولوحة إدارة بتوضح إزاي الشغل بيمشي فعليًا: ساعات العمل، البرامج المستخدمة، وقت التوقف. بشفافية وموافقة الفريق، من غير تجسس خفي.",
    ),
    price_from=F("From EGP 149 / device / month", "من 149 ج.م / جهاز / شهر"),
    facts=[
        F("Windows agent, low resource use", "تطبيق ويندوز خفيف على الجهاز"),
        F("Arabic dashboard and reports", "لوحة وتقارير بالعربي"),
        F("Cloud or your own server", "سحابي أو على سيرفرك"),
        F("Consent and visibility policy included", "سياسة موافقة وشفافية مشمولة"),
    ],
    who_title=F("Who it is for", "المنتج ده لمين"),
    who=[
        F("Offices of 10 to 200 people who need facts about workload", "مكاتب من 10 لـ200 موظف محتاجة أرقام حقيقية عن توزيع الشغل"),
        F("Remote and hybrid teams spread across shifts", "فرق عن بعد أو هجينة موزعة على شيفتات"),
        F("Agencies and service teams billing by the hour", "وكالات وفرق خدمات بتحاسب بالساعة"),
    ],
    outcomes_title=F("What changes in your week", "اللي بيتغير في شغلك"),
    outcomes=[
        F("You see real active hours, not clock-in guesses", "تشوف ساعات العمل الفعلية مش مجرد حضور"),
        F("Busy and idle teams are visible before deadlines slip", "الفرق المضغوطة والفراغ بيبانوا قبل ما المواعيد تتأخر"),
        F("Daily summary to managers, Excel export for payroll review", "ملخص يومي للمديرين وتصدير Excel لمراجعة الرواتب"),
        F("The team knows what is measured before rollout starts", "الفريق عارف بيتم قياس إيه قبل ما التشغيل يبدأ"),
    ],
    packages_title=F("Packages and prices", "الباقات والأسعار"),
    packages=[
        dict(
            name=F("Starter", "Starter"),
            price=F("EGP 149", "149 ج.م"),
            per=F("per device / month", "لكل جهاز شهريًا"),
            annual=F("EGP 1,490 per device per year", "1,490 ج.م لكل جهاز سنويًا"),
            features=[
                F("Up to 10 devices", "حتى 10 أجهزة"),
                F("Admin dashboard and per-person activity", "لوحة إدارة ونشاط لكل شخص"),
                F("Application usage and active hours", "استخدام البرامج وساعات العمل"),
                F("Excel export and daily summary", "تصدير Excel وملخص يومي"),
                F("Arabic WhatsApp support", "دعم واتساب بالعربي"),
            ],
        ),
        dict(
            name=F("Business", "Business"),
            price=F("EGP 119", "119 ج.م"),
            per=F("per device / month, 11 devices or more", "لكل جهاز شهريًا من 11 جهاز"),
            annual=F("EGP 1,190 per device per year", "1,190 ج.م لكل جهاز سنويًا"),
            featured=True,
            features=[
                F("Everything in Starter", "كل حاجة في Starter"),
                F("Manager and team roles with scoped visibility", "صلاحيات مدير وفريق بنطاق رؤية محدد"),
                F("Automated manager digests", "تقارير تلقائية للمديرين"),
                F("Department and project grouping", "تجميع بالأقسام والمشاريع"),
                F("Priority support and rollout help", "دعم أولوية ومساعدة في التشغيل"),
            ],
        ),
        dict(
            name=F("On-premise server", "سيرفر محلي"),
            price=F("From EGP 150,000", "من 150,000 ج.م"),
            per=F("one-time licence", "ترخيص لمرة واحدة"),
            annual=F("Support and updates: EGP 30,000 per year (20%)", "الدعم والتحديثات: 30,000 ج.م سنويًا (20%)"),
            features=[
                F("Unlimited devices inside your network", "أجهزة غير محدودة داخل شبكتك"),
                F("Data never leaves your servers", "البيانات ما بتخرجش من سيرفراتك"),
                F("Works air-gapped", "يعمل معزول عن الإنترنت"),
                F("Installation and policy workshop included", "التركيب وورشة سياسة الاستخدام مشمولين"),
            ],
        ),
    ],
    price_note=F(
        "Prices are in Egyptian pounds, excluding VAT. Billed annually by default; monthly billing adds 20%. A visibility policy and employee consent template come with every plan.",
        "الأسعار بالجنيه المصري، غير شاملة ضريبة القيمة المضافة. الفاتورة سنوية افتراضيًا، والدفع الشهري بيزيد 20%. سياسة الشفافية ونموذج موافقة الموظفين مشمولين في كل باقة.",
    ),
    compare_title=F("How WorkTracker compares", "WorkTracker مقابل السوق"),
    compare_head=[
        F("", ""),
        F("WorkTracker", "WorkTracker"),
        F("Hubstaff", "Hubstaff"),
        F("Time Doctor", "Time Doctor"),
        F("ActivTrak", "ActivTrak"),
    ],
    compare_rows=[
        dict(label=F("Arabic interface", "الواجهة العربية"), cells=[
            F("Native dashboard and reports", "لوحة وتقارير عربية أصلية"),
            F("Not advertised on their site", "غير معلنة على موقعهم"),
            F("Not advertised on their site", "غير معلنة على موقعهم"),
            F("Not advertised on their site", "غير معلنة على موقعهم"),
        ]),
        dict(label=F("Where data lives", "مكان البيانات"), cells=[
            F("Our cloud in Egypt, or your own server", "سحابتنا في مصر، أو سيرفرك"),
            F("Vendor cloud", "سحابة المزوّد"),
            F("Vendor cloud", "سحابة المزوّد"),
            F("Vendor cloud", "سحابة المزوّد"),
        ]),
        dict(label=F("Deployment", "التشغيل"), cells=[
            F("Cloud or on-premise server", "سحابي أو سيرفر محلي"),
            F("Cloud", "سحابي"),
            F("Cloud", "سحابي"),
            F("Cloud", "سحابي"),
        ]),
        dict(label=F("Published price", "السعر المعلن"), cells=[
            F("From EGP 149 / device / month", "من 149 ج.م/جهاز/شهر"),
            F("From USD 7 per user / month", "من 7 دولار لكل مستخدم شهريًا"),
            F("USD 12 per user / month, annual", "12 دولار لكل مستخدم شهريًا سنويًا"),
            F("USD 10 per worker / month, annual", "10 دولار لكل موظف شهريًا سنويًا"),
        ]),
        dict(label=F("Billing", "الفوترة"), cells=[
            F("Monthly or annual, cancel at cycle end", "شهري أو سنوي، الإلغاء بنهاية الدورة"),
            F("Monthly or annual", "شهري أو سنوي"),
            F("Monthly or annual", "شهري أو سنوي"),
            F("Annual only", "سنوي فقط"),
        ]),
        dict(label=F("Support language", "لغة الدعم"), cells=[
            F("Arabic, WhatsApp", "عربي على واتساب"),
            F("English", "إنجليزي"),
            F("English", "إنجليزي"),
            F("English", "إنجليزي"),
        ]),
    ],
    compare_note=F(
        "Competitor details from hubstaff.com/pricing, timedoctor.com/pricing and activtrak.com/pricing, read on 4 December 2026. Prices change; check before quoting.",
        "بيانات المنافسين من hubstaff.com/pricing وtimedoctor.com/pricing وactivtrak.com/pricing بتاريخ 4 ديسمبر 2026. الأسعار بتتغير، راجعها قبل أي عرض.",
    ),
    addons_title=F("Add-ons", "إضافات"),
    addons=[
        F("Extra devices beyond the plan: EGP 149 per device per month", "أجهزة إضافية فوق الباقة: 149 ج.م للجهاز شهريًا"),
        F("Policy and consent workshop on site: EGP 5,000", "ورشة سياسة وموافقة في مقركم: 5,000 ج.م"),
        F("Custom dashboard or report: quoted per case", "لوحة أو تقرير مخصص: بعرض سعر"),
    ],
    faq=[
        dict(q=F("Is this employee surveillance?", "ده مراقبة للموظفين؟"), a=F(
            "No screenshots and no keystroke logging by default. WorkTracker records which applications are active, active and idle time, and produces team-level reports. Every rollout starts with a written visibility policy and the team's consent, and that document ships with the product.",
            "مفيش تصوير شاشة ولا تسجيل ضغطات كيبورد افتراضيًا. WorkTracker بيسجل البرامج النشطة ووقت العمل والوقت الفارغ، وبيطلع تقارير على مستوى الفريق. كل تشغيل بيبدأ بسياسة مكتوبة للموافقة والشفافية، والوثيقة دي بتيجي مع المنتج.",
        )),
        dict(q=F("Does it slow the machine down?", "بيبطأ الجهاز؟"), a=F(
            "The agent is a light Windows service; it samples the active application and does not record screen content. Machines notice no difference in daily work.",
            "التطبيق خدمة ويندوز خفيفة بتسجل البرنامج النشط وما بتسجلش محتوى الشاشة. الأجهزة ما بتحسش بفرق في الشغل اليومي.",
        )),
        dict(q=F("Can managers see everything?", "المدير بيشوف كل حاجة؟"), a=F(
            "Visibility is set per role. A team lead can see their team's summaries, HR can see exports, and the owner sees everything. You choose the scopes during setup.",
            "الرؤية بتتحدد حسب الدور. قائد الفريق بيشوف ملخصات فريقه، والموارد البشرية بتشوف التصدير، والمالك بيشوف الكل. إنت بتحدد النطاقات وقت الإعداد.",
        )),
        dict(q=F("How long does rollout take?", "التشغيل بياخد وقت قد إيه؟"), a=F(
            "Installing the agent on up to 50 machines and setting roles takes about a week, including the policy workshop.",
            "تركيب التطبيق على 50 جهاز وتحديد الصلاحيات بياخد حوالي أسبوع، بما فيهم ورشة السياسة.",
        )),
    ],
    meta=F(
        "WorkTracker by ZAKAA: workforce analytics for Windows with an Arabic admin dashboard, cloud or on-premise, consent-first. From EGP 149 per device per month.",
        "WorkTracker من ذكاء ZAKAA: تحليلات فرق العمل على ويندوز بلوحة إدارة عربية، سحابي أو محلي، بموافقة الفريق. من 149 ج.م لكل جهاز شهريًا.",
    ),
)
