/* Quantocos — inner-page scenes, on the scroll loop in showcase.js.
   Patterns follow 21st.dev previews (sticky scroll reveal, comparison slider, radial orbit, container scroll)
   and Kokonut UI's topographic background; the code here is our own. */
(function () {
  'use strict';
  if (!window.QC) return;
  var d = document, w = window, Q = w.QC, scene = Q.scene, clamp = Q.clamp, reduce = Q.reduce;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var HUES = ['#2DD4BF', '#86EFAC', '#F2D582', '#FB923C', '#F87171'], NS = 'http://www.w3.org/2000/svg';
  var V = w.QV, none = function () {}, always = function () { return true; }, wide = function () { return V.w > 1024; };
  var ease = function (t) { return 1 - Math.pow(1 - t, 3); };
  function svg(n, a) { var x = d.createElementNS(NS, n); for (var k in a) x.setAttribute(k, a[k]); return x; }
  function pagePos(el) { return el.getBoundingClientRect().top + w.scrollY; }
  function replay(el) { el.classList.remove('play'); void el.getBoundingClientRect(); el.classList.add('play'); }
  /* 0 when the top edge is at `from` of the screen height, 1 when it is at `to` */
  function rise(el, from, to) { return clamp((from * V.h - Q.rect(el).top) / ((from - to) * V.h), 0, 1); }

  function each(sel, fn) { $$(sel).forEach(function (el) { w.QJ(function () { fn(el); }); }); }

  /* ---------- Capabilities ---------- */
  each('[data-cstrip]', function (el) {
    var t = $$('span', el), speed = [-.05, .05, -.07, .06, -.04];
    if (!reduce) t.forEach(function (s, i) { s.animate([{ transform: 'translateY(60%)', opacity: 0 }, { transform: 'none' }], { duration: 1300, delay: 150 + i * 90, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'backwards' }); });
    scene(el, always, none, none, function () { t.forEach(function (s, i) { s.style.setProperty('--y', clamp(w.scrollY * speed[i], -30, 34).toFixed(1)); }); });
  });

  each('[data-zig]', function (el) {
    var rows = $$('.zrow', el), box = $('.zp-pics', el), art = $('.zp-art', el), num = $('.zp-n', el), cur = -1;
    var pics = rows.map(function (r) { var i = $('.zmedia img', r).cloneNode(); i.loading = 'eager'; box.appendChild(i); return i; });
    if (!reduce) new IntersectionObserver(function (en, io) { if (en[0].isIntersecting) { replay(art); io.disconnect(); } }, { threshold: .5 }).observe(art);
    scene(el, Q.roomy, none, function () { cur = -1; rows.forEach(function (r) { r.classList.remove('cur'); }); }, function () {
      var H = V.h, k = 0, mids = rows.map(function (r) { var b = r.getBoundingClientRect(); return b.top + b.height / 2; });
      rows.forEach(function (r, i) {
        var m = mids[i], c = i ? clamp((H * .98 - m) / (H * .32), 0, 1) : 1;
        pics[i].style.setProperty('--c', ease(c).toFixed(4)); if (m < H * .82) k = i;
      });
      if (k !== cur) { cur = k; rows.forEach(function (r, i) { r.classList.toggle('cur', i === k); }); num.textContent = '0' + (k + 1) + ' / 0' + rows.length; replay(art); }
    });
  });

  /* ---------- Timelines ---------- */
  each('.tl, .stline', function (el) {
    var side = el.matches('.tl'), steps = $$(':scope > li', el), at = [];
    scene(el, side ? wide : function () { return V.w > 820; }, function () { at = steps.map(function (s) { return s.offsetTop + s.offsetHeight / 2 - 4; }); }, none, function () {
      var r = Q.rect(el), p = side ? rise(el, .82, .38) : clamp((V.h * .6 - r.top) / r.height, 0, 1);
      el.style.setProperty('--tp', p.toFixed(4));
      steps.forEach(function (s, i) { s.classList.toggle('lit', side ? p >= i / steps.length - .001 : p * r.height >= at[i]); });
    });
  });

  /* ---------- Industries: sideways rail ---------- */
  each('[data-rail]', function (el) {
    var row = $('.kgrid', el), items = [].slice.call(row.children), mid = [], run = 0;
    scene(el, Q.roomy, function () {
      el.style.setProperty('--rail-x', $('.wrap > *', el).getBoundingClientRect().left + 'px');
      run = Math.max(0, row.offsetWidth - d.documentElement.clientWidth); el.style.height = V.h + run * 1.15 + 'px'; mid = items.map(function (x) { return x.offsetLeft + x.offsetWidth / 2; });
    }, function () { el.style.height = row.style.transform = ''; }, function () {
      var p = Q.through(el), W = V.w;
      row.style.transform = 'translate3d(' + (-p * run).toFixed(1) + 'px,0,0)'; el.style.setProperty('--p', (p * 100).toFixed(1) + '%');
      items.forEach(function (x, i) { x.style.setProperty('--px', clamp(1 - (mid[i] - p * run) / W, 0, 1).toFixed(3)); });
    }, true);
    row.addEventListener('focusin', function (e) {
      if (!el.classList.contains('on') || !e.target.matches(':focus-visible')) return;
      var x = e.target.closest('.kgrid > *'), at = clamp((x.offsetLeft + x.offsetWidth / 2 - V.w / 2) / Math.max(1, run), 0, 1);
      Q.bring(pagePos(el) + at * (el.offsetHeight - V.h));
    });
  });

  /* Targets: percentages fill their share of the dial, other targets fill it all */
  each('#targets .stat', function (s) {
    var v = $('.v', s), m = /(\d+)\s*%/.exec(v.textContent), share = m ? Math.min(100, +m[1]) : 100, N = 60, g = svg('svg', { viewBox: '-100 -100 200 200', 'class': 'dial-t', 'aria-hidden': 'true' });
    for (var i = 0; i < N; i++) {
      var a = i / N * Math.PI * 2 - Math.PI / 2, on = i < N * share / 100, c = Math.cos(a), n = Math.sin(a), p = svg('path', { d: 'M' + c * 88 + ' ' + n * 88 + 'L' + c * 97 + ' ' + n * 97 });
      if (on) { p.setAttribute('class', 'a'); p.style.setProperty('--i', i); p.style.setProperty('--s', HUES[Math.floor(i / N * 5)]); }
      g.appendChild(p);
    }
    s.classList.add('dial'); v.parentNode.insertBefore(v, v.nextSibling); v.appendChild(g);
    if (reduce) g.classList.add('go');
    else new IntersectionObserver(function (en, io) { if (en[en.length - 1].isIntersecting) { g.classList.add('go'); io.disconnect(); } }, { threshold: .5 }).observe(s);
  });

  /* ---------- Solutions ---------- */
  each('[data-ba]', function (el) {
    var inp = $('input', el), held = false;
    function set(x) { el.style.setProperty('--x', x + '%'); }
    inp.addEventListener('input', function () { held = true; set(inp.value); });
    inp.addEventListener('pointerdown', function () { held = true; });
    /* until someone takes the handle, the scroll moves it */
    scene(el, always, none, none, function () { if (held) return; var x = 92 - rise(el, .85, .12) * 72; inp.value = x; set(x.toFixed(2)); });
  });

  each('[data-s3]', function (el) {
    var layers = $$('.layer', el), planes = $$('.s3-cam i', el), cam = $('.s3-cam', el), cur = -1;
    scene(el, function () { return Q.roomy() && V.h >= 680; }, none, function () { cur = -1; layers.forEach(function (l) { l.classList.remove('cur'); }); }, function () {
      var p = Q.through(el), k = Math.min(2, Math.floor(p * 3.4)), join = clamp((p - .62) / .3, 0, 1), gap = 34 + 86 * (1 - (join * join * (3 - 2 * join)));
      cam.style.setProperty('--sp', p.toFixed(4));
      planes.forEach(function (x, i) {
        var inn = ease(clamp(p * 4 - i * .7 + .55, 0, 1));
        x.style.transform = 'translateZ(' + ((1 - i) * gap + (1 - inn) * 260).toFixed(1) + 'px)'; x.style.opacity = inn.toFixed(3);
        x.classList.toggle('cur', join > .9 || i === k);
      });
      var c = join > .9 ? 3 : k;
      if (c !== cur) { cur = c; layers.forEach(function (l, i) { l.classList.toggle('cur', c === 3 || i === c); }); }
    });
  });

  each('[data-orb]', function (el) {
    var chips = $$('.ichip', el), over = false;
    el.addEventListener('pointerenter', function () { over = true; }); el.addEventListener('pointerleave', function () { over = false; });
    var a = 0, last = 0, id = 0, vis = false;
    function place() { chips.forEach(function (c, i) { c.style.setProperty('--a', (a + i * 360 / chips.length).toFixed(2) + 'deg'); }); }
    function frame(n) { id = 0; var dt = Math.min(50, n - last); last = n; if (!over && !el.contains(d.activeElement)) { a += dt * .006; place(); } start(); }
    function start() { if (vis && !d.hidden && el.classList.contains('on') && !id) id = requestAnimationFrame(frame); }
    place();
    scene(el, Q.roomy, start, none, none);
    d.addEventListener('visibilitychange', start);
    new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; start(); }).observe(el);
  });

  /* ---------- Products ---------- */
  each('.appmock', function (el) {
    var side = $$('.am-side li', el), rows = $$('.am-rows .chip', el), bars = $$('.am-chart i', el), start = 0, st = ['Live', 'In review', 'Queued'], k = 0;
    var y0 = 0;
    scene(el, always, function () {
      var h = el.parentElement; y0 = pagePos(h) + h.offsetHeight - parseFloat(getComputedStyle(h).paddingBottom) - el.offsetHeight; start = Math.min(.95, y0 / V.h);
    }, none, function () { el.style.setProperty('--t', clamp((start * V.h - y0 + w.scrollY) / Math.max(120, (start - .16) * V.h), 0, 1).toFixed(4)); });
    if (reduce) return;
    /* one short pass through the menu, then it follows the pointer */
    function step(i) {
      k = i; side.forEach(function (x, j) { x.classList.toggle('on', j === i); });
      bars.forEach(function (b, j) { b.style.setProperty('--b', (.55 + .5 * Math.abs(Math.sin(j * 1.7 + i * 2.1))).toFixed(2)); });
      rows.forEach(function (c, j) { c.textContent = st[(j + 3 - i % 3) % 3]; });
    }
    var n = 0, t = setInterval(function () { if (++n > side.length) { clearInterval(t); return; } step(n % side.length); }, 850);
    side.forEach(function (x, i) { x.addEventListener('pointerenter', function () { clearInterval(t); if (i !== k) step(i); }); });
  });

  each('[data-pfan]', function (el) { scene(el, wide, none, none, function () { el.style.setProperty('--f', (1 - rise(el, .62, .12)).toFixed(3)); }); });

  each('[data-beam]', function (el) {
    var s = $('.beam-l', el), chips = $$('.chip', el);
    scene(el, function () { return V.w > 820; }, function () {
      var W = el.clientWidth, H = $('.chips', el).offsetHeight; el.style.minHeight = '0'; s.textContent = ''; s.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      chips.forEach(function (c, i) {
        var left = c.offsetLeft < W / 2 - 40 && i % 2 === 0, x = left ? c.offsetLeft + c.offsetWidth : c.offsetLeft, y = c.offsetTop + c.offsetHeight / 2, hx = W / 2 + (left ? -55 : 55), hy = H / 2 + (y - H / 2) * .18, m = (x + hx) / 2;
        var D = 'M' + x + ' ' + y + 'C' + m + ' ' + y + ' ' + m + ' ' + hy + ' ' + hx + ' ' + hy, b = svg('path', { d: D, 'class': 'b', pathLength: 1 });
        b.style.setProperty('--s', ['#0F9F8E', '#C9911A', '#E0662A'][i % 3]); b.style.setProperty('--i', i);
        s.appendChild(svg('path', { d: D })); s.appendChild(b);
      });
    }, function () { s.textContent = ''; el.style.minHeight = ''; }, none);
    new IntersectionObserver(function (en) { el.classList.toggle('vis', en[en.length - 1].isIntersecting); }).observe(el);
  });

  /* moving contour lines behind product heroes (marching squares over a slow noise field) */
  each('.prhero', function (host) {
    var cv = d.createElement('canvas'), g = cv.getContext('2d'); if (!g) return;
    cv.className = 'topo'; cv.setAttribute('aria-hidden', 'true'); host.prepend(cv);
    var W, H, S = V.w <= 820 ? 38 : 28, f, cols, rows, grad, time = 3, last = 0, id = 0, vis = false, px = -999, py = -999;
    function size() {
      var r = Math.min(w.devicePixelRatio || 1, 1.5); W = host.clientWidth; H = host.clientHeight; cv.width = W * r; cv.height = H * r; g.setTransform(r, 0, 0, r, 0, 0);
      cols = Math.ceil(W / S) + 1; rows = Math.ceil(H / S) + 1; f = new Float32Array(cols * rows); grad = g.createLinearGradient(0, 0, W, 0);
      ['45,212,191', '134,239,172', '242,213,130', '251,146,60', '248,113,113'].forEach(function (c, i) { grad.addColorStop(i / 4, 'rgba(' + c + ',.3)'); }); draw();
    }
    function field(x, y) {
      var dx = x - px, dy = y - py;
      return Math.sin(x * .0042 + time * .16) + Math.sin(y * .0061 - time * .12) + Math.sin((x + y) * .0034 + time * .09) + Math.sin(Math.hypot(x - W * .5, y - H * .3) * .0075 - time * .14) + .9 * Math.exp(-(dx * dx + dy * dy) / 32000);
    }
    function draw() {
      var i, j; for (j = 0; j < rows; j++) for (i = 0; i < cols; i++) f[j * cols + i] = field(i * S, j * S);
      g.clearRect(0, 0, W, H); g.strokeStyle = grad; g.lineWidth = 1; g.beginPath();
      for (var L = -2.8; L <= 3.2; L += .5) for (j = 0; j < rows - 1; j++) for (i = 0; i < cols - 1; i++) {
        var a = f[j * cols + i] - L, b = f[j * cols + i + 1] - L, c = f[(j + 1) * cols + i + 1] - L, e = f[(j + 1) * cols + i] - L, x = i * S, y = j * S, n = 0;
        if (a > 0 === b > 0 && b > 0 === c > 0 && c > 0 === e > 0) continue;
        
        if (a > 0 !== b > 0) { g.moveTo(x + S * a / (a - b), y); n = 1; }
        if (b > 0 !== c > 0) { n ? g.lineTo(x + S, y + S * b / (b - c)) : g.moveTo(x + S, y + S * b / (b - c)); n ^= 1; }
        if (c > 0 !== e > 0) { n ? g.lineTo(x + S * e / (e - c), y + S) : g.moveTo(x + S * e / (e - c), y + S); n ^= 1; }
        if (e > 0 !== a > 0) g.lineTo(x, y + S * a / (a - e));
      }
      g.stroke();
    }
    function frame(n) { id = 0; if (n - last > 32) { time += Math.min(80, n - last) / 1000; last = n; draw(); } start(); }
    function start() { if (vis && !reduce && !d.hidden && !id) id = requestAnimationFrame(frame); }
    host.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = host.getBoundingClientRect(); px = e.clientX - r.left; py = e.clientY - r.top; });
    d.addEventListener('visibilitychange', start);
    new ResizeObserver(size).observe(host);
    new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; start(); }).observe(host);
  });

  /* ---------- Company ---------- */
  each('[data-mcols]', function (el) {
    var c = $$('div', el);
    scene(el, function () { return V.w > 1100; }, none, none, function () {
      var y = clamp(w.scrollY / (el.offsetHeight + 100), 0, 1) * 42;
      c[0].style.translate = '0 ' + (-13 - y * .4).toFixed(1) + 'px'; c[1].style.translate = '0 ' + (13 + y * .4).toFixed(1) + 'px';
    });
  });

  each('[data-q2c]', function (el) {
    scene(el, Q.roomy, function () { $('img', el).loading = 'eager'; }, function () { el.classList.remove('far'); }, function () {
      var p = Q.through(el), t = clamp(p / .72, 0, 1);
      el.style.setProperty('--z', Math.pow(9, t * t).toFixed(3)); el.style.setProperty('--e', clamp((t - .35) / .6, 0, 1).toFixed(3)); el.classList.toggle('far', t > .72);
    });
  });

  /* cards start as one pile and deal out into their places */
  each('.vals, .podstrip, .bens, .cards, .pods, .ledgers', function (el) {
    var cards = [].slice.call(el.children), pos = [];
    if (cards.length < 3) return;
    function clear() { cards.forEach(function (c) { c.style.translate = c.style.rotate = ''; }); }
    scene(el, function () { return V.w > 900; }, function () {
      pos = cards.map(function (c) { return [el.offsetWidth / 2 - (c.offsetLeft - el.offsetLeft) - c.offsetWidth / 2, c.offsetTop - cards[0].offsetTop]; });
      if (cards[0].offsetParent === el) pos = cards.map(function (c) { return [el.offsetWidth / 2 - c.offsetLeft - c.offsetWidth / 2, c.offsetTop - cards[0].offsetTop]; });
    }, clear, function () {
      var p = rise(el, .92, .5);
      cards.forEach(function (c, i) {
        var k = 1 - ease(clamp(p * 1.35 - (i % 4) * .09, 0, 1));
        c.style.translate = (pos[i][0] * k * .86).toFixed(1) + 'px ' + ((70 - pos[i][1] * .8) * k).toFixed(1) + 'px'; c.style.rotate = ((i - (cards.length - 1) / 2) * 7 * k).toFixed(2) + 'deg';
      });
    });
  });

  /* ---------- GC³ ---------- */
  /* rows light up one after another, each with its own line */
  each('.lrs, .steps', function (el) {
    var li = [].slice.call(el.children), rows = el.matches('.lrs');
    scene(el, wide, none, none, function () {
      var p = rows ? clamp((V.h * .72 - Q.rect(el).top) / Q.rect(el).height, 0, 1) : rise(el, .86, .42);
      li.forEach(function (x, i) { var q = clamp(p * li.length - i, 0, 1); x.style.setProperty('--q', q.toFixed(3)); x.classList.toggle('lit', q > .12); });
    });
  });
  /* the month fills in day by day, and the list follows it */
  each('[data-month]', function (el) {
    var days = $$('.cal-d', el), items = $$('.aug-list li', el), cur = -1;
    scene(el, wide, function () { cur = -1; }, function () { days.concat(items).forEach(function (x) { x.classList.remove('past', 'now'); }); }, function () {
      var k = Math.floor(rise(el, .8, .18) * days.length); if (k === cur) return; cur = k;
      var seen = {}; days.forEach(function (x, i) { x.classList.toggle('past', i < k); x.classList.toggle('now', i === k - 1 && k < days.length); if (i < k && x.dataset.k) seen[x.dataset.k] = 1; });
      items.forEach(function (x) { x.classList.toggle('past', !!seen[x.dataset.k]); });
    });
  });
  each('.days', function (el) { scene(el, always, none, none, function () { el.style.setProperty('--d', (rise(el, .9, .45) * 100).toFixed(1) + '%'); }); });
  /* comparison rows arrive one by one */
  each('.cmpx table', function (el) {
    var tr = $$('tbody tr', el);
    scene(el, wide, none, none, function () { var p = rise(el, .85, .3) * (tr.length + 1); tr.forEach(function (x, i) { x.classList.toggle('lit', p > i + .4); }); });
  });

  /* ---------- Contact: the brief writes itself from the form ---------- */
  each('[data-brief]', function (el) {
    var form = $('form', el.closest('section')), rows = $$('[data-b]', el), dots = $$('.brief-h u', el), blank = rows.map(function (x) { return $('b', x).textContent; });
    form.addEventListener('input', function () {
      var n = 0;
      rows.forEach(function (x, i) { var v = (form.elements[x.dataset.b].value || '').trim(), on = !!v; if (on) n++; $('b', x).textContent = v || blank[i]; x.classList.toggle('on', on); });
      dots.forEach(function (u, i) { u.classList.toggle('on', i < n); });
    });
  });

  /* Sections far below are laid out only when near. A jump inside the page needs true heights first. */
  d.addEventListener('click', function (e) { var a = e.target.closest && e.target.closest('a[href^="#"]'); if (a) d.documentElement.classList.add('cv-off'); }, true);
  if (location.hash.length > 1) (function () {
    var moved = false; d.documentElement.classList.add('cv-off');
    ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach(function (t) { w.addEventListener(t, function () { moved = true; }, { once: true, passive: true }); });
    w.addEventListener('load', function () { setTimeout(function () { w.QJ(function () { var t = d.getElementById(decodeURIComponent(location.hash.slice(1))); if (!moved && t && Math.abs(t.getBoundingClientRect().top) > 160) t.scrollIntoView({ behavior: 'instant' }); }); }, 80); });
  })();

  /* ---------- Insights ---------- */
  each('[data-mfan]', function (el) { scene(el, function () { return V.w > 1100; }, none, none, function () { el.style.setProperty('--f', (1 + clamp(w.scrollY / 400, 0, 1) * .5).toFixed(3)); }); });

  if (!reduce && w.matchMedia('(hover:hover) and (pointer:fine)').matches && $('[data-img]')) (function () {
    var box = d.createElement('div'), pics = {}, x = 0, y = 0, X = 0, Y = 0, id = 0, open = false;
    box.className = 'peek'; box.setAttribute('aria-hidden', 'true'); d.body.appendChild(box);
    function frame() { id = 0; X += (x - X) * .16; Y += (y - Y) * .16; box.style.translate = X.toFixed(1) + 'px ' + Y.toFixed(1) + 'px'; box.style.rotate = clamp((x - X) * .05, -9, 9).toFixed(2) + 'deg'; if (open || Math.abs(x - X) > .5) id = requestAnimationFrame(frame); }
    $$('[data-img]').forEach(function (a) {
      a.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse') return; var s = a.getAttribute('data-img');
        if (!pics[s]) { pics[s] = new Image(); pics[s].alt = ''; pics[s].src = s; box.appendChild(pics[s]); }
        for (var k in pics) pics[k].classList.toggle('show', k === s);
        x = e.clientX + 34; y = e.clientY - 105; if (!open) { X = x; Y = y; } open = true; box.classList.add('show'); if (!id) id = requestAnimationFrame(frame);
      });
      a.addEventListener('pointermove', function (e) { x = Math.min(e.clientX + 34, V.w - 300); y = clamp(e.clientY - 105, 80, V.h - 230); });
      a.addEventListener('pointerleave', function () { open = false; box.classList.remove('show'); });
    });
    w.addEventListener('scroll', function () { if (open) { open = false; box.classList.remove('show'); } }, { passive: true });
  })();

  each('.afig', function (el) { scene(el, always, none, none, function () { el.style.setProperty('--t', ease(rise(el, .9, .3)).toFixed(4)); }); });
})();
