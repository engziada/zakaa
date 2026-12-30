import test from 'node:test';
import assert from 'node:assert/strict';
import { LIMIT, composeMessage, requestChip, requestLabel, whatsappUrl } from '../assets/contact-message.js';

const base = {
  lang: 'ar',
  slug: 'erp360',
  kind: 'trial',
  name: 'محمود عبد الرحمن',
  company: 'كايرو وورك سبيس',
  mobile: '01012345678',
  about: 'عندنا ٣ فروع في القاهرة الجديدة، وبناخد حجز القاعات والمكاتب المشتركة يدوي على واتساب.',
  link: 'cairoworkspace.com',
};

test('the request line names the product and the action in both languages', () => {
  assert.equal(requestChip({ slug: 'yourspace', kind: 'trial', lang: 'ar' }), 'تجربة · YourSpace');
  assert.equal(requestChip({ slug: 'yourspace', kind: 'trial', lang: 'en' }), 'YourSpace · trial');
  assert.equal(requestChip({ slug: 'gathering', kind: '', lang: 'ar' }), 'Liqaa');
  assert.equal(requestChip({ slug: '', kind: '', lang: 'en' }), 'Enquiry');
  assert.equal(requestLabel('websites-ecommerce', 'ar'), 'المواقع والمتاجر الإلكترونية');
});

test('a normal message carries every field and stays short', () => {
  const message = composeMessage(base);
  assert.ok(message.includes('الطلب: تجربة · ERP360'));
  assert.ok(message.includes(base.name));
  assert.ok(message.includes(base.link));
  assert.ok(message.length < 400, message.length);
});

test('the longest plausible Arabic input stays under the cap and keeps every required field', () => {
  const long = {
    ...base,
    name: 'عبد الرحمن محمد السيد إبراهيم',
    company: 'شركة النيل للتجارة والتوزيع والمخازن',
    about: 'عندنا ٣ فروع في القاهرة الجديدة، وبناخد حجز القاعات والمكاتب المشتركة يدوي على واتساب. '.repeat(20),
    link: 'https://cairoworkspace.com/ar/about?ref=zakaa-contact-form',
  };
  const message = composeMessage(long);
  assert.ok(message.length <= LIMIT, `message is ${message.length} characters`);
  assert.ok(message.includes('الاسم: ' + long.name));
  assert.ok(message.includes('الشركة: ' + long.company));
  assert.ok(message.includes('الموبايل: ' + long.mobile));
  assert.ok(message.includes('الطلب: تجربة · ERP360'));
  assert.ok(message.includes('النشاط: '), 'the note has to survive');
  assert.ok(!message.includes('…ال'), 'a cut lands between words');
});

test('the optional link goes before the note is shortened', () => {
  const long = { ...base, about: 'سطر عن النشاط. '.repeat(140), link: 'https://example.com/very-long-path' };
  const message = composeMessage(long);
  assert.ok(message.length <= LIMIT);
  assert.ok(!message.includes(long.link), 'the link is the first thing dropped');
});

test('an English message reads as English', () => {
  const message = composeMessage({ ...base, lang: 'en' });
  assert.ok(message.startsWith('Request: ERP360 · trial'));
  assert.ok(message.includes('Business: '));
});

test('the handoff link encodes the message once', () => {
  const url = whatsappUrl('201026655008', 'مرحبا\nسطر');
  assert.ok(url.startsWith('https://wa.me/201026655008?text='));
  assert.equal(decodeURIComponent(url.split('text=')[1]), 'مرحبا\nسطر');
});
