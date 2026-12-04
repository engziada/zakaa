import re,html,json,sys
B="https://zakaa-ai.net"
NEW=['worktracker','yourspace','gathering','madinaty-ai','autostop','loqma','eduflow','masar','souk-el-kanto','consulting','websites-ecommerce']
OLD=['about','services','products','initiatives','projects','ai-software','erp360','academy']
PAIRED=set(NEW+OLD)
def arpath(m):
    p=m.group(2)
    return m.group(1)+'/ar/'+p+m.group(3)
def link_ar(h):
    # internal hrefs to paired pages -> /ar/ twins (keeps ?query and #hash)
    return re.sub(r'(href=")/(%s)((?:[?#][^"]*)?")'%'|'.join(map(re.escape,PAIRED)),arpath,h)
def twin(slug):
    h=open(f'{slug}.html',encoding='utf8').read()
    bd=re.search(r'<body[^>]*>',h).group(0)
    t_ar=html.unescape(re.search(r'data-title-ar="([^"]*)"',bd).group(1))
    d_ar=re.search(r'data-description-ar="([^"]*)"',bd).group(1)
    title=f'{t_ar} | ذكاء ZAKAA'
    en=f'{B}/{slug}'; ar=f'{B}/ar/{slug}'
    # visible copy: data-ar becomes the text
    n=[0]
    def rep(m):
        n[0]+=1; return m.group(1)+m.group(3)+m.group(4)
    a=re.sub(r'(<(\w+)[^>]*?\sdata-en="[^"]*"[^>]*?\sdata-ar="([^"]*)"[^>]*>)(?:(?!</\2>).)*?(</\2>)',lambda m:m.group(1)+m.group(3)+m.group(4),h,flags=re.S)
    a=a.replace('<html lang="en" dir="ltr"','<html lang="ar" dir="rtl"',1)
    a=a.replace('}catch(e){document.documentElement.dataset.theme="light"}</script>','}catch(e){document.documentElement.dataset.theme="light"}try{localStorage.setItem("zakaa-lang","ar")}catch(e){}</script>',1)
    a=re.sub(r'(<meta name="description" id="meta-description" content=")[^"]*"',lambda m:m.group(1)+d_ar+'"',a,1)
    a=a.replace(f'<link rel="canonical" href="{en}">',f'<link rel="canonical" href="{ar}">')
    a=a.replace(f'<meta property="og:url" content="{en}">',f'<meta property="og:url" content="{ar}">')
    for k in ['og:title','twitter:title']:
        a=re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*"'%k,lambda m:m.group(1)+html.escape(title,quote=True)+'"',a,1)
    for k in ['og:description','twitter:description']:
        a=re.sub(r'(<meta (?:property|name)="%s" content=")[^"]*"'%k,lambda m:m.group(1)+d_ar+'"',a,1)
    a=re.sub(r'<title>[^<]*</title>','<title>'+html.escape(title,quote=False)+'</title>',a,1)
    a=a.replace('<meta property="og:locale" content="en_US">','<meta property="og:locale" content="ar_EG">').replace('<meta property="og:locale:alternate" content="ar_EG">','<meta property="og:locale:alternate" content="en_US">')
    a=re.sub(r'<button class="lang" id="lang-toggle" type="button">[^<]*</button>',f'<a class="lang" id="lang-toggle" href="/{slug}" hreflang="en" lang="en">English</a>',a,1)
    a=link_ar(a)
    # the switch must point at the English twin (link_ar only touched hrefs it matched; reset)
    a=a.replace(f'id="lang-toggle" href="/ar/{slug}"',f'id="lang-toggle" href="/{slug}"')
    # JSON-LD: Arabic URL, language
    def ld(m):
        s=m.group(1).replace(en,ar)
        s=s.replace('"@type":"WebPage",','"@type":"WebPage","inLanguage":"ar",',1)
        s=s.replace('"name":"ZAKAA","item":"%s/ar/%s"'%(B,slug),'"name":"ZAKAA","item":"%s/"'%B)
        return '<script type="application/ld+json">'+s+'</script>'
    a=re.sub(r'<script type="application/ld\+json">(.*?)</script>',ld,a,flags=re.S)
    alt=f'\n<link rel="alternate" hreflang="en" href="{en}">\n<link rel="alternate" hreflang="ar" href="{ar}">\n<link rel="alternate" hreflang="x-default" href="{en}">'
    a=a.replace(f'<link rel="canonical" href="{ar}">',f'<link rel="canonical" href="{ar}">'+alt,1)
    open(f'ar/{slug}.html','w',encoding='utf8').write(a)
    # English page: hreflang + switch link
    e=h
    if 'hreflang="ar"' not in e:
        e=e.replace(f'<link rel="canonical" href="{en}">',f'<link rel="canonical" href="{en}">'+alt,1)
    e=re.sub(r'<button class="lang" id="lang-toggle" type="button">[^<]*</button>',f'<a class="lang" id="lang-toggle" href="/ar/{slug}" hreflang="ar" lang="ar">عربي</a>',e,1)
    open(f'{slug}.html','w',encoding='utf8').write(e)
    return n[0]
for s in NEW: print(s,twin(s))
# existing Arabic pages: point cards/links at the new Arabic twins
for s in OLD:
    p=f'ar/{s}.html'; h=open(p,encoding='utf8').read(); o=h
    h=link_ar(h)
    h=h.replace(f'id="lang-toggle" href="/ar/{s}"',f'id="lang-toggle" href="/{s}"')
    if h!=o: open(p,'w',encoding='utf8').write(h); print('relinked',p)
# sitemap
sm=open('sitemap.xml',encoding='utf8').read()
for s in NEW:
    en=f'{B}/{s}'; ar=f'{B}/ar/{s}'
    alt=f'\n    <xhtml:link rel="alternate" hreflang="en" href="{en}"/>\n    <xhtml:link rel="alternate" hreflang="ar" href="{ar}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>'
    m=re.search(r'<url><loc>%s</loc>\s*<lastmod>([^<]*)</lastmod></url>'%re.escape(en),sm)
    assert m,s
    new=f'<url>\n    <loc>{en}</loc>\n    <lastmod>{m.group(1)}</lastmod>{alt}\n  </url>\n  <url>\n    <loc>{ar}</loc>\n    <lastmod>{m.group(1)}</lastmod>{alt}\n  </url>'
    sm=sm.replace(m.group(0),new)
open('sitemap.xml','w',encoding='utf8').write(sm)
# site.js
js=open('assets/site.js',encoding='utf8').read()
js=js.replace("'/erp360', '/academy']);","'/erp360', '/academy', "+', '.join("'/%s'"%s for s in NEW)+"]);",1)
open('assets/site.js','w',encoding='utf8').write(js)
