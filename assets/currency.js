/* Country-based currency display.
   Every price is in the HTML twice: .c-egp and .c-usd. The Worker reads the
   visitor's country from Cloudflare (request.cf.country) and answers at
   /api/geo. Egypt shows the pound price; every other country, and a country we
   cannot read, shows the dollar price. There is no switcher and no stored
   choice: the visitor's country decides, and nothing else does. */
(() => {
  const root = document.documentElement;
  if (!document.querySelector('.c-egp')) return;
  fetch('/api/geo', { headers: { accept: 'application/json' } })
    .then((response) => (response.ok ? response.json() : null))
    .then((data) => {
      const country = data && typeof data.country === 'string' ? data.country : null;
      root.setAttribute('data-currency', country === 'EG' ? 'EGP' : 'USD');
    })
    .catch(() => root.setAttribute('data-currency', 'USD'));
})();
