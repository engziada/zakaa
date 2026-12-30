(() => {
  const ar = document.documentElement.lang === 'ar';
  const create = (tag, style, text) => {
    const el = document.createElement(tag);
    el.className = style;
    if (text) el.textContent = text;
    return el;
  };

  // Keep the original static figures accessible when JavaScript is disabled.
  function gallery(host, slides, labels) {
    const stage = create('div', 'showcase');
    const controls = create('div', 'show-controls');
    controls.setAttribute('role', 'group');
    controls.setAttribute('aria-label', ar ? 'اختيار العرض' : 'Choose preview');
    const buttons = labels.map((name, i) => {
      const button = create('button', '', name);
      button.type = 'button';
      button.addEventListener('click', () => select(i));
      controls.append(button);
      return button;
    });
    function select(index) {
      slides.forEach((slide, i) => {
        const local = slide.querySelector('video');
        if (local) {
          if (index === i) local.play().catch(() => {});
          else local.pause();
        }
        const player = slide.querySelector('iframe');
        if (player && slide.hidden === (index === i)) {
          const func = i === index ? 'playVideo' : 'pauseVideo';
          player.contentWindow.postMessage(JSON.stringify({event:'command', func, args:[]}), 'https://www.youtube-nocookie.com');
        }
        slide.hidden = i !== index;
        buttons[i].setAttribute('aria-pressed', String(i === index));
      });
    }
    stage.append(...slides, controls);
    host.append(stage);
    select(0);
  }

  const home = document.querySelector('.plan-hero .screen-slot');
  if (home) {
    const cards = [...document.querySelectorAll('.strip-grid .strip-card')];
    const names = cards.map(card => card.querySelector('h3').textContent);
    const slides = cards.map((card, i) => {
      const panel = create('div', 'product-preview');
      const summary = card.cloneNode(true);
      const videoId = summary.dataset.youtube;
      if (videoId) {
        const frame = create('div', 'video-frame');
        const cover = create('button', 'video-facade');
        cover.type = 'button';
        cover.dataset.videoId = videoId;
        cover.dataset.videoTitle = names[i];
        cover.setAttribute('aria-label', (ar ? 'شاهد فيديو ' : 'Watch ') + names[i]);
        const poster = create('img', '');
        poster.alt = '';
        poster.loading = 'lazy';
        poster.src = 'https://i.ytimg.com/vi/' + videoId + '/oar2.jpg';
        cover.append(poster, create('span', 'video-play'));
        frame.append(cover);
        if (card.dataset.wide) panel.classList.add('wide');
        panel.append(frame);
      } else {
        const video = create('video', 'local-demo');
        video.muted = video.loop = video.controls = video.playsInline = true;
        video.preload = 'none';
        video.src = card.dataset.clip;
        video.setAttribute('aria-label', names[i]);
        panel.classList.add('wide');
        panel.append(video);
      }
      panel.append(summary);
      return panel;
    });
    gallery(home.parentNode, slides, names);
    home.remove();
  }

  const erp = document.querySelector('.erp-intro');
  if (erp) {
    const screens = document.querySelector('.product-screens');
    const figures = [...screens.querySelectorAll('figure')];
    figures[0].querySelector('img').loading = 'eager';
    gallery(erp, [erp.querySelector('.intro-video'), ...figures],
      ar ? ['شاهد الفيديو ▷','نقطة البيع','المخزون'] : ['Watch video ▷','Point of sale','Stock']);
    screens.remove();
  }
})();
