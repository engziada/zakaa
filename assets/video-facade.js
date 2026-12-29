/* The player is created only when the card reaches the screen. It starts
   muted and looping (browsers only allow autoplay without sound), and one
   small button turns the sound on. Nothing is loaded before the card shows. */
(function () {
  var isArabic = (document.documentElement.lang || '').indexOf('ar') === 0;
  var LABEL_ON = isArabic ? 'تشغيل الصوت' : 'Turn sound on';
  var LABEL_OFF = isArabic ? 'كتم الصوت' : 'Mute';
  var PARAMS = 'autoplay=1&mute=1&loop=1&playsinline=1&controls=0&rel=0&modestbranding=1&enablejsapi=1';

  function command(frame, func, args) {
    try {
      frame.contentWindow.postMessage(JSON.stringify({ event: 'command', func: func, args: args || [] }), '*');
    } catch (e) {}
  }

  function mount(card) {
    if (card.getAttribute('data-mounted')) return;
    var cover = card.querySelector('[data-video-id]');
    if (!cover) return;
    var id = cover.getAttribute('data-video-id');
    card.setAttribute('data-mounted', '1');

    var iframe = document.createElement('iframe');
    iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) +
      '?' + PARAMS + '&playlist=' + encodeURIComponent(id);
    iframe.title = cover.getAttribute('data-video-title') || 'Video';
    iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    iframe.allowFullscreen = true;
    iframe.addEventListener('load', function () {
      cover.style.pointerEvents = 'none';
      cover.classList.add('is-hidden');
      setTimeout(function () { if (cover.parentNode) cover.parentNode.removeChild(cover); }, 400);
    });
    card.appendChild(iframe);

    var sound = document.createElement('button');
    sound.type = 'button';
    sound.className = 'video-sound';
    sound.setAttribute('aria-pressed', 'false');
    sound.setAttribute('aria-label', LABEL_ON);
    sound.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' +
      '<path class="video-sound-muted" d="M4 9h3l4-3v12l-4-3H4z" fill="currentColor"/>' +
      '<path class="video-sound-muted" d="M16 9l4 6M20 9l-4 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>' +
      '<path class="video-sound-on" d="M4 9h3l4-3v12l-4-3H4z" fill="currentColor"/>' +
      '<path class="video-sound-on" d="M15 8.5a5 5 0 010 7M18 5.5a9 9 0 010 13" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>' +
      '</svg>';
    sound.addEventListener('click', function () {
      var on = sound.getAttribute('aria-pressed') === 'true';
      if (on) {
        command(iframe, 'mute');
      } else {
        command(iframe, 'unMute');
        command(iframe, 'setVolume', [100]);
        command(iframe, 'playVideo');
        setTimeout(function () { command(iframe, 'playVideo'); }, 350);
      }
      sound.setAttribute('aria-pressed', on ? 'false' : 'true');
      sound.setAttribute('aria-label', on ? LABEL_ON : LABEL_OFF);
    });
    card.appendChild(sound);
  }

  function start() {
    var cards = [].slice.call(document.querySelectorAll('.video-frame'));
    if (!cards.length) return;
    if (!('IntersectionObserver' in window)) {
      cards.forEach(mount);
      return;
    }
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          mount(entry.target);
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.35 });
    cards.forEach(function (card) { io.observe(card); });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', start);
  } else {
    start();
  }
})();
