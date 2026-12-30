(() => {
  // Site version: v1.<number of the latest merged PR>. Bump this one line with every merged PR.
  const SITE_VERSION = '1.27';
  const footer = document.querySelector('footer');
  if (!footer) return;
  const tag = document.createElement('small');
  tag.className = 'site-version';
  tag.dir = 'ltr';
  tag.textContent = 'v' + SITE_VERSION;
  tag.style.cssText = 'display:block;margin-top:10px;font:500 11px/1 "JetBrains Mono",monospace;letter-spacing:.06em;opacity:.45;text-align:center';
  (footer.querySelector('.wrap') || footer).appendChild(tag);
})();
(() => {
  const root = document.documentElement;
  const menu = document.getElementById('menu-toggle');
  const links = document.getElementById('navlinks');
  const language = document.getElementById('lang-toggle');
  const englishPaths = new Set(['/about', '/how-we-work', '/retail', '/services', '/products', '/initiatives', '/projects', '/ai-software', '/erp360', '/academy', '/worktracker', '/yourspace', '/gathering', '/madinaty-ai', '/autostop', '/loqma', '/trabeza', '/dalili', '/eduflow', '/masar', '/souk-el-kanto', '/consulting', '/websites-ecommerce']);
  function closeMenu() { links.classList.remove('open'); menu.setAttribute('aria-expanded','false'); }
  function setLanguage(lang) {
    root.lang = lang; root.dir = lang === 'ar' ? 'rtl' : 'ltr';
    document.querySelectorAll('[data-i18n],[data-i18n-html]').forEach(el => { const key=el.dataset.i18n||el.dataset.i18nHtml; const value=window.ZAKAA_RESTORED_COPY?.[lang]?.[key]; if(value!==undefined){if(el.dataset.i18nHtml)el.innerHTML=value;else el.textContent=value;} });
    document.querySelectorAll('[data-en][data-ar]').forEach(el => { el.textContent = el.dataset[lang]; });
    document.querySelectorAll('a[href]').forEach(el => {
      if (el.classList.contains('lang')) return;
      const href = el.getAttribute('href');
      if (!href || !href.startsWith('/')) return;
      const separator = href.search(/[?#]/);
      const rawPath = separator < 0 ? href : href.slice(0, separator);
      const suffix = separator < 0 ? '' : href.slice(separator);
      const path = rawPath.replace(/\/+$/, '') || '/';
      const englishPath = path.startsWith('/ar/') ? path.slice(3) : path;
      if (!englishPaths.has(englishPath)) return;
      el.setAttribute('href', `${lang === 'ar' ? `/ar${englishPath}` : englishPath}${suffix}`);
    });
    document.querySelectorAll('.brand, .navlinks a').forEach(el => {
      if (el.getAttribute('href') === '/' || el.getAttribute('href') === '/en/') {
        el.href = lang === 'en' ? '/en/' : '/';
      }
    });
    document.querySelectorAll('.nav-cta').forEach(el => {
      if (el.getAttribute('href') === '/#contact' || el.getAttribute('href') === '/en/#contact') {
        el.href = lang === 'en' ? '/en/#contact' : '/#contact';
      }
    });
    language.textContent = lang === 'ar' ? 'EN' : 'عربي';
    language.setAttribute('aria-label',lang === 'ar' ? 'Switch to English' : 'Switch to Arabic');
    menu.setAttribute('aria-label',lang === 'ar' ? 'القائمة الرئيسية' : 'Main menu');
    const suffix = lang === 'ar' ? 'Ar' : 'En';
    document.title = document.body.dataset['title'+suffix] + ' | ذكاء ZAKAA';
    const description = document.body.dataset['description'+suffix];
    document.querySelectorAll('meta[name="description"],meta[property="og:description"],meta[name="twitter:description"]').forEach(el => el.content = description);
    document.querySelectorAll('meta[property="og:title"],meta[name="twitter:title"]').forEach(el => el.content = document.title);
    const locale = document.querySelector('meta[property="og:locale"]'); if(locale) locale.content = lang === 'ar' ? 'ar_EG' : 'en_US';
    try { localStorage.setItem('zakaa-lang',lang); } catch {}
  }
  language.addEventListener('click',()=>setLanguage(root.lang === 'ar' ? 'en' : 'ar'));
  menu.addEventListener('click',()=>{ const open = links.classList.toggle('open'); menu.setAttribute('aria-expanded',String(open)); });
  document.addEventListener('keydown',e=>{ if(e.key==='Escape' && links.classList.contains('open')){closeMenu();menu.focus();} });
  links.addEventListener('click',e=>{if(e.target.closest('a'))closeMenu();});

  // Interactive Bento Capability Switcher
  const bentoTabs = document.querySelectorAll('.bento-tab');
  const bentoCards = document.querySelectorAll('.bento-card');
  if (bentoTabs.length && bentoCards.length) {
    bentoTabs.forEach(tab => {
      tab.addEventListener('click', () => {
        bentoTabs.forEach(t => t.classList.remove('active'));
        tab.classList.add('active');
        const filter = tab.dataset.filter;
        bentoCards.forEach(card => {
          if (filter === 'all' || card.dataset.group === filter) {
            card.classList.remove('is-hidden');
          } else {
            card.classList.add('is-hidden');
          }
        });
      });
    });
  }

  const hasLocalizedAlternate = Boolean(document.querySelector('link[rel="alternate"][hreflang="ar"]'));
  let lang = hasLocalizedAlternate ? root.lang : 'ar';
  try { if(!hasLocalizedAlternate){const saved=localStorage.getItem('zakaa-lang');if(['en','ar'].includes(saved))lang=saved;} } catch {}
  setLanguage(lang); document.getElementById('year').textContent=new Date().getFullYear();
})();

(() => {
  const header = document.querySelector('.header');
  if (!header) return;

  // Follow the first part of the scroll instead of flipping between two sizes.
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const previewMotion = ['localhost', '127.0.0.1'].includes(location.hostname)
    && new URLSearchParams(location.search).get('motion') === 'on';
  const progress = () => Math.max(0, Math.min(1, window.scrollY / 210));
  let current = progress();
  let frame = 0;
  let previous = 0;

  function paint() {
    header.style.setProperty('--shrink', current.toFixed(4));
    header.classList.toggle('is-compact', current > 0.5);
  }

  function update(time) {
    const target = progress();
    const elapsed = Math.max(0, Math.min(64, time - previous));
    previous = time;
    // With reduced motion, stop as soon as scrolling stops.
    const ease = reduced.matches && !previewMotion ? 1 : 1 - Math.exp(-elapsed / 115);
    current += (target - current) * ease;
    if (Math.abs(target - current) < 0.002) current = target;
    paint();
    frame = current === target ? 0 : requestAnimationFrame(update);
  }

  function schedule() {
    if (frame || current === progress()) return;
    previous = performance.now();
    frame = requestAnimationFrame(update);
  }

  paint();
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('pageshow', schedule);
})();
