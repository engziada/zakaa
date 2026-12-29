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
      const link = card.querySelector('.strip-link').cloneNode(true);
      if (i === 0 || i === 2) {
        const figure = i === 0 ? home : create('figure', 'screen-slot');
        const bar = create('div', 'screen-bar');
        link.textContent = names[i] + ' / ' + (i === 0 ?
          (ar ? 'تقرير المخزون' : 'Stock report') : (ar ? 'الحجوزات' : 'Reservations')) + ' ↗';
        bar.append(link, create('span', '', '•••'));
        figure.prepend(bar);
        if (i === 0) {
          const metric = create('div', 'screen-metric', ar ? 'هامش الربح المحتمل' : 'Potential margin');
          metric.append(create('b', '', '22.45%'));
          figure.append(metric);
        } else {
          const image = create('img', '');
          image.src = '/assets/screens/yourspace-reservations.png';
          image.alt = link.textContent;
          figure.append(image);
        }
        return figure;
      }
      const summary = card.cloneNode(true);
      summary.classList.add('preview-summary');
      return summary;
    });
    gallery(home.parentNode, slides, names);
  }

  const erp = document.querySelector('.erp-intro');
  if (erp) {
    const screens = document.querySelector('.product-screens');
    const figures = [...screens.querySelectorAll('figure')];
    figures[0].querySelector('img').loading = 'eager';
    gallery(erp, [...figures, erp.querySelector('.intro-video')],
      ar ? ['نقطة البيع','المخزون','شاهد الفيديو ▷'] : ['Point of sale','Stock','Watch video ▷']);
    screens.remove();
  }
})();
