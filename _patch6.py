def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:80]!r}, found {n}'
    return t.replace(old, new)

Q = '\\"'

EN_T = 'Services | Integrated Solutions Development and Business Consulting'
EN_D = ('Integrated solutions development and business consulting: AI systems, custom software, '
        'websites and online shops, and advisory on operations and resilience.')
AR_T = 'خدماتنا | خدمات تطوير حلول متكاملة واستشارات أعمال'
AR_D = ('خدمات ذكاء ZAKAA: تطوير حلول متكاملة تشمل أنظمة الذكاء الاصطناعي والبرمجيات المخصصة '
        'والمواقع والمتاجر الإلكترونية، واستشارات أعمال للشركات.')
EN_OLD_T = 'AI &amp; Software Services in Egypt | ذكاء ZAKAA'
EN_OLD_D = ('Custom AI systems, software engineering, websites, e-commerce and business resilience '
            'consulting for companies in Egypt and the Middle East.')
AR_OLD_T = 'خدماتنا | تطوير برمجيات وحلول ذكاء اصطناعي — ذكاء ZAKAA'
AR_OLD_D = ('خدمات ذكاء ZAKAA: تطوير برمجيات وأنظمة ذكاء اصطناعي، ومواقع ومتاجر إلكترونية، '
            'واستشارات المرونة المؤسسية، وورش الأكاديمية في القاهرة.')
JSONLD_OLD_D = 'AI, software, websites and business resilience consulting.'

for f, old_t, new_t, old_d, new_d in (
    ('src/site/pages/services.html', EN_OLD_T, EN_T, EN_OLD_D, EN_D),
    ('src/site/pages/ar/services.html', AR_OLD_T, AR_T, AR_OLD_D, AR_D),
):
    t = open(f, encoding='utf-8').read()
    t = rep(t, '<title>' + old_t + '</title>', '<title>' + new_t + '</title>', where=f)
    t = rep(t, 'content="' + old_t + '"', 'content="' + new_t + '"', count=2, where=f)
    t = rep(t, 'content="' + old_d + '"', 'content="' + new_d + '"', count=3, where=f)
    t = rep(t, 'data-description-en=' + Q + JSONLD_OLD_D + Q,
            'data-description-en=' + Q + EN_D + Q, where=f)
    t = rep(t, 'data-description-ar=' + Q + 'الذكاء الاصطناعي والبرمجيات والمواقع واستشارات المرونة المؤسسية.' + Q,
            'data-description-ar=' + Q + AR_D + Q, where=f)
    t = rep(t, 'data-title-ar=' + Q + 'الخدمات' + Q, 'data-title-ar=' + Q + 'خدماتنا' + Q, where=f)
    t = rep(t, '"description":"' + JSONLD_OLD_D + '"', '"description":"' + EN_D + '"', where=f)
    open(f, 'w', encoding='utf-8').write(t)
    print('metadata updated', f)
