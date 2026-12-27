/* Quantocos — fifth feature set. Runs after motion.js. */
(function () {
  'use strict';
  var F = window.QF, C = window.QC, d = document, w = window; if (!F) return;
  var $ = F.$, $$ = F.$$, el = F.el, reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches, fine = w.matchMedia('(hover:hover) and (pointer:fine)').matches, IO = 'IntersectionObserver' in w, NS = 'http://www.w3.org/2000/svg';
  function svg(n, a, p) { var x = d.createElementNS(NS, n); Object.keys(a).forEach(function (k) { x.setAttribute(k, a[k]); }); if (p) p.appendChild(x); return x; }
  function loop(node, step, gap) {
    var vis = false, raf = 0, last = 0;
    function frame(t) { raf = 0; if (!vis || d.hidden) return; if (gap && t - last < gap) { kick(); return; } last = t; if (step(t)) kick(); }
    function kick() { if (vis && !raf) raf = requestAnimationFrame(frame); }
    if (IO) new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; kick(); }).observe(node); else vis = true;
    d.addEventListener('visibilitychange', kick); return kick;
  }
  var text = function (h) { return [].map.call(h.childNodes, function (n) { return n.nodeName === 'BR' ? ' ' : n.textContent; }).join('').replace(/\s+/g, ' ').trim(); };

  /* ---------- Turning words around the next-page arrow ---------- */
  F.each('.un-a', function (a) {
    var s = svg('svg', { 'class': 'un-r', viewBox: '0 0 160 160', 'aria-hidden': 'true' }, a); svg('path', { id: 'un-c', d: 'M80 80m-66 0a66 66 0 1 1 132 0a66 66 0 1 1 -132 0', fill: 'none' }, svg('defs', {}, s));
    var tp = svg('textPath', { href: '#un-c', textLength: 408 }, svg('text', {}, s)); tp.textContent = 'Keep exploring  ·  Next page  ·  Keep exploring  ·  Next page  ·  ';
  });

  /* ---------- Sparks from a click on a button ---------- */
  if (!reduce) d.addEventListener('click', function (e) {
    if (!e.clientX || !e.target.closest('.btn,.circle-btn,.un-a')) return;
    var s = svg('svg', { viewBox: '-40 -40 80 80', width: 80, height: 80, 'aria-hidden': 'true' }, d.body); s.style.cssText = 'position:fixed;z-index:130;pointer-events:none;left:' + (e.clientX - 40) + 'px;top:' + (e.clientY - 40) + 'px';
    for (var i = 0; i < 8; i++) { var l = svg('line', { x1: 0, y1: -14, x2: 0, y2: -26, stroke: ['#2DD4BF', '#86EFAC', '#F2D582', '#FB923C', '#F87171'][i % 5], 'stroke-width': 2.5, 'stroke-linecap': 'round', transform: 'rotate(' + i * 45 + ')', pathLength: 1, 'stroke-dasharray': '1' }, s); l.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0, offset: .4 }, { strokeDashoffset: -1 }], { duration: 480, easing: 'ease-out', fill: 'forwards' }); }
    setTimeout(function () { s.remove(); }, 500);
  });

  /* ---------- Scroll island: where you are, and the way to the rest ---------- */
  w.QJ(function () {
    if ($('.subnav,.srail,.nf') || !IO) return;
    var secs = $$('main section h2, main .prose h2').filter(function (h) { return !h.closest('.sr-only,aside,dialog,.pf,li') && !h.classList.contains('sr-only') && text(h); }); if (secs.length < 3) return;
    var n = el('nav', 'isl'), b = el('button'), t = el('span'), wrap = el('div', 'isl-l'), ul = el('ul'), links = []; n.setAttribute('aria-label', 'On this page'); b.type = 'button'; b.setAttribute('aria-expanded', 'false');
    var s = svg('svg', { viewBox: '0 0 36 36', 'aria-hidden': 'true' }); svg('circle', { cx: 18, cy: 18, r: 15.9 }, s); svg('circle', { cx: 18, cy: 18, r: 15.9 }, s);
    var c = svg('svg', { viewBox: '0 0 24 24', 'class': 'ch', fill: 'none', stroke: 'currentColor', 'stroke-width': 2, 'aria-hidden': 'true' }); svg('path', { d: 'm6 15 6-6 6 6' }, c);
    secs.forEach(function (h, i) { if (!h.id) h.id = 'part-' + (i + 1); var a = el('a', '', text(h)); a.href = '#' + h.id; a.addEventListener('click', function () { open(false); }); var li = el('li'); li.appendChild(a); ul.appendChild(li); links.push(a); });
    b.append(s, t, c); wrap.appendChild(ul); n.append(wrap, b); d.body.appendChild(n);
    function open(v) { n.classList.toggle('open', v); b.setAttribute('aria-expanded', String(v)); }
    b.addEventListener('click', function () { open(!n.classList.contains('open')); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && n.classList.contains('open')) { open(false); b.focus(); } });
    d.addEventListener('pointerdown', function (e) { if (!n.contains(e.target)) open(false); });
    /* observers report changes, so nothing is measured while the page scrolls */
    var at = -1, past = false, end = false, busy = new Set(), above = new Set(), wait = 0;
    function watch(list, margin, fn) { var io = new IntersectionObserver(function (en) { en.forEach(fn); later(); }, { rootMargin: margin }); list.forEach(function (x) { io.observe(x); }); }
    function later() { if (!wait) wait = setTimeout(upd, 60); }
    watch(secs, '0px 0px -50% 0px', function (x) { if (x.isIntersecting || x.boundingClientRect.top < 0) above.add(x.target); else above.delete(x.target); });
    watch($$('.lab-b,.sph-b,.ly-b'), '-88% 0px -60px 0px', function (x) { if (x.isIntersecting) busy.add(x.target); else busy.delete(x.target); });   /* stays out of the way of anything you can play with */
    watch([$('.un') || $('footer')], '0px 0px -45% 0px', function (x) { end = x.isIntersecting || x.boundingClientRect.top < 0; });
    w.QS(w.QV.h * .6, function (p) { past = p; later(); });
    function upd() {
      wait = 0; var k = 0; secs.forEach(function (h, i) { if (above.has(h)) k = i; });
      var show = past && !end && !$('.ls:not([hidden])') && (n.contains(d.activeElement) || !busy.size); n.classList.toggle('show', show); if (!show) open(false);
      if (k !== at) { at = k; n.style.setProperty('--p', ((k + 1) / secs.length).toFixed(3)); t.textContent = links[k].textContent; links.forEach(function (a, i) { if (i === k) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); }); }
    }
  });

  /* ---------- Rows with a gliding band ---------- */
  if (fine && !reduce) F.each('.rrow,.crow', function (r) {
    var b = null, side = function (e) { var q = r.getBoundingClientRect(); return e.clientY < q.top + q.height / 2 ? '-101%' : '101%'; };
    r.classList.add('fw');
    r.addEventListener('mouseenter', function (e) {
      if (!b) { b = el('div', 'fw-b'); b.setAttribute('aria-hidden', 'true'); var s = el('span'), t = $('.t', r).textContent; for (var i = 0; i < 12; i++) s.append(d.createTextNode(t), el('i')); b.appendChild(s); r.appendChild(b); }
      b.style.transition = 'none'; b.style.setProperty('--from', side(e)); b.offsetWidth; b.style.transition = ''; b.classList.add('in');
    });
    r.addEventListener('mouseleave', function (e) { if (b) { b.style.setProperty('--from', side(e)); b.classList.remove('in'); } });
  });

  /* ---------- Contour lines that rise under the pointer ---------- */
  F.each('.s-void:has(.vals),.s-void:has(.pt-ico):has(.cards),.stats.three', function (q) {
    var s = q.closest('section'); if ($('.tp', s)) return; var cv = el('canvas', 'tp'), cx = cv.getContext('2d'), W = 0, H = 0, G = w.QV.w < 700 ? 34 : 28, mx = -9, my = -9, hx = -9, hy = -9, hill = 0, over = false;
    cv.setAttribute('aria-hidden', 'true'); s.classList.add('has-tp'); s.prepend(cv); var nw = 0, nh = 0, still = false, st = 0;
    if ('ResizeObserver' in w) new ResizeObserver(function (en) { nw = Math.round(en[0].contentRect.width); nh = Math.round(cv.clientHeight); }).observe(cv);
    w.addEventListener('scroll', function () { if (!st) { still = true; st = setTimeout(function () { st = 0; still = false; }, 160); } }, { passive: true });
    s.addEventListener('pointermove', function (e) { var r = s.getBoundingClientRect(); mx = (e.clientX - r.left) / G; my = (e.clientY - r.top) / G; if (!over) { hx = mx; hy = my; } over = true; }); s.addEventListener('pointerleave', function () { over = false; });
    loop(s, function (now) {
      if (!nw || (still && W && !over)) return true; if (W !== nw || H !== nh) { W = nw; H = nh; cv.width = W; cv.height = H; }
      var t = reduce ? 3 : now / 6500, nx = Math.ceil(W / G) + 1, ny = Math.ceil(H / G) + 1, f = [], x, y; hx += (mx - hx) * .12; hy += (my - hy) * .12; hill += ((over ? 1.5 : 0) - hill) * .07;
      for (y = 0; y < ny; y++) for (x = 0; x < nx; x++) { var u = x * .115, v = y * .15, h = Math.sin(u + t) + Math.sin(v * 1.2 - t * .7 + u * .4) + Math.sin((u - v) * .8 + t * .5) * .8 + Math.sin(Math.sqrt((u - 4) * (u - 4) + (v - 2) * (v - 2)) * 1.5 - t * .4) * .6, a = x - hx, b = y - hy; f.push(h + hill * Math.exp(-(a * a + b * b) / 26)); }
      cx.clearRect(0, 0, W, H);
      for (var l = 0; l < 11; l++) {
        var k = -2.6 + l * .56; cx.strokeStyle = l === 8 ? 'rgba(242,213,130,.4)' : l === 3 ? 'rgba(45,212,191,.3)' : 'rgba(243,241,234,.1)'; cx.lineWidth = 1; cx.beginPath();
        for (y = 0; y < ny - 1; y++) for (x = 0; x < nx - 1; x++) {
          var i = y * nx + x, A = f[i], B = f[i + 1], D = f[i + nx], E = f[i + nx + 1], p = [];
          if (A > k !== B > k) p.push(x + (k - A) / (B - A), y); if (B > k !== E > k) p.push(x + 1, y + (k - B) / (E - B)); if (D > k !== E > k) p.push(x + (k - D) / (E - D), y + 1); if (A > k !== D > k) p.push(x, y + (k - A) / (D - A));
          for (var m = 0; m + 3 < p.length; m += 4) { cx.moveTo(p[m] * G, p[m + 1] * G); cx.lineTo(p[m + 2] * G, p[m + 3] * G); }
        }
        cx.stroke();
      }
      return !reduce;
    }, 40)();
  });

  /* ---------- Form progress ---------- */
  F.each('form[data-relay]:not([data-steps])', function (f) {
    var need = $$('[required]', f), row = $('.submit-row', f); if (need.length < 2 || !row) return;
    var p = el('div', 'fp'), t = el('span'), b = el('i'); p.append(t, b); row.before(p);
    function upd() { var n = need.filter(function (x) { return x.value.trim() && x.validity.valid; }).length; b.style.setProperty('--p', n / need.length); t.textContent = n === need.length ? 'Ready to send.' : n + ' of ' + need.length + ' required details filled in.'; }
    f.addEventListener('input', upd); f.addEventListener('reset', function () { setTimeout(upd); }); upd();
  });

  /* ---------- Printed estimate ---------- */
  F.each('[data-estimator]', function (g) {
    var copy = $('[data-copy]', g), list = $('.est-list', g); if (!copy || !list) return; var host = copy.parentNode, b = el('button', copy.className, 'Print estimate'), out = null; b.type = 'button'; host.insertBefore(b, copy);
    function clear() { if (out) { out.remove(); out = null; b.textContent = 'Print estimate'; } b.disabled = !list.children.length; }
    new MutationObserver(clear).observe(list, { childList: true }); clear();
    b.addEventListener('click', function () {
      clear(); out = el('div', 'rcp'); out.setAttribute('role', 'status'); var v = el('div', 'rcp-v'), q = el('div'), p = el('div', 'rcp-p'), ul = el('ul'), tot = el('p', 'rcp-t'), code = el('div', 'rcp-c');
      $$('li', list).forEach(function (l) { ul.appendChild(l.cloneNode(true)); }); tot.append(el('span', '', $('[data-est-money]', g).textContent), el('span', '', list.children.length + (list.children.length === 1 ? ' line' : ' lines')));
      var seed = list.textContent.length * 7 + list.children.length; for (var i = 0; i < 46; i++) { seed = (seed * 73 + 41) % 997; var s = el('i'); s.style.flex = 1 + seed % 3; if (i % 2) s.style.background = 'none'; code.appendChild(s); }
      p.append(el('h3', '', 'Quantocos estimate'), el('p', '', new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' })), ul, tot, el('p', '', 'Arithmetic at $25 a credit, not a quote.'), code);
      q.appendChild(p); v.appendChild(q); out.append(el('div', 'rcp-s'), v); host.after(out); out.offsetWidth; out.classList.add('out'); b.textContent = 'Print again';
      setTimeout(function () { if (out) out.scrollIntoView({ block: 'nearest', behavior: reduce ? 'auto' : 'smooth' }); }, 1500);
    });
  });

  /* ---------- Lens on photos ---------- */
  if (fine) F.each('.ktile', function (t) {
    var im = $('img', t), l = null; if (!im) return; t.classList.add('fw');
    t.addEventListener('pointermove', function (e) {
      var r = t.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, Z = 2.1; if (!im.naturalWidth) return;
      if (!l) { l = el('span', 'lens'); l.setAttribute('aria-hidden', 'true'); t.appendChild(l); }
      var k = Math.max(r.width / im.naturalWidth, r.height / im.naturalHeight), iw = im.naturalWidth * k, ih = im.naturalHeight * k;
      if (!l.style.backgroundImage) l.style.backgroundImage = 'url("' + im.currentSrc + '")';
      l.style.backgroundSize = iw * Z + 'px ' + ih * Z + 'px'; l.style.backgroundPosition = 83 - (x + (iw - r.width) / 2) * Z + 'px ' + (83 - (y + (ih - r.height) / 2) * Z) + 'px'; l.style.transform = 'translate(' + (x - 85) + 'px,' + (y - 85) + 'px)'; l.classList.add('in');
    });
    t.addEventListener('pointerleave', function () { if (l) l.classList.remove('in'); });
  });

  /* ---------- Lab: rewrite, word by word ---------- */
  F.each('[data-diff]', function (b) {
    var hs = $$('[data-df]', b), say = $('[data-df-say]', b);
    function tell() { var left = hs.filter(function (h) { return !/yes|no/.test(h.className); }).length, y = hs.filter(function (h) { return h.classList.contains('yes'); }).length; say.textContent = left ? left + (left === 1 ? ' suggestion' : ' suggestions') + ' to review.' : 'Reviewed. You accepted ' + y + ' of ' + hs.length + '.'; }
    hs.forEach(function (h) { $('.df-n', h).addEventListener('click', function () { h.className = h.classList.contains('yes') ? 'df' : 'df yes'; tell(); }); $('.df-o', h).addEventListener('click', function () { h.className = h.classList.contains('no') ? 'df' : 'df no'; tell(); }); });
    $('[data-df-all]', b).addEventListener('click', function () { hs.forEach(function (h, i) { setTimeout(function () { h.className = 'df yes'; tell(); }, reduce ? 0 : i * 220); }); });
    $('[data-df-reset]', b).addEventListener('click', function () { hs.forEach(function (h) { h.className = 'df'; }); tell(); });
  });

  /* ---------- Lab: resizable page ---------- */
  F.each('[data-resize]', function (b) {
    var s = $('.rz-s', b), win = $('.rz-w', b), r = $('.rz-r', b), out = $('[data-rz-out]', b), bs = $$('[data-w]', b), grip = el('span', 'rz-g'), drag = false, raf = 0, cur = 0; win.appendChild(grip);
    /* on a small screen the page keeps its true width and is shown scaled down */
    var small = function () { return s.clientWidth < 640; }, target = function (x) { var v = +x.getAttribute('data-w'); return small() ? v : Math.min(s.clientWidth, v); };
    function set(px) { var m = s.clientWidth; cur = px; win.style.zoom = ''; win.style.maxWidth = ''; if (small()) { win.style.maxWidth = 'none'; win.style.width = px + 'px'; win.style.zoom = Math.min(1, m / px); r.value = px; out.textContent = Math.round(px) + ' px wide'; bs.forEach(function (x) { x.setAttribute('aria-pressed', String(Math.abs(target(x) - px) < 6)); }); return; } px = Math.max(Math.min(300, m), Math.min(m, px)); win.style.width = px + 'px'; var k = Math.round(px / m * 1200 / 10) * 10; if (m < 900) k = Math.round(px); r.value = k; out.textContent = Math.round(px) + ' px wide'; bs.forEach(function (x) { x.setAttribute('aria-pressed', String(Math.abs(Math.min(m, +x.getAttribute('data-w')) - px) < 6)); }); }
    function glide(to) { cancelAnimationFrame(raf); if (reduce) return set(to); (function go() { var c = cur, n = c + (to - c) * .16; if (Math.abs(to - n) < 1.5) set(to); else { set(n); raf = requestAnimationFrame(go); } })(); }
    grip.addEventListener('pointerdown', function (e) { drag = true; cancelAnimationFrame(raf); grip.setPointerCapture(e.pointerId); e.preventDefault(); });
    grip.addEventListener('pointermove', function (e) { if (drag) set(e.clientX - win.getBoundingClientRect().left); }); ['pointerup', 'pointercancel'].forEach(function (k) { grip.addEventListener(k, function () { drag = false; }); });
    bs.forEach(function (x) { x.addEventListener('click', function () { glide(target(x)); }); });
    r.addEventListener('input', function () { set(small() ? +r.value : s.clientWidth * r.value / 1200); });
    if ('ResizeObserver' in w) { var W = 0; new ResizeObserver(function () { if (s.clientWidth !== W) { W = s.clientWidth; set(small() ? 340 : W); } }).observe(s); }
  });

  /* ---------- Lab: confidence threshold ---------- */
  F.each('[data-threshold]', function (b) {
    var r = $('input', b), out = $('output', b), rs = $$('rect', b), say = $('[data-th-say]', b), seen = false;
    function set() {
      var t = +r.value, hit = 0, miss = 0, bad = 0; out.textContent = t + '%';
      rs.forEach(function (x) { var on = +x.getAttribute('data-c') >= t, real = x.getAttribute('data-t') === '1'; if (real) { if (on) hit++; else miss++; } else if (on) bad++; x.setAttribute('class', on ? '' : real ? 'miss' : 'off'); });
      [['hit', hit], ['miss', miss], ['bad', bad]].forEach(function (p) { $('[data-th=' + p[0] + ']', b).textContent = p[1]; });
      say.textContent = bad > 3 ? 'Too eager. Roofs and containers are being counted as vehicles.' : miss > 6 ? 'Too strict. Real vehicles are slipping past.' : !bad && miss < 6 ? 'No false alarms. A person checks the few it is unsure about.' : 'Close. A person checks the uncertain ones.';
    }
    r.addEventListener('input', function () { seen = true; set(); }); set();
    if (!reduce && IO) { var io = new IntersectionObserver(function (en) { if (!en[0].isIntersecting) return; io.disconnect(); var t0 = performance.now(); (function go(t) { if (seen) return; var k = Math.min(1, Math.max(0, (t - t0 - 600) / 2200)); r.value = 25 + 47 * k * k * (3 - 2 * k); set(); if (k < 1) requestAnimationFrame(go); })(t0); }, { threshold: .5 }); io.observe(b); }
  });

  /* ---------- Lab: own, buy or rent ---------- */
  F.each('[data-own]', function (b) {
    var a = {}, v = $('[data-own-v]', b), y = $('[data-own-w]', b), bs = $$('[data-k]', b);
    bs.forEach(function (x) { x.addEventListener('click', function () {
      var k = x.getAttribute('data-k'); a[k] = x.getAttribute('data-v') === '1'; bs.forEach(function (z) { if (z.getAttribute('data-k') === k) z.setAttribute('aria-pressed', String(z === x)); });
      var n = Object.keys(a).length; v.classList.toggle('hit', n === 3); if (n < 3) { v.textContent = n === 2 ? 'One answer to go.' : 'Two answers to go.'; return; }
      v.textContent = a.own ? 'Own it.' : a.risk ? 'Buy it, keep the keys.' : 'Rent it.';
      y.textContent = (a.own ? 'It is part of why customers choose you, so the standard and the knowledge should stay in-house.' : a.risk ? 'It does not set you apart, but it has to work. Use a proven product and own the adapter, so you can change supplier.' : 'It neither sets you apart nor puts customers at risk. Rent the best option and move on.') + (a.often ? ' The need is steady, so give it a dedicated team.' : ' The need is occasional, so run it as a short project.');
      if (!reduce) v.animate([{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], { duration: 450, easing: 'cubic-bezier(.2,.7,.1,1)' });
    }); });
  });

  /* ---------- Photo sphere ---------- */
  F.each('[data-sphere]', function (b) {
    if (reduce) return; var li = $$('li', b), n = li.length, now = $('[data-sph-now]'), go = $('[data-sph-go]'), P = [], q = [1, 0, 0, 0], drag = null, vx = .0022, vy = 0, W = 0, R = 0, tw = 0, front = -1, moved = false, aim = null, over = false;
    li.forEach(function (x, i) { var y = 1 - 2 * (i + .5) / n, r = Math.sqrt(1 - y * y), a = i * 2.39996; P.push([Math.cos(a) * r, y, Math.sin(a) * r]); }); if (IO) { var pre = new IntersectionObserver(function (en) { if (!en[0].isIntersecting) return; pre.disconnect(); $$('img', b).forEach(function (m) { m.loading = 'eager'; }); }, { rootMargin: '700px 0px' }); pre.observe(b); }
    var box = [b.clientWidth, b.clientHeight], Z = [], O = [], links = li.map(function (x) { return $('a', x); }); if ('ResizeObserver' in w) new ResizeObserver(function (en) { box = [en[0].contentRect.width, en[0].contentRect.height]; }).observe(b);
    b.classList.add('live'); now.hidden = go.hidden = false;
    function rot(ax, ay) { P.forEach(function (p) { var c = Math.cos(ay), s = Math.sin(ay), x = p[0] * c + p[2] * s, z = p[2] * c - p[0] * s; c = Math.cos(ax); s = Math.sin(ax); p[0] = x; p[2] = z * c + p[1] * s; p[1] = p[1] * c - z * s; }); }
    function draw() {
      if (W !== box[0]) { W = box[0]; var m = Math.min(W, box[1]); tw = Math.round(m * .2); R = m / 2 - tw * .42; b.style.setProperty('--tw', tw + 'px'); }
      if (aim !== null) { var p = P[aim]; rot(-p[1] * .09, -Math.atan2(p[0], Math.max(.05, p[2])) * .09); if (P[aim][2] > .997) aim = null; vx = vy = 0; }
      else if (!drag) { rot(vy, vx); vx += ((over ? 0 : .0022) - vx) * .03; vy *= .96; }
      var best = 0; P.forEach(function (p, i) { if (p[2] > P[best][2]) best = i; });
      P.forEach(function (p, i) { var z = (p[2] + 1) / 2, s = .42 + z * .72; li[i].style.transform = 'translate(' + (p[0] * R).toFixed(1) + 'px,' + (p[1] * R).toFixed(1) + 'px) scale(' + s.toFixed(3) + ')'; var zi = z * 24 | 0, op = (.14 + z * z * .86).toFixed(2); if (Z[i] !== zi) { Z[i] = zi; li[i].style.zIndex = zi; li[i].style.pointerEvents = p[2] > .1 ? '' : 'none'; } if (O[i] !== op) { O[i] = op; li[i].style.opacity = op; } });
      if (best !== front) { if (li[front]) li[front].classList.remove('front'); front = best; li[best].classList.add('front'); var a = $('a', li[best]); now.textContent = $('span', a).textContent; go.href = a.href; }
      return true;
    }
    var kick = loop(b, draw); kick();
    b.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') over = true; }); b.addEventListener('pointerleave', function () { over = false; });
    b.addEventListener('pointerdown', function (e) { if (e.button) return; drag = [e.clientX, e.clientY]; moved = false; aim = null; });
    w.addEventListener('pointermove', function (e) { if (!drag) return; var dx = e.clientX - drag[0], dy = e.clientY - drag[1]; if (!moved && Math.abs(dx) + Math.abs(dy) < 6) return; moved = true; b.classList.add('drag'); drag = [e.clientX, e.clientY]; vx = dx / R * .9; vy = -dy / R * .9; if (e.pointerType !== 'mouse') vy = 0; rot(vy, vx); });
    ['pointerup', 'pointercancel'].forEach(function (k) { w.addEventListener(k, function () { drag = null; b.classList.remove('drag'); }); });
    b.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
    li.forEach(function (x, i) { $('a', x).addEventListener('focus', function () { if (!drag && this.matches(':focus-visible')) aim = i; }); });
  });

  /* ---------- Morphing bento: one tile leads per business ---------- */
  F.each('[data-morph]', function (s) {
    if (!C) return; var t = $$('.mo-t li', s), tx = $$('ol li', s), box = $('.mo-t', s), at = -1;
    /* each layout: x y w h per tile, on a 12 by 12 grid */
    var L = [[[0,0,8,8],[8,0,4,5],[8,5,4,7],[0,8,4,4],[4,8,4,4],[12,3,0,4]], [[0,0,4,5],[4,0,8,8],[0,5,4,7],[8,8,4,4],[4,8,4,4],[12,8,0,4]], [[0,8,4,4],[0,0,4,4],[4,4,8,8],[4,0,4,4],[8,0,4,4],[0,4,4,4]], [[8,0,4,4],[8,4,4,4],[4,8,4,4],[0,0,8,8],[8,8,4,4],[0,8,4,4]]];
    C.scene(s, function () { return w.QV.w > 1000 && w.QV.h >= 560; }, function () {}, function () { t.forEach(function (x) { x.removeAttribute('style'); }); tx.forEach(function (x) { x.classList.remove('on'); }); at = -1; }, function () {
      var p = C.clamp(C.through(s) * 3.3 - .1, 0, 3), i = Math.min(2, p | 0), f = C.clamp((p - i - .25) / .5, 0, 1); f = f * f * (3 - 2 * f); var W = box.clientWidth, H = box.clientHeight, g = 13;
      t.forEach(function (x, k) { var a = L[i][k], b = L[i + 1][k], v = a.map(function (n, j) { return (n + (b[j] - n) * f) / 12; }); x.style.transform = 'translate(' + (v[0] * W + g / 2).toFixed(1) + 'px,' + (v[1] * H + g / 2).toFixed(1) + 'px)'; x.style.width = Math.max(0, v[2] * W - g).toFixed(1) + 'px'; x.style.height = Math.max(0, v[3] * H - g).toFixed(1) + 'px'; });
      var n = i + (f > .5 ? 1 : 0); if (n !== at) { at = n; tx.forEach(function (x, k) { x.classList.toggle('on', k === n); }); }
    });
  });

  /* ---------- Letters that thin out near the cursor ---------- */
  if (fine && !reduce) F.each('.un-t', function (t) {
    if (t.children.length) return; var s = t.textContent, box = el('span'), I = [], raf = 0, x, y; box.setAttribute('aria-hidden', 'true'); t.textContent = ''; t.append(el('span', 'sr-only', s), box);
    s.split(' ').forEach(function (q, i) { if (i) box.appendChild(d.createTextNode(' ')); var v = el('span', 'vp'); Array.from(q).forEach(function (c) { var n = el('i', '', c); v.appendChild(n); I.push(n); }); box.appendChild(v); });
    var a = t.closest('a') || t; a.addEventListener('pointermove', function (e) { x = e.clientX; y = e.clientY; if (!raf) raf = requestAnimationFrame(function () { raf = 0; var R = I.map(function (n) { return n.getBoundingClientRect(); }); I.forEach(function (n, i) { var k = Math.hypot(x - R[i].left - R[i].width / 2, (y - R[i].top - R[i].height / 2) * .8); n.style.fontWeight = Math.round((900 - 650 * Math.max(0, 1 - k / 240)) / 25) * 25; }); }); });
    a.addEventListener('pointerleave', function () { I.forEach(function (n) { n.style.fontWeight = ''; }); });
  });
})();
