/* Bacanas — basket, drawer and nav behaviour. Client-side only (demo build):
   the production site puts this on Shopify, see README. */

const PRODUCTS = {
  'chimi-churri': {
    title: 'Chimi Churri', price: 6.95, img: 'assets/jar-chimichurri.jpg',
    url: 'product-chimi-churri.html'
  },
  'chilli-churri': {
    title: 'Chilli Churri', price: 6.95, img: 'assets/jar-chillichurri.jpg',
    url: 'product-chilli-churri.html'
  },
  'aubergines-escabeche': {
    title: 'Aubergines Escabeche', price: 5.50, img: 'assets/jar-aubergines.png',
    url: 'product-aubergines-escabeche.html'
  },
  'gift-box': {
    title: 'Chimi + Chilli Gift Box', price: 19.95, img: 'assets/jar-pair.jpg',
    url: 'product-gift-box.html'
  }
};

const FREE_DELIVERY = 30;
const DELIVERY_RATE = 3.95;
const DISCOUNT_CODE = 'PRIMERJAR10'; // issued by the newsletter sign-up (demo)

const Basket = {
  read() {
    try { return JSON.parse(localStorage.getItem('bacanas-basket')) || {}; }
    catch { return {}; }
  },
  write(b) {
    localStorage.setItem('bacanas-basket', JSON.stringify(b));
    renderBasket();
  },
  add(id, qty = 1) {
    const b = this.read();
    b[id] = (b[id] || 0) + qty;
    this.write(b);
  },
  set(id, qty) {
    const b = this.read();
    if (qty <= 0) delete b[id]; else b[id] = qty;
    this.write(b);
  },
  clear() { this.write({}); },
  count() { return Object.values(this.read()).reduce((a, n) => a + n, 0); },
  subtotal() {
    return Object.entries(this.read())
      .reduce((a, [id, n]) => a + (PRODUCTS[id] ? PRODUCTS[id].price * n : 0), 0);
  }
};

const gbp = n => '£' + n.toFixed(2);

/* ── drawer ─────────────────────────────────────────────────────── */

function openBasket() {
  const drawer = document.getElementById('basket-drawer');
  if (!drawer) return;
  renderBasket();
  drawer.classList.add('open');
  document.getElementById('drawer-backdrop').classList.add('open');
  drawer.querySelector('button, a')?.focus();
}

function closeBasket() {
  const drawer = document.getElementById('basket-drawer');
  if (!drawer) return;
  drawer.classList.remove('open');
  document.getElementById('drawer-backdrop').classList.remove('open');
}

function renderBasket() {
  const count = Basket.count();
  document.querySelectorAll('[data-basket-count]').forEach(el => {
    el.textContent = 'Basket (' + count + ')';
  });
  document.querySelectorAll('[data-basket-title]').forEach(el => {
    el.textContent = count ? 'Your basket (' + count + ')' : 'Your basket';
  });

  const lines = document.getElementById('drawer-lines');
  const foot = document.getElementById('drawer-foot');
  if (!lines) return;

  const b = Basket.read();
  const ids = Object.keys(b).filter(id => PRODUCTS[id]);

  if (!ids.length) {
    lines.innerHTML =
      '<div style="padding:36px 24px;">' +
      '<p style="color:var(--soft); font-size:15px; margin-bottom:20px;">Your basket is empty.</p>' +
      '<a class="btn btn-terra" href="shop.html">Shop the sauces</a></div>';
    foot.innerHTML = '';
    return;
  }

  lines.innerHTML = ids.map(id => {
    const p = PRODUCTS[id], q = b[id];
    return `<div class="drawer-line">
      <a href="${p.url}"><img src="${p.img}" alt="${p.title}"></a>
      <div>
        <div style="font-weight:700; font-size:16px; letter-spacing:-0.02em;">${p.title}</div>
        <div style="font-size:14px; color:var(--soft); margin:2px 0 10px;">${gbp(p.price)}</div>
        <div style="display:flex; align-items:center; gap:14px;">
          <div class="qty">
            <button type="button" aria-label="Decrease quantity of ${p.title}" onclick="Basket.set('${id}', ${q - 1})">−</button>
            <span aria-live="polite">${q}</span>
            <button type="button" aria-label="Increase quantity of ${p.title}" onclick="Basket.set('${id}', ${q + 1})">+</button>
          </div>
          <button type="button" class="line-remove" onclick="Basket.set('${id}', 0)">Remove</button>
        </div>
      </div>
      <div style="font-weight:700; font-size:16px;">${gbp(p.price * q)}</div>
    </div>`;
  }).join('');

  const sub = Basket.subtotal();
  const toFree = Math.max(0, FREE_DELIVERY - sub);
  const pct = Math.min(100, (sub / FREE_DELIVERY) * 100);
  foot.innerHTML = `
    <div style="font-size:13.5px; color:var(--soft);">${
      toFree > 0
        ? '<b style="color:var(--ink);">' + gbp(toFree) + '</b> to free UK delivery'
        : '<b style="color:var(--green);">Free UK delivery unlocked</b>'
    }</div>
    <div class="ship-track"><div style="width:${pct}%"></div></div>
    <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:16px;">
      <span style="font-weight:600;">Subtotal</span>
      <span style="font-weight:700; font-size:22px; letter-spacing:-0.02em;">${gbp(sub)}</span>
    </div>
    <a class="btn btn-terra btn-block" href="checkout.html">Checkout</a>`;
}

/* ── add-to-basket + toast ──────────────────────────────────────── */

let toastTimer;
function addToBasket(id, qty = 1) {
  Basket.add(id, qty);
  const t = document.getElementById('toast');
  if (t && PRODUCTS[id]) {
    t.textContent = PRODUCTS[id].title + ' added to basket';
    t.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove('show'), 2400);
  }
}

/* ── mobile menu ────────────────────────────────────────────────── */

function toggleMenu(force) {
  const m = document.getElementById('menu-drawer');
  if (m) m.classList.toggle('open', force);
}

/* ── newsletter (demo: shows the code instead of emailing it) ───── */

function newsletterSignup(e) {
  e.preventDefault();
  const form = e.target;
  const email = form.querySelector('input[type="email"]');
  if (!email.value || !email.checkValidity()) { email.reportValidity(); return; }
  form.innerHTML =
    '<div class="note note-green" style="width:100%;">' +
    'Thank you. Your ten per cent code is <strong style="color:var(--ink); letter-spacing:0.06em;">' + DISCOUNT_CODE + '</strong>, ' +
    'use it at checkout on your first order.<br>' +
    '<span style="font-size:13px; color:var(--softer);">Demo build: on the live site this is emailed as a single-use code.</span></div>';
}

/* ── boot ───────────────────────────────────────────────────────── */

document.addEventListener('DOMContentLoaded', () => {
  renderBasket();

  // mark the current page in the nav
  const here = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('#nav-links a').forEach(a => {
    if (a.getAttribute('href') === here) a.setAttribute('aria-current', 'page');
  });

  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { closeBasket(); toggleMenu(false); }
  });
});
