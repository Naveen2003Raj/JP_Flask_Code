(function () {
  const $ = (id) => document.getElementById(id);
  const GROUP_B = ['published', 'film_workshop', 'award_ceremony', 'events', 'travel'];

  const TEXT = {
    en: { view: 'View Details', viewImage: 'View Image', empty: 'No photos here yet.' },
    ta: { view: 'விவரங்களைக் காண்க', viewImage: 'படத்தைக் காண்க', empty: 'இங்கே இன்னும் படங்கள் இல்லை.' }
  };

  const getLang = () => (localStorage.getItem('site-lang') === 'ta' ? 'ta' : 'en');

  let items = [];
  let active = 'film_bw';

  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined) n.textContent = text;
    return n;
  }
   function buildCarousel(g) {
    const list = g.images && g.images.length ? g.images : [g.image];
    const box = el('div', 'wc-carousel');
    const track = el('div', 'wc-track');
    list.forEach((src) => {
      const img = el('img', 'img-loaded');
      img.src = src;
      img.alt = g.name || '';
      img.draggable = false;
      track.appendChild(img);
    });
    box.appendChild(track);
    if (list.length < 2) return box;

    const dotsBox = el('div', 'wc-dots');
    let current = 0, timer = null, startX = null;
    const stop = () => clearInterval(timer);
    const start = () => {
      stop();
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      timer = setInterval(() => {
        if (!box.isConnected) return stop();
        if (box.offsetParent !== null) go(current + 1);
      }, 4000);
    };
    const go = (i) => {
      current = (i + list.length) % list.length;
      track.style.transform = 'translateX(-' + current * 100 + '%)';
      [...dotsBox.children].forEach((d, n) => d.classList.toggle('active', n === current));
    };
    const button = (cls, text, label, target) => {
      const b = el('button', cls, text);
      b.type = 'button';
      b.setAttribute('aria-label', label);
      b.onclick = (e) => { e.stopPropagation(); go(target()); start(); };
      return b;
    };

    list.forEach((_, i) => dotsBox.appendChild(button('wc-dot', '', 'Image ' + (i + 1), () => i)));
    box.append(
      button('wc-btn wc-prev', '‹', 'Previous image', () => current - 1),
      button('wc-btn wc-next', '›', 'Next image', () => current + 1),
      dotsBox
    );

    box.addEventListener('touchstart', (e) => { startX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener('touchend', (e) => {
      const dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 40) { go(current + (dx < 0 ? 1 : -1)); start(); }
    });
    
        // pause on hover for cards only, not inside the popup
    box.addEventListener('mouseenter', () => { if (!box.closest('.g-modal')) stop(); });
    box.addEventListener('mouseleave', start);
    go(0);
    start();
    return box;
  }

  // puts the carousel where the popup's single image was
  function showInModal(id, g) {
    const img = $(id);
    const old = img.previousElementSibling;
    if (old && old.classList.contains('wc-carousel')) old.remove();
    img.style.display = 'none';
    img.before(buildCarousel(g));
  }
  /* ---------- load + render ---------- */
  async function load() {
    try {
      const r = await fetch('/api/gallery?lang=' + getLang());
      items = r.ok ? await r.json() : [];
    } catch (e) { items = []; }
    render();
  }

  function render() {
    const t = TEXT[getLang()];
    const grid = $('galleryGrid');
    grid.innerHTML = '';
    const shown = items.filter((g) => g.category === active);
    $('galleryEmpty').style.display = shown.length ? 'none' : '';
    $('galleryEmpty').textContent = t.empty;
    shown.forEach((g, i) => grid.appendChild(makeCard(g, i)));
  }

  function makeCard(g, i) {
    const t = TEXT[getLang()];
    const card = el('article', 'gallery-card filter-enter' + (g.category === 'personal' ? ' gallery-image-only' : ''));
    card.style.animationDelay = (i * 60) + 'ms';

    const wrap = el('div', 'gallery-img-wrap');
    wrap.appendChild(buildCarousel(g));
    card.appendChild(wrap);

    if (g.category === 'personal') return card;           // image only

    const body = el('div', 'gallery-card-body');
    body.appendChild(el('h3', 'gallery-title', g.name || ''));

    const foot = el('div', 'gallery-footer-action');
    const btn = el('button', 'gallery-enquire-btn');
    btn.type = 'button';

    if (GROUP_B.includes(g.category)) {                   // short description + View Details
      body.appendChild(el('p', 'gallery-mini-desc gallery-clamp', g.description || ''));
      btn.textContent = t.view;
      btn.onclick = () => openDetail(g);
    } else {                                              // film b&w / colour / digital
      btn.textContent = t.viewImage;
      btn.onclick = () => openImage(g);
      wrap.style.cursor = 'zoom-in';
      wrap.onclick = () => openImage(g);
    }

    foot.appendChild(btn);
    body.appendChild(foot);
    card.appendChild(body);
    return card;
  }

  /* ---------- modals (fade + scale) ---------- */
  function openModal(id) {
    const m = $(id);
    clearTimeout(m._closeTimer);
    m.classList.remove('is-closing');
    m.style.display = 'flex';
    void m.offsetWidth;                 // restart the animation each time
    m.classList.add('is-open');
    document.body.classList.add('modal-open');
  }

  function closeModals() {
    document.querySelectorAll('.g-modal').forEach((m) => {
      if (m.style.display === 'none' || m.classList.contains('is-closing')) return;
      m.classList.remove('is-open');
      m.classList.add('is-closing');
      m._closeTimer = setTimeout(() => {
        m.style.display = 'none';
        m.classList.remove('is-closing');
      }, 200);
    });
    document.body.classList.remove('modal-open');
  }

    function openDetail(g) {
    showInModal('dImg', g);
    $('dTitle').textContent = g.name || '';
    $('dDesc').textContent = g.description || '';
    openModal('detailModal');
  }

  function openImage(g) {
    showInModal('vImg', g);
    $('vName').textContent = g.name || '';
    openModal('imageModal');
  }

  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModals(); });

  /* ---------- tabs, View All / View Less, modal close (one delegated listener) ---------- */
  document.addEventListener('click', (e) => {
    const tab = e.target.closest('[data-gallery-filter]');
    if (tab) {
      document.querySelectorAll('[data-gallery-filter]').forEach((b) => b.classList.remove('active'));
      tab.classList.add('active');
      active = tab.getAttribute('data-gallery-filter');
      render();
      return;
    }

    const toggle = e.target.closest('[data-gallery-view-toggle]');
    if (toggle) {
      const bar = $('galleryTabs');
      const open = !bar.classList.contains('show-all');
      bar.classList.toggle('show-all', open);
      document.querySelectorAll('.additional-gallery-category').forEach((b) => {
        b.style.display = open ? 'inline-block' : 'none';
      });
      const all = toggle.querySelector('[data-gallery-view-label="all"]');
      const less = toggle.querySelector('[data-gallery-view-label="less"]');
      if (all) all.hidden = open;
      if (less) less.hidden = !open;
      return;
    }

    if (e.target.hasAttribute('data-close') || e.target.classList.contains('g-modal')) {
      closeModals();
    }
  });

  /* ---------- discourage saving ---------- */
  document.addEventListener('contextmenu', (e) => {
    if (e.target.tagName === 'IMG' && e.target.closest('.gallery-card, .g-modal')) e.preventDefault();
  });
  document.addEventListener('dragstart', (e) => {
    if (e.target.tagName === 'IMG') e.preventDefault();
  });

  /* ---------- language switch ---------- */
  document.addEventListener('languageChanged', load);

  load();
})();