/* Contact form wiring.
   Any element with data-contact opens the dialog instead of jumping straight
   to WhatsApp. The form composes one short message and opens WhatsApp with it;
   nothing is sent from the page and nothing is stored. Without JavaScript the
   link's own href still works. */
import { composeMessage, requestChip, whatsappUrl } from './contact-message.js';

(() => {
  const dialog = document.getElementById('contact-dialog');
  const form = document.getElementById('contact-form');
  if (!dialog || !form || typeof dialog.showModal !== 'function') return;

  const number = dialog.dataset.whatsapp;
  const lang = () => (document.documentElement.lang === 'ar' ? 'ar' : 'en');
  const error = document.getElementById('contact-error');
  const requestLine = document.getElementById('contact-request');
  const done = document.getElementById('contact-done');
  const submit = document.getElementById('contact-submit');
  let context = { slug: '', kind: '' };

  const MESSAGES = {
    ar: {
      required: 'كمّل الحقول المطلوبة.',
      name: 'اكتب الاسم كامل.',
      company: 'اكتب اسم الشركة أو النشاط.',
      mobile: 'اكتب رقم موبايل مصري صحيح، مثل 01012345678.',
      about: 'اكتب ٢٠ حرف على الأقل عن نشاطك.',
      link: 'اللينك لازم يبدأ بـ http أو يكون دومين.',
      consent: 'محتاجين موافقتك على التواصل.',
    },
    en: {
      required: 'Fill in the required fields.',
      name: 'Write your full name.',
      company: 'Write the company or business name.',
      mobile: 'Write a valid Egyptian mobile, for example 01012345678.',
      about: 'Write at least 20 characters about your business.',
      link: 'The link has to start with http, or be a domain.',
      consent: 'We need your consent to get in touch.',
    },
  };

  const t = (key) => MESSAGES[lang()][key];
  const field = (id) => document.getElementById(id);

  function invalid(el, on) {
    if (!el) return;
    if (on) el.setAttribute('aria-invalid', 'true');
    else el.removeAttribute('aria-invalid');
  }

  function mobileOk(value) {
    const digits = value.replace(/[\s()-]/g, '');
    return /^(?:\+20|0020|0)?1[0125]\d{8}$/.test(digits);
  }

  function linkOk(value) {
    if (!value) return true;
    if (/^https?:\/\/\S+\.\S+/i.test(value)) return true;
    return /^[\w-]+(\.[\w-]+)+(\/\S*)?$/.test(value);
  }

  function read() {
    return {
      lang: lang(),
      slug: context.slug,
      kind: context.kind,
      name: field('cf-name').value.trim(),
      company: field('cf-company').value.trim(),
      mobile: field('cf-mobile').value.trim(),
      about: field('cf-about').value.trim(),
      link: field('cf-link').value.trim(),
    };
  }

  function validate(state) {
    const checks = [
      [state.name.length >= 2, field('cf-name'), t('name')],
      [state.company.length >= 2, field('cf-company'), t('company')],
      [mobileOk(state.mobile), field('cf-mobile'), t('mobile')],
      [state.about.length >= 20, field('cf-about'), t('about')],
      [linkOk(state.link), field('cf-link'), t('link')],
      [field('cf-consent').checked, field('cf-consent'), t('consent')],
    ];
    for (const [ok, el, message] of checks) {
      invalid(el, !ok);
      if (!ok) return message;
    }
    return null;
  }

  // A product page's own address names the product when the link does not.
  function pageSlug() {
    const segment = window.location.pathname.replace(/\/+$/, '').split('/').pop() || '';
    return segment;
  }

  function open(trigger) {
    context = {
      slug: (trigger.dataset.request || pageSlug() || "").toLowerCase(),
      kind: trigger.dataset.kind || '',
    };
    const state = { lang: lang(), slug: context.slug, kind: context.kind };
    const label = requestChip(state);
    requestLine.textContent = label;
    requestLine.hidden = !label;
    done.hidden = true;
    error.hidden = true;
    submit.hidden = false;
    form.classList.remove('is-done');
    dialog.showModal();
    window.setTimeout(() => field('cf-name').focus(), 30);
  }

  document.addEventListener('click', (event) => {
    const trigger = event.target.closest('[data-contact]');
    if (!trigger) return;
    event.preventDefault();
    open(trigger);
  });

  document.getElementById('contact-form-close').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });

  form.addEventListener('submit', (event) => {
    event.preventDefault();
    const state = read();
    const problem = validate(state);
    if (problem) {
      error.textContent = problem;
      error.hidden = false;
      return;
    }
    error.hidden = true;
    const url = whatsappUrl(number, composeMessage(state));
    const opened = window.open(url, '_blank', 'noopener');
    done.hidden = false;
    submit.hidden = true;
    form.classList.add('is-done');
    if (!opened) {
      error.textContent =
        lang() === 'ar'
          ? 'المتصفح منع فتح واتساب. افتحه من الرقم اللي تحت.'
          : 'The browser blocked WhatsApp. Open it from the number below.';
      error.hidden = false;
    }
  });
})();
