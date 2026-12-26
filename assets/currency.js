/* Country-based currency display.
   The visitor's country comes from Cloudflare through /api/geo (the Worker reads
   request.cf.country). Egypt shows the pound price; every other country, and a
   country we cannot read, shows the dollar price. There is no switcher and no
   stored choice: the visitor's country decides, and nothing else does.
   Nothing is painted until the attribute is set, and a lookup that fails or
   hangs falls back to dollars so a price always appears. */
(() => {
  const root = document.documentElement;
  if (!document.querySelector('.c-egp')) return;

  const set = (currency) => {
    if (!root.hasAttribute('data-currency')) root.setAttribute('data-currency', currency);
  };
  const fallback = setTimeout(() => set('USD'), 1200);

  fetch('/api/geo', { headers: { accept: 'application/json' } })
    .then((response) => (response.ok ? response.json() : null))
    .then((data) => {
      clearTimeout(fallback);
      const country = data && typeof data.country === 'string' ? data.country : null;
      set(country === 'EG' ? 'EGP' : 'USD');
    })
    .catch(() => {
      clearTimeout(fallback);
      set('USD');
    });
})();
