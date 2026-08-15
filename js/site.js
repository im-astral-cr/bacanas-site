/* Bacanas — basket, drawer and nav behaviour. Client-side only (demo build):
   the production site puts this on Shopify — see README. */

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

function drawerEls() {
  return {
    drawer: document.getElementById('basket-drawer'),
    backdrop: document.getElementById('drawer-backdrop'),
    lines: document.getElementById('drawer-lines'),
    foot: document.getElementById('drawer-foot')
  };
}

function openBasket() {
  const { drawer, backdrop } = drawerEls();
  if (!drawer) return;
  renderBasket();
  drawer.classList.add('open');
  backdrop.classList.add('open');
  drawer.querySelector('button, a')?.focus();
}

function closeBasket() {
  const { drawer, backdrop } = drawerEls();
  if (!drawer) return;
  drawer.classList.remove('open');
  backdrop.classList.remove('open');
}

function renderBasket() {
  document.querySelectorAll('[data-basket-count]').forEach(el => {
    el.textContent = 'Basket (' + Basket.count() + ')';
  });

  const { lines, foot } = drawerEls();
  if (!lines) return;

  const b = Basket.read();
  const ids = Object.keys(b).filter(id => PRODUCTS[id]);

  if (!ids.length) {
    lines.innerHTML =
      '<p style="padding:28px 24px; color:var(--n500); font-size:14px;">Your basket is empty.</p>' +
      '<div style="padding:0 24px;"><a class="btn btn-cream" href="shop.html">Shop the sauces</a></div>';
    foot.innerHTML = '';
    return;
  }

  lines.innerHTML = ids.map(id => {
    const p = PRODUCTS[id], q = b[id];
    return `<div class="drawer-line">
      <img src="${p.img}" alt="${p.title}">
      <div>
        <div style="font-weight:800; font-size:16px; letter-spacing:-0.01em;">${p.title}</div>
        <div style="font-size:13px; color:var(--n400); margin:2px 0 10px;">${gbp(p.price)}</div>
        <div style="display:flex; align-items:center; gap:14px;">
          <div class="qty">
            <button type="button" aria-label="Decrease quantity of ${p.title}" onclick="Basket.set('${id}', ${q - 1})">−</button>
            <span aria-live="polite">${q}</span>
            <button type="button" aria-label="Increase quantity of ${p.title}" onclick="Basket.set('${id}', ${q + 1})">+</button>
          </div>
          <button type="button" class="line-remove" onclick="Basket.set('${id}', 0)">Remove</button>
        </div>
      </div>
      <div style="font-weight:800; font-size:16px;">${gbp(p.price * q)}</div>
    </div>`;
  }).join('');

  const sub = Basket.subtotal();
  const toFree = Math.max(0, FREE_DELIVERY - sub);
  const pct = Math.min(100, (sub / FREE_DELIVERY) * 100);
  foot.innerHTML = `
    <div class="micro" style="color:var(--n500);">${
      toFree > 0
        ? gbp(toFree) + ' to free UK delivery'
        : 'Free UK delivery unlocked'
    }</div>
    <div class="ship-rule"><div style="width:${pct}%"></div></div>
    <div style="display:flex; justify-content:space-between; align-items:baseline; margin-bottom:16px;">
      <span class="navlink">Subtotal</span>
      <span style="font-weight:800; font-size:22px;">${gbp(sub)}</span>
    </div>
    <a class="btn btn-cream btn-block" href="checkout.html">Checkout</a>`;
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
    '<p style="font-size:14px; line-height:1.7; margin:0;">' +
    'Thank you — your ten per cent code is <strong style="letter-spacing:0.08em;">' + DISCOUNT_CODE + '</strong>. ' +
    'Use it at checkout on your first order.' +
    '<br><span class="micro" style="color:var(--n500);">Demo build — on the live site this is emailed as a single-use code.</span></p>';
}

/* ── boot ───────────────────────────────────────────────────────── */

document.addEventListener('DOMContentLoaded', () => {
  renderBasket();
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { closeBasket(); toggleMenu(false); }
  });
});
