p = 'tests/seo.test.mjs'
t = open(p, encoding='utf-8').read()
old = "for (const href of ['/', '/ar/about', '/ar/services', '/ar/products', '/ar/pricing', '/ar/academy']) {"
new = "for (const href of ['/', '/ar/about', '/ar/services', '/ar/products', '/ar/academy']) {"
assert t.count(old) == 1
t = t.replace(old, new)
open(p, 'w', encoding='utf-8').write(t)
print('seo test nav list updated: /pricing is no longer a navigation surface')
