(function () {
  const $ = (id) => document.getElementById(id);
  const CATEGORIES = {
    film_bw: 'Film Black & White', film_color: 'Film Colour', digital: 'Digital',
    published: 'Published', film_workshop: 'Film Workshop',
    award_ceremony: 'Award Ceremony', events: 'Events', travel: 'Travel', personal: 'Personal'
  };
  const GROUP_B = ['published', 'film_workshop', 'award_ceremony', 'events', 'travel'];

  let items = [];
  let editingGalleryId = null;
  const msg = $('gFormMsg');

  const opts = Object.entries(CATEGORIES)
    .map(([k, v]) => '<option value="' + k + '">' + v + '</option>').join('');
  $('gCategory').innerHTML = opts;
  $('gFilter').innerHTML = '<option value="all">All</option>' + opts;

  function syncFields() {
    const c = $('gCategory').value;
    $('gNameBox').style.display = c === 'personal' ? 'none' : '';
    $('gDescBox').style.display = GROUP_B.includes(c) ? '' : 'none';
    const isUrl = $('gSource').value === 'url';
    $('gFile').style.display = isUrl ? 'none' : '';
    $('gUrl').style.display = isUrl ? '' : 'none';
  }
  $('gCategory').onchange = syncFields;
  $('gSource').onchange = syncFields;

  async function loadGallery() {
    const r = await fetch('/api/admin/gallery');
    if (!r.ok) return;
    items = await r.json();
    $('gCount').textContent = items.length;
    render();
  }
  window.loadGallery = loadGallery;

  function render() {
    const f = $('gFilter').value;
    const shown = f === 'all' ? items : items.filter(i => i.category === f);
    const box = $('gCards');
    box.innerHTML = '';
    if (!shown.length) { box.textContent = 'No photos yet.'; return; }

    shown.forEach(g => {
      const ta = (g.translations && g.translations.ta) || {};

      const card = document.createElement('div');
      card.className = 'card';

      const row = document.createElement('div');
      row.style.cssText = 'display:flex;align-items:center;gap:.8rem';
      const img = document.createElement('img');
      img.src = g.imagePath;
      img.style.cssText = 'width:80px;height:60px;object-fit:cover;border-radius:4px';
      const text = document.createElement('div');
      const name = document.createElement('strong');
      name.textContent = g.name || '(no name)';
      const meta = document.createElement('small');
      meta.textContent = CATEGORIES[g.category];
      text.append(name, meta);
      row.append(img, text);

      const icons = document.createElement('div');
      icons.className = 'icons';
      icons.innerHTML = '<button class="editBtn" title="Edit">✏️</button><button class="delBtn" title="Delete">🗑️</button>';

      icons.querySelector('.editBtn').onclick = () => {
        editingGalleryId = g._id;
        $('gForm').reset();
        $('gFormTitle').textContent = 'Edit photo';
        $('gCategory').value = g.category;
        $('gSource').value = g.imageSource;
        $('gUrl').value = g.imageSource === 'url' ? g.imagePath : '';
        $('gName').value = g.name || '';
        $('gTaName').value = ta.name || '';
        $('gDesc').value = g.description || '';
        $('gTaDesc').value = ta.description || '';
        msg.textContent = '';
        syncFields();
        showOnly('gFormView');
      };

      icons.querySelector('.delBtn').onclick = async () => {
        if (!confirm('Delete this photo?')) return;
        const r = await fetch('/api/admin/gallery/' + g._id, { method: 'DELETE' });
        if (r.status === 401) { goLogin(); return; }
        if (r.ok) loadGallery();
        else alert('Delete failed: ' + r.status);
      };

      card.append(row, icons);
      box.appendChild(card);
    });
  }

  $('gFilter').onchange = render;
  $('navGallery').onclick = () => { showOnly('galleryView'); loadGallery(); };

  $('gCreateBtn').onclick = () => {
    $('gForm').reset();
    editingGalleryId = null;
    $('gFormTitle').textContent = 'New photo';
    if ($('gFilter').value !== 'all') $('gCategory').value = $('gFilter').value;
    msg.textContent = '';
    syncFields();
    showOnly('gFormView');
  };

  $('gCancelBtn').onclick = () => showOnly('galleryView');

  $('gForm').onsubmit = async (e) => {
    e.preventDefault();
    msg.style.color = '#5be39a';
    msg.textContent = '';

    const fd = new FormData($('gForm'));
    if ($('gSource').value === 'url') fd.delete('image');
    else fd.delete('imageUrl');

    const file = $('gFile').files[0];
    if ($('gSource').value === 'upload' && file && file.size > 3 * 1024 * 1024) {
      msg.style.color = '#ff6b6b';
      msg.textContent = 'Image must be 3MB or less';
      return;
    }

    const url = editingGalleryId
      ? '/api/admin/gallery/' + editingGalleryId
      : '/api/admin/gallery';

    const r = await fetch(url, { method: editingGalleryId ? 'PUT' : 'POST', body: fd });
    if (r.status === 401) { goLogin(); return; }

    const data = await r.json().catch(() => ({}));
    if (r.ok) {
      msg.textContent = 'Saved successfully';
      loadGallery();
      setTimeout(() => showOnly('galleryView'), 1000);
    } else {
      msg.style.color = '#ff6b6b';
      msg.textContent = data.error || ('Save failed: ' + r.status);
    }
  };

  loadGallery(); // fills the count in the nav on page load
})();