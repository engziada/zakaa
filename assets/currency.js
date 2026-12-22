/* Country-based currency display.
   The visitor's country comes from Cloudflare through /api/geo (the Worker reads
   request.cf.country). Egypt shows the EGP price, every other country shows the
   USD price, and a country we cannot read shows both. The switcher under the
   price overrides the country for that browser and is remembered. */
(() => {
  const KEY = 'zakaa-currency';
  const root = document.documentElement;
  if (!document.querySelector('.c-egp')) return;

  const paint = (currency) => {
    if (currency === 'EGP' || currency === 'USD') root.setAttribute('data-currency', currency);
    else root.removeAttribute('data-currency');
    document.querySelectorAll('[data-currency-switch]').forEach((box) => {
      box.querySelectorAll('button').forEach((button) => {
        const on = button.dataset.value === currency;
        button.classList.toggle('is-on', on);
        button.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    });
  };

  const build = () => {
    const isArabic = root.lang === 'ar';
    document.querySelectorAll('[data-currency-switch]').forEach((box) => {
      if (box.dataset.built) return;
      box.dataset.built = '1';
      const label = document.createElement('span');
      label.className = 'c-switch-label';
      label.dataset.en = 'Show prices in';
      label.dataset.ar = 'اعرض الأسعار بـ';
      label.textContent = isArabic ? label.dataset.ar : label.dataset.en;
      box.appendChild(label);
      ['EGP', 'USD'].forEach((code) => {
        const button = document.createElement('button');
        button.type = 'button';
        button.dataset.value = code;
        button.textContent = code;
        button.addEventListener('click', () => {
          try { localStorage.setItem(KEY, code); } catch (e) {}
          paint(code);
        });
        box.appendChild(button);
      });
    });
  };

  let stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) {}
  build();
  if (stored === 'EGP' || stored === 'USD') {
    paint(stored);
    return;
  }
  fetch('/api/geo', { headers: { accept: 'application/json' } })
    .then((response) => (response.ok ? response.json() : null))
    .then((data) => {
      const country = data && typeof data.country === 'string' ? data.country : null;
      paint(country ? (country === 'EG' ? 'EGP' : 'USD') : null);
    })
    .catch(() => paint(null));
})();
