import re

def rep(t, old, new, count=1, where=''):
    n = t.count(old)
    assert n == count, f'{where}: expected {count} of {old[:80]!r}, found {n}'
    return t.replace(old, new)

def sections(html):
    out = []
    i = 0
    while True:
        s = html.find('<section', i)
        if s < 0:
            break
        e = html.find('</section>', s)
        assert e > s
        out.append((s, e + len('</section>')))
        i = e + len('</section>')
    return out

def rebuild(path, lang):
    t = open(path, encoding='utf-8').read()
    start = t.find('<!--#content-->') + len('<!--#content-->')
    end = t.find('<!--#tail-->')
    body = t[start:end]

    secs = sections(body)
    intro = phase = domains = models = faq = None
    for s, e in secs:
        chunk = body[s:e]
        if 'page-intro' in chunk:
            intro = chunk
        elif 'phase-framework' in chunk:
            phase = chunk
        elif 'catalog-grid' in chunk and ('catalog-card' in chunk):
            domains = chunk
        elif 'hub-grid-2' in chunk and ('spec-box' in chunk):
            models = chunk
        elif 'id="faq"' in chunk:
            faq = chunk
    assert all([intro, phase, domains, models, faq]), (path, bool(intro), bool(phase), bool(domains), bool(models), bool(faq))

    cards = dict(re.findall(r'<article class="catalog-card" data-slug="([a-z-]+)">([\s\S]*?)</article>', domains))
    assert set(cards) == {'ai-software', 'websites-ecommerce', 'consulting', 'academy'}, cards.keys()

    phase_inner = phase[phase.find('>') + 1: phase.rfind('</section>')]

    if lang == 'en':
        new_intro = (
            '<section class="page-intro wrap"><p class="eyebrow" data-en="OUR SERVICES" data-ar="خدماتنا · Services">OUR SERVICES</p>'
            '<h1 class="" data-en="Integrated Solutions Development and Business Consulting" data-ar="خدمات تطوير حلول متكاملة واستشارات أعمال">'
            'Integrated Solutions Development and Business Consulting</h1>'
            '<p class="lead" data-en="We build the systems that run the work, and we help you develop the work itself. Ready-made software has its own section, so we do not repeat it here." '
            'data-ar="بنبني الأنظمة اللي بتشغّل الشغل، وبنساعدك تطوّر الشغل نفسه. البرمجيات الجاهزة ليها قسم المنتجات، فمش بنكررها هنا.">'
            'We build the systems that run the work, and we help you develop the work itself. Ready-made software has its own section, so we do not repeat it here.</p></section>'
        )
        dev = (
            '<section class="catalog-section wrap" id="development">\n'
            '  <div class="section-heading">\n'
            '    <h2 class="" data-en="INTEGRATED SOLUTIONS DEVELOPMENT" data-ar="خدمات تطوير حلول متكاملة">INTEGRATED SOLUTIONS DEVELOPMENT</h2>\n'
            '    <p class="" data-en="AI systems, custom builds, websites and online shops: one path from the problem to the running system." '
            'data-ar="أنظمة ذكاء اصطناعي، وبناء مخصص، ومواقع ومتاجر إلكترونية: مسار واحد من المشكلة للنظام الشغال.">'
            'AI systems, custom builds, websites and online shops: one path from the problem to the running system.</p>\n'
            '  </div>\n'
            '  <div class="catalog-grid">\n'
            f'    <article class="catalog-card" data-slug="ai-software">{cards["ai-software"]}</article>'
            f'    <article class="catalog-card" data-slug="websites-ecommerce">{cards["websites-ecommerce"]}</article>\n'
            '  </div>\n'
            f'  <div class="phase-block">{phase_inner}</div>\n'
            '</section>'
        )
        con = (
            '<section class="catalog-section wrap" id="consulting">\n'
            '  <div class="section-heading">\n'
            '    <h2 class="" data-en="BUSINESS CONSULTING" data-ar="استشارات أعمال">BUSINESS CONSULTING</h2>\n'
            '    <p class="" data-en="Operations, resilience and readiness: advice that changes how the business runs, not software." '
            'data-ar="العمليات والمرونة والجاهزية: استشارات بتغيّر طريقة شغل الشركة، مش برمجيات.">'
            'Operations, resilience and readiness: advice that changes how the business runs, not software.</p>\n'
            '  </div>\n'
            '  <div class="catalog-grid">\n'
            f'    <article class="catalog-card" data-slug="consulting">{cards["consulting"]}</article>\n'
            '  </div>\n'
            '</section>'
        )
    else:
        new_intro = (
            '<section class="page-intro wrap"><p class="eyebrow" data-en="OUR SERVICES" data-ar="خدماتنا · Services">خدماتنا · Services</p>'
            '<h1 class="" data-en="Integrated Solutions Development and Business Consulting" data-ar="خدمات تطوير حلول متكاملة واستشارات أعمال">'
            'خدمات تطوير حلول متكاملة واستشارات أعمال</h1>'
            '<p class="lead" data-en="We build the systems that run the work, and we help you develop the work itself. Ready-made software has its own section, so we do not repeat it here." '
            'data-ar="بنبني الأنظمة اللي بتشغّل الشغل، وبنساعدك تطوّر الشغل نفسه. البرمجيات الجاهزة ليها قسم المنتجات، فمش بنكررها هنا.">'
            'بنبني الأنظمة اللي بتشغّل الشغل، وبنساعدك تطوّر الشغل نفسه. البرمجيات الجاهزة ليها قسم المنتجات، فمش بنكررها هنا.</p></section>'
        )
        dev = (
            '<section class="catalog-section wrap" id="development">\n'
            '  <div class="section-heading">\n'
            '    <h2 class="" data-en="INTEGRATED SOLUTIONS DEVELOPMENT" data-ar="خدمات تطوير حلول متكاملة">خدمات تطوير حلول متكاملة</h2>\n'
            '    <p class="" data-en="AI systems, custom builds, websites and online shops: one path from the problem to the running system." '
            'data-ar="أنظمة ذكاء اصطناعي، وبناء مخصص، ومواقع ومتاجر إلكترونية: مسار واحد من المشكلة للنظام الشغال.">'
            'أنظمة ذكاء اصطناعي، وبناء مخصص، ومواقع ومتاجر إلكترونية: مسار واحد من المشكلة للنظام الشغال.</p>\n'
            '  </div>\n'
            '  <div class="catalog-grid">\n'
            f'    <article class="catalog-card" data-slug="ai-software">{cards["ai-software"]}</article>'
            f'    <article class="catalog-card" data-slug="websites-ecommerce">{cards["websites-ecommerce"]}</article>\n'
            '  </div>\n'
            f'  <div class="phase-block">{phase_inner}</div>\n'
            '</section>'
        )
        con = (
            '<section class="catalog-section wrap" id="consulting">\n'
            '  <div class="section-heading">\n'
            '    <h2 class="" data-en="BUSINESS CONSULTING" data-ar="استشارات أعمال">استشارات أعمال</h2>\n'
            '    <p class="" data-en="Operations, resilience and readiness: advice that changes how the business runs, not software." '
            'data-ar="العمليات والمرونة والجاهزية: استشارات بتغيّر طريقة شغل الشركة، مش برمجيات.">'
            'العمليات والمرونة والجاهزية: استشارات بتغيّر طريقة شغل الشركة، مش برمجيات.</p>\n'
            '  </div>\n'
            '  <div class="catalog-grid">\n'
            f'    <article class="catalog-card" data-slug="consulting">{cards["consulting"]}</article>\n'
            '  </div>\n'
            '</section>'
        )

    new_body = new_intro + dev + con + models + faq
    t = t[:start] + new_body + t[end:]
    open(path, 'w', encoding='utf-8').write(t)
    print('rebuilt', path)

rebuild('src/site/pages/services.html', 'en')
rebuild('src/site/pages/ar/services.html', 'ar')
