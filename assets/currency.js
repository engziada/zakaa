/* Country-based currency display, fallback only.

   The Worker normally writes data-currency on <html> before the page is sent,
   so this file has nothing to do. It exists for a page served without the
   Worker (a preview, or the asset fetched directly): dollars is already the
   visible default, and an Egyptian visitor is upgraded to pounds once
   /api/geo answers. Nothing is ever hidden while that happens, and a failed or
   unknown answer leaves the dollar price where it is. */
(() => {
  const root = document.documentElement;
  if (root.hasAttribute('data-currency')) return;
  if (!document.querySelector('.c-egp')) return;

  fetch('/api/geo', { headers: { accept: 'application/json' } })
    .then((response) => (response.ok ? response.json() : null))
    .then((data) => {
      const country = data && typeof data.country === 'string' ? data.country : null;
      if (country === 'EG' && !root.hasAttribute('data-currency')) {
        root.setAttribute('data-currency', 'EGP');
      }
    })
    .catch(() => {});
})();
