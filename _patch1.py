import json

p = 'scripts/build_pages.mjs'
t = open(p, encoding='utf-8').read()

old = """export function buildContext(front, site) {
  const labels = front.labels === 'ar' ? 'ar' : 'en';
  const brand = site.brand;"""
new = """export function buildContext(front, site) {
  const labels = front.labels === 'ar' ? 'ar' : 'en';
  const brand = site.brand;
  const contact = site.contact;
  if (!contact || !contact.whatsapp || !contact.phone) {
    throw new Error('site.json: a "contact" block with whatsapp and phone is required');
  }
  if (site.schema.organization.telephone !== contact.phone) {
    throw new Error(
      `site.json: schema telephone ${site.schema.organization.telephone} and contact phone ${contact.phone} disagree`,
    );
  }"""
assert t.count(old) == 1
t = t.replace(old, new)

old2 = """    brand,
    brandLabel: `${brand} home`,"""
new2 = """    brand,
    brandLabel: `${brand} home`,
    // The wordmark crop: the Arabic ink on the Arabic pages, the Latin one on
    // the English pages, both white ink on transparent.
    wordmark:
      labels === 'ar'
        ? { src: '/assets/brand-word-ar.png', width: 634, height: 390 }
        : { src: '/assets/brand-word-en.png', width: 638, height: 231 },
    // One contact number for the whole site: every WhatsApp and telephone link
    // is built from site.json, never typed into a page.
    wa: `https://wa.me/${contact.whatsapp}`,
    tel: `tel:${contact.phone}`,
    contactPhone: contact.phone,
    contactDisplay: contact.display || contact.phone,"""
assert t.count(old2) == 1
t = t.replace(old2, new2)
open(p, 'w', encoding='utf-8').write(t)
print('build_pages.mjs patched')

sp = 'src/site/site.json'
site = json.loads(open(sp, encoding='utf-8').read())
assert 'contact' not in site

ordered = {}
for k, v in site.items():
    ordered[k] = v
    if k == 'brand':
        ordered['contact'] = {
            'whatsapp': '201026655008',
            'phone': '+201026655008',
            'display': '+20 102 665 5008',
        }

before = len(ordered['nav'])
ordered['nav'] = [n for n in ordered['nav'] if n['key'] != 'pricing']
assert len(ordered['nav']) == before - 1, 'pricing nav item not found'

fb = ordered['footer']['defaultLinks']
assert 'pricing' in fb
ordered['footer']['defaultLinks'] = [k for k in fb if k != 'pricing']
assert 'pricing' in ordered['footer']['links']
del ordered['footer']['links']['pricing']

open(sp, 'w', encoding='utf-8').write(json.dumps(ordered, ensure_ascii=False, indent=2) + '\n')
print('site.json patched: contact added, pricing removed from nav + footer')
