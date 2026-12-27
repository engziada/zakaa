import re

# Both new cards stay unlinked until the owner decides on a demo link: no anchor
# in the heading and no button, exactly like the Trabeza card.
for f, href in (('src/site/pages/products.html', '/autostop'),
                ('src/site/pages/ar/products.html', '/ar/autostop')):
    t = open(f, encoding='utf-8').read()
    t, n1 = re.subn(r'<h3><a href="' + re.escape(href) + r'">AutoStop</a></h3>', '<h3>AutoStop</h3>', t)
    t, n2 = re.subn(r'\n *<a class="btn" href="' + re.escape(href) + r'">.*?</a>', '', t)
    assert n1 == 1 and n2 == 1, (f, n1, n2)
    assert 'href="' + href + '"' not in t, f
    open(f, 'w', encoding='utf-8').write(t)
    print('unlinked AutoStop card in', f)
