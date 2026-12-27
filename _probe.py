t = open('src/site/pages/ar/products.html', encoding='utf-8').read()
i = t.find('data-slug="gathering"')
print(repr(t[i:i + 2400]))
