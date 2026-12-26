/* Country-based currency display.
   The visitor's country comes from Cloudflare through /api/geo (the Worker reads
   request.cf.country). Egypt shows the EGP price, every other country shows the
   USD price, and a country we cannot read shows both. There is no manual switch:
   the country of the connection decides, so an Egyptian on a VPN reads as the
   country the VPN exits through. */
(() => {
  const root = document.documentElement;
  if (!document.querySelector('.c-egp')) return;

  fetch('/api/geo', { headers: { accept: 'application/json' } })
    .then((response) => (response.ok ? response.json() : null))
    .then((data) => {
      const country = data && typeof data.country === 'string' ? data.country : null;
      if (country === 'EG') root.setAttribute('data-currency', 'EGP');
      else if (country) root.setAttribute('data-currency', 'USD');
      else root.removeAttribute('data-currency');
    })
    .catch(() => root.removeAttribute('data-currency'));
})();
