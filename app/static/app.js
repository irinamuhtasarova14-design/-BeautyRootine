const skinLabels = {
  dry: 'Сухая',
  oily: 'Жирная',
  combo: 'Комбинированная',
  sensitive: 'Чувствительная',
  normal: 'Нормальная',
  all: 'Для всех типов'
};
const countryLabels = { Korea: 'Корея', Russia: 'Россия' };
const tones = ['#dce1d6', '#ece0d1', '#e0e6da', '#e1d8d9'];
const isLoggedIn = Boolean(localStorage.getItem('br_token'));

if (isLoggedIn) {
  document.getElementById('auth-btn').href = '/profile';
  document.getElementById('auth-btn-text').textContent = localStorage.getItem('br_username') || 'Профиль';
}

let allProducts = [];
let currentTab = 'catalog';
let favorites = JSON.parse(localStorage.getItem('br_favorites') || '[]');
let usdRate = null;

async function loadExchangeRate() {
  try {
    const res = await fetch('/products/exchange-rate');
    if (res.ok) {
      const data = await res.json();
      usdRate = data.rate_rub;
    }
  } catch (e) {
    console.log('Не удалось загрузить курс валют');
  }
}
loadExchangeRate();

function showAuthToast(message) {
  let toast = document.getElementById('auth-toast');
  if (!toast) {
    toast = document.createElement('div');
    toast.id = 'auth-toast';
    toast.style.cssText = `
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #273A2D;
      color: #F8F6F1;
      padding: 14px 20px;
      border-radius: 14px;
      box-shadow: 0 12px 30px rgba(0,0,0,0.22);
      display: flex;
      align-items: center;
      gap: 14px;
      font-size: 14px;
      z-index: 999;
    `;
    document.body.appendChild(toast);
  }

  toast.innerHTML = `
    <span>${message}</span>
    <a href="/auth" style="background: #F8F6F1; color: #273A2D; padding: 6px 14px; border-radius: 8px; font-weight: 700; text-decoration: none;">Войти</a>
  `;
  toast.style.display = 'flex';

  clearTimeout(window._toastTimer);
  window._toastTimer = setTimeout(() => {
    toast.style.display = 'none';
  }, 4500);
}

async function loadProducts() {
  const params = new URLSearchParams();
  const skin = document.getElementById('f-skin').value;
  const country = document.getElementById('f-country').value;
  const budget = document.getElementById('f-budget').value;
  const ethical = document.getElementById('f-ethical').checked;

  if (skin) params.append('skin_type', skin);
  if (country) params.append('country', country);
  if (budget) params.append('budget', budget);
  if (ethical) params.append('cruelty_free', 'true');

  const res = await fetch('/products/?' + params.toString());
  allProducts = await res.json();
  renderProducts();
}

function toggleFavorite(id) {
  if (!isLoggedIn) {
    showAuthToast('Сначала авторизуйтесь, чтобы добавлять в избранное');
    return;
  }

  if (favorites.includes(id)) {
    favorites = favorites.filter(item => item !== id);
  } else {
    favorites.push(id);
  }
  localStorage.setItem('br_favorites', JSON.stringify(favorites));
  renderProducts();
}

function switchTab(tab) {
  if (tab === 'favorites' && !isLoggedIn) {
    showAuthToast('Сначала авторизуйтесь, чтобы открыть избранное');
    return;
  }

  currentTab = tab;
  const isCat = tab === 'catalog';
  document.getElementById('hero-and-filters').style.display = isCat ? 'block' : 'none';
  document.getElementById('section-title').textContent = isCat ? 'Каталог средств' : 'Избранное';
  document.getElementById('tab-catalog').classList.toggle('active', isCat);
  document.getElementById('tab-favorites').classList.toggle('active', !isCat);
  renderProducts();
}

function createCardElement(p, idx) {
  const isSaved = isLoggedIn && favorites.includes(p.id);
  const article = document.createElement('article');
  article.className = 'card';
  article.onclick = function () { openModal(p); };

  const topDiv = document.createElement('div');
  const imgBox = document.createElement('div');
  imgBox.className = 'card-img';
  imgBox.style.backgroundColor = tones[idx % tones.length];

  const brandStub = document.createElement('span');
  brandStub.textContent = p.brand;
  imgBox.appendChild(brandStub);

  if (p.picture) {
    const img = document.createElement('img');
    img.src = p.picture.startsWith('http') ? p.picture : '/static/images/' + p.picture;
    img.alt = p.name;
    img.onerror = function () { this.remove(); };
    imgBox.appendChild(img);
  }

  const favBtn = document.createElement('button');
  favBtn.type = 'button';
  favBtn.className = 'fav-btn';
  favBtn.textContent = isSaved ? '♥' : '♡';
  favBtn.onclick = function (e) {
    e.stopPropagation();
    toggleFavorite(p.id);
  };
  imgBox.appendChild(favBtn);

  const bodyDiv = document.createElement('div');
  bodyDiv.className = 'card-body';

  const brandP = document.createElement('p');
  brandP.className = 'card-brand';
  brandP.textContent = `${p.brand} • ${countryLabels[p.country] || p.country}`;

  const titleH3 = document.createElement('h3');
  titleH3.className = 'card-title';
  titleH3.textContent = p.name;

  bodyDiv.append(brandP, titleH3);
  topDiv.append(imgBox, bodyDiv);

  const footerDiv = document.createElement('div');
  footerDiv.className = 'card-footer';

  const tagsDiv = document.createElement('div');
  tagsDiv.className = 'tags';

  const skinSpan = document.createElement('span');
  skinSpan.className = 'tag';
  skinSpan.textContent = skinLabels[p.skin_type] || p.skin_type;
  tagsDiv.appendChild(skinSpan);

  if (p.cruelty_free) {
    const cfSpan = document.createElement('span');
    cfSpan.className = 'tag';
    cfSpan.textContent = 'Cruelty-Free';
    tagsDiv.appendChild(cfSpan);
  }

  const priceDiv = document.createElement('div');
  priceDiv.className = 'card-price';
  priceDiv.textContent = p.price.toLocaleString('ru-RU') + ' ₽';

  footerDiv.append(tagsDiv, priceDiv);
  article.append(topDiv, footerDiv);
  return article;
}

function getActiveFiltersText() {
  const parts = [];
  const skin = document.getElementById('f-skin').value;
  const country = document.getElementById('f-country').value;
  const budget = document.getElementById('f-budget').value;
  const ethical = document.getElementById('f-ethical').checked;

  if (skin) parts.push('Кожа: ' + (skinLabels[skin] || skin));
  if (country) parts.push('Страна: ' + (countryLabels[country] || country));
  if (budget) parts.push('До ' + Number(budget).toLocaleString('ru-RU') + ' ₽');
  if (ethical) parts.push('Cruelty-Free');

  return parts.join(' • ');
}

function renderProducts() {
  const badge = document.getElementById('fav-badge');
  badge.textContent = favorites.length;
  badge.classList.toggle('hidden', !isLoggedIn || favorites.length === 0);

  let list = currentTab === 'favorites'
    ? allProducts.filter(p => favorites.includes(p.id))
    : [...allProducts];

  const sort = document.getElementById('sort-select').value;
  if (sort === 'asc') list.sort((a, b) => a.price - b.price);
  if (sort === 'desc') list.sort((a, b) => b.price - a.price);

  const countEl = document.getElementById('results-count');
  const filtersText = getActiveFiltersText();

  if (currentTab === 'favorites') {
    countEl.textContent = `В избранном: ${list.length}`;
  } else if (filtersText) {
    countEl.innerHTML = `Найдено средств: <strong>${list.length}</strong> ` +
      `<button type="button" onclick="resetFilters()" style="margin-left: 10px; background: none; border: none; color: var(--pine); text-decoration: underline; font-weight: 700; cursor: pointer;">Сбросить</button>`;
  } else {
    countEl.textContent = `Показаны все средства: ${list.length}`;
  }

  const grid = document.getElementById('products-grid');
  const empty = document.getElementById('empty-state');

  grid.innerHTML = '';
  if (list.length === 0) {
    empty.classList.remove('hidden');
    return;
  }
  empty.classList.add('hidden');

  list.forEach((product, idx) => {
    grid.appendChild(createCardElement(product, idx));
  });
}

function resetFilters() {
  document.getElementById('filter-form').reset();
  loadProducts();
}

function openModal(p) {
  const modal = document.getElementById('product-modal');
  const img = document.getElementById('modal-img');

  if (p.picture) {
    img.src = p.picture.startsWith('http') ? p.picture : '/static/images/' + p.picture;
    img.alt = p.name;
    img.style.display = 'block';
    img.onerror = function () { this.style.display = 'none'; };
  } else {
    img.style.display = 'none';
  }

  document.getElementById('modal-brand').textContent = `${p.brand} • ${countryLabels[p.country] || p.country}`;
  document.getElementById('modal-title').textContent = p.name;
  const rateHint = usdRate
    ? ` <span style="font-size: 13px; font-weight: 500; color: var(--muted);">(≈ $${(p.price / usdRate).toFixed(1)} по курсу ЦБ: ${usdRate} ₽)</span>`
    : '';
  document.getElementById('modal-price').innerHTML = p.price.toLocaleString('ru-RU') + ' ₽' + rateHint;

  const tagsBox = document.getElementById('modal-tags');
  tagsBox.innerHTML = `<span class="tag">${skinLabels[p.skin_type] || p.skin_type}</span>`;
  if (p.cruelty_free) {
    tagsBox.innerHTML += `<span class="tag">Cruelty-Free</span>`;
  }

  const favBtn = document.getElementById('modal-fav-btn');
  const updateModalBtn = () => {
    if (!isLoggedIn) {
      favBtn.textContent = '♡ Войти, чтобы добавить в избранное';
      return;
    }
    const isSaved = favorites.includes(p.id);
    favBtn.textContent = isSaved ? '♥ Убрать из избранного' : '♡ Добавить в избранное';
  };
  updateModalBtn();

  favBtn.onclick = function () {
    toggleFavorite(p.id);
    updateModalBtn();
  };

  modal.classList.remove('hidden');
}

function closeModal() {
  document.getElementById('product-modal').classList.add('hidden');
}

function closeModalOnBg(e) {
  if (e.target.id === 'product-modal') closeModal();
}

document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape') closeModal();
});

document.getElementById('filter-form').addEventListener('submit', async function (e) {
  e.preventDefault();
  await loadProducts();
  document.getElementById('section-title').scrollIntoView({ behavior: 'smooth', block: 'start' });
});

loadProducts();

