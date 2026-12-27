/* Quantocos — showcase layer: scroll-driven sections. Without JS, on small screens or with reduced motion,
   every section stays a plain readable layout.
   Aperture and stacking-card poses follow 21st.dev components; flowing lines are a compact port of
   Kokonut UI's Background Paths (MIT, © 2025 kokonutUI). */
(function () {
  'use strict';
  var d = document, w = window;
  var reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var headerH = function () { var h = $('.site-header .bar'); return h ? h.offsetHeight : 68; };
  if (!('IntersectionObserver' in w)) return;

  /* One scroll loop for every scene. A scene paints only while it is near the screen. */
  var scenes = [], raf = 0;
  var V = w.QV, rects = new Map();
  function each(sel, fn) { $$(sel).forEach(function (x) { w.QJ(function () { fn(x); }); }); }
  function rect(el) { return rects.get(el) || el.getBoundingClientRect(); }
  function tick() {
    raf = 0; var now = scenes.filter(function (s) { return s.live && s.on; });
    now.forEach(function (s) { rects.set(s.el, s.el.getBoundingClientRect()); });
    now.forEach(function (s) { s.paint(); }); rects.clear();
  }
  function queue() { if (!raf && scenes.some(function (s) { return s.live && s.on; })) raf = requestAnimationFrame(tick); }
  function scene(el, fits, enter, leave, paint, early) {   /* early: sets heights, so it cannot wait until it is near */
    var s = { el: el, on: false, live: false, stale: true, paint: paint };
    function fit() {
      var ok = !reduce && fits();
      if (ok !== s.on) { s.on = ok; el.classList.toggle('on', ok); if (!ok) leave(); }
      s.stale = ok && !s.live && !early;
      if (ok && (s.live || early)) { enter(); paint(); }
    }
    scenes.push(s);
    new IntersectionObserver(function (en) { s.live = en[en.length - 1].isIntersecting; if (!s.live) return; if (s.on && s.stale) { s.stale = false; enter(); paint(); } queue(); }, { rootMargin: '200px 0px' }).observe(el);
    var t; w.addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fit, 120); });
    if (d.fonts && d.fonts.ready) d.fonts.ready.then(function () { if (s.on && !s.stale) { enter(); paint(); } });
    fit();
  }
  w.addEventListener('scroll', queue, { passive: true });
  var roomy = function () { return V.w > 900 && V.h >= 600; };
  /* progress through a tall section whose stage is pinned: 0 at the start, 1 at the end */
  function through(el) { var r = rect(el); return clamp(-r.top / Math.max(1, r.height - V.h), 0, 1); }

  /* now, and again after the browser's own scroll-to-focus */
  function bring(y) { var go = function () { w.scrollTo({ top: y, behavior: 'instant' }); }; go(); requestAnimationFrame(function () { requestAnimationFrame(go); }); }
  function pinned(el) { var r = el.getBoundingClientRect(); return r.top <= 1 && r.bottom >= V.h - 1; }

  /* shared with inner.js */
  w.QC = { scene: scene, rect: rect, through: through, bring: bring, pinned: pinned, roomy: roomy, clamp: clamp, reduce: reduce };

  /* ---------- Hero window: opens from a frame beside the headline to the full screen ---------- */
  $$('[data-hx]').forEach(function (el) {
    var win = $('.hx-win', el), photo = $('.hx-photo', el), cue = $('.hx-cue', el), hero = $('.hero', el), slot = null, W = 0, H = 0;
    function measure() {
      var st = $('.hx-stage', el).getBoundingClientRect(), wrap = $('.hero-foot', el), copy = $('.hero-copy', el), h1 = $('h1', el);
      W = st.width; H = st.height;
      /* offsets, not rects: entrance animations must not skew the measurement */
      var bodyL = $('.hero-body', el).getBoundingClientRect().left - st.left;
      var right = bodyL + wrap.offsetLeft + wrap.offsetWidth, foot = wrap.offsetTop;
      var textR = 0; $$('.ln > span', h1).forEach(function (x) { var r = d.createRange(); r.selectNodeContents(x); textR = Math.max(textR, r.getBoundingClientRect().width); });
      var left = Math.max(bodyL + copy.offsetLeft + Math.max(textR, $('.lede', copy).offsetWidth) + 48, right - 640);
      var top = headerH() + 34, bottom = foot - 30, h = Math.min(bottom - top, (right - left) * .82);
      top = bottom - h;
      slot = { l: left, t: top, w: right - left, h: h };
      el.style.setProperty('--fx', slot.l + 'px'); el.style.setProperty('--fy', slot.t + 'px');
      el.style.setProperty('--fw', slot.w + 'px'); el.style.setProperty('--fh', slot.h + 'px');
    }
    function paint() {
      if (!slot) return;
      var p = through(el), t = clamp(p / .6, 0, 1), k = t < .5 ? 8 * t * t * t * t : 1 - Math.pow(-2 * t + 2, 4) / 2, c = 1 - k, r = clamp((p - .48) / .2, 0, 1);
      win.style.clipPath = 'inset(' + slot.t * c + 'px ' + (W - slot.l - slot.w) * c + 'px ' + (H - slot.t - slot.h) * c + 'px ' + slot.l * c + 'px round ' + 28 * c + 'px)';
      /* the photo starts sized to the frame and grows with it */
      var s0 = Math.max(slot.w / W, slot.h / H), s = s0 + (1 - s0) * k;
      photo.style.transform = 'translate(' + (slot.l + slot.w / 2 - W * s0 / 2) * c + 'px,' + (slot.t + slot.h / 2 - H * s0 / 2) * c + 'px) scale(' + s + ')';
      el.style.setProperty('--k', k.toFixed(4)); el.style.setProperty('--r', r.toFixed(4));
      el.classList.toggle('open', r > .6);
      win.inert = r < .5; hero.inert = k > .6; cue.inert = k > .12;
    }
    scene(el, function () { return V.w > 1024 && V.h >= 600; }, measure, function () {
      win.style.clipPath = photo.style.transform = ''; win.inert = hero.inert = false; el.classList.remove('open');
    }, paint, true);
    cue.addEventListener('click', function () {
      w.scrollTo({ top: el.getBoundingClientRect().top + w.scrollY + (el.offsetHeight - V.h) * .82, behavior: 'smooth' });
    });
  });

  /* ---------- Statement: words light up as they pass ---------- */
  if (!reduce) each('.rule-text, .statement .st-text', function (h) {
    var words = [];
    (function walk(n) {
      [].slice.call(n.childNodes).forEach(function (c) {
        if (c.nodeType === 1) { if (c.matches('.pill')) { c.classList.add('lit-w'); words.push(c); } else walk(c); return; }
        if (c.nodeType !== 3 || !c.data.trim()) return;
        var f = d.createDocumentFragment();
        c.data.split(/(\s+)/).forEach(function (x) {
          if (!x.trim()) { f.appendChild(d.createTextNode(x)); return; }
          var s = d.createElement('span'); s.className = 'lit-w'; s.textContent = x; f.appendChild(s); words.push(s);
        });
        c.replaceWith(f);
      });
    })(h);
    scene(h, function () { return true; }, function () {}, function () {}, function () {
      var r = rect(h), p = clamp((V.h * .88 - r.top) / (V.h * .5 + r.height * .4), 0, 1) * (words.length + 3);
      words.forEach(function (x, i) { x.style.setProperty('--l', clamp(p - i, .16, 1).toFixed(2)); });
    });
  });

  /* ---------- Stacking deck: cards swing up, land, then tip back under the next one ---------- */
  $$('[data-stack]').forEach(function (el) {
    var cards = $$('.stk-card', el), n = cards.length, num = $('.stk-count b', el), rail = $('.stk-count u', el), track = $('.stk-track', el), cur = -1;
    function paint() {
      var r = rect(el), span = n * .8 * V.h, raw = clamp(-r.top / span, 0, 1) * (n - 1 + .35), base = Math.floor(raw), f = raw - base;
      /* rest on each card for a moment before the next one leaves */
      var p = Math.min(n - 1, base + clamp((f - .22) / .78, 0, 1));
      cards.forEach(function (c, i) {
        var enter = i === 0 ? 1 : clamp(p - (i - 1), 0, 1), depth = clamp(p - i, 0, 3), e = 1 - Math.pow(1 - enter, 3);
        c.style.transform = 'translate3d(0,' + ((1 - e) * 130 - depth * 1.6) + '%,0) perspective(1400px) rotateX(' + ((1 - e) * 22 - depth * 9) + 'deg) rotateZ(' + (1 - e) * (i % 2 ? 5 : -5) + 'deg) scale(' + (1 - depth * .07) * (.9 + .1 * e) + ')';
        c.lastElementChild.style.opacity = Math.min(depth, 2) * .38;
      });
      rail.style.setProperty('--p', (p / (n - 1) * 100).toFixed(1) + '%');
      var k = Math.round(p);
      if (k !== cur) { cur = k; num.textContent = '0' + (k + 1); }
    }
    /* keyboard focus brings its card to the front */
    cards.forEach(function (c, i) { c.addEventListener('focusin', function (e) {
      if (!el.classList.contains('on') || !e.target.matches(':focus-visible') || (i === cur && pinned(el))) return;
      bring(el.getBoundingClientRect().top + w.scrollY + (i + .1) / (n - 1 + .35) * n * .8 * V.h);
    }); });
    scene(el, roomy, function () {
      cur = -1; track.style.height = (1 + n * .8) * V.h + 'px';
    }, function () {
      track.style.height = ''; cards.forEach(function (c) { c.style.transform = ''; c.lastElementChild.style.opacity = ''; });
    }, paint, true);
  });

  /* ---------- Sector zoom: each photo holds the next one at its centre ---------- */
  $$('[data-zoom]').forEach(function (el) {
    var items = $$('.iz-item', el), media = items.map(function (x) { return $('.iz-media', x); }), n = items.length, Z = 3.4, cur = -1, bar = $('.iz-bar', el);
    el.style.setProperty('--n', n);
    media.forEach(function (x, i) { x.style.zIndex = i + 1; });
    items.forEach(function (x, i) { x.addEventListener('focusin', function (e) {
      if (!el.classList.contains('on') || !e.target.matches(':focus-visible') || (i === cur && pinned(el))) return;
      bring(el.getBoundingClientRect().top + w.scrollY + i / (n - 1) * (el.offsetHeight - V.h));
    }); });
    scene(el, roomy, function () { cur = -1; $$('img', el).forEach(function (m) { m.loading = 'eager'; }); }, function () {
      items.forEach(function (x, i) { x.classList.remove('cur'); media[i].style.transform = media[i].style.opacity = ''; });
    }, function () {
      var t = through(el), raw = t * (n - 1), k = Math.floor(raw), f = raw - k, p = k + (f < .5 ? 4 * f * f * f : 1 - Math.pow(2 - 2 * f, 3) / 2);
      bar.style.setProperty('--p', (t * 100).toFixed(1) + '%');
      media.forEach(function (m, i) {
        var e = p - i;
        m.style.opacity = e < -1.3 || e > .9 ? 0 : e > 0 ? Math.max(0, 1 - e / .9) : Math.min(1, (e + 1.3) / .3);
        m.style.transform = 'scale(' + Math.pow(Z, clamp(e, -1.4, 1)) + ')';
      });
      var c = Math.min(n - 1, Math.round(p));
      if (c !== cur) { cur = c; items.forEach(function (x, i) { x.classList.toggle('cur', i === c); }); }
    });
  });

  /* ---------- Bento: artwork plays on arrival and on hover; light follows the pointer ---------- */
  each('[data-mb]', function (g) {
    var cards = $$('.mb-card', g), id = 0, x = 0, y = 0;
    new IntersectionObserver(function (en) { g.classList.toggle('vis', en[en.length - 1].isIntersecting); }).observe(g);
    if (reduce) return;
    var io = new IntersectionObserver(function (en) { en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('play'); io.unobserve(e.target); } }); }, { threshold: .4 });
    cards.forEach(function (c) {
      io.observe(c);
      c.addEventListener('pointerenter', function (e) { if (e.pointerType !== 'mouse') return; c.classList.remove('play'); void c.offsetWidth; c.classList.add('play'); });
    });
    g.addEventListener('pointermove', function (e) {
      if (e.pointerType !== 'mouse') return;
      x = e.clientX; y = e.clientY;
      if (!id) id = requestAnimationFrame(function () {
        id = 0;
        cards.map(function (c) { return c.getBoundingClientRect(); }).forEach(function (r, i) {
          var s = cards[i].style, dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom);
          s.setProperty('--mx', x - r.left + 'px'); s.setProperty('--my', y - r.top + 'px'); s.setProperty('--near', Math.max(0, 1 - Math.hypot(dx, dy) / 200).toFixed(3));
        });
      });
    });
    g.addEventListener('pointerleave', function () { cards.forEach(function (c) { c.style.setProperty('--near', '0'); }); });
  });

  /* ---------- Inner page heroes: the photo drifts slower than the page ---------- */
  if (!reduce && !$('[data-hx]')) (function () {
    var first = $('main > section'), im = first && $$('img', first).filter(function (i) { return getComputedStyle(i).position === 'absolute' && i.offsetWidth > V.w * .6; })[0];
    if (!im) return;
    first.style.overflow = 'clip';
    scene(first, function () { return true; }, function () {}, function () {}, function () {
      var r = rect(first), p = clamp(-r.top / r.height, 0, 1);
      im.style.translate = '0 ' + (p * 16).toFixed(2) + '%'; im.style.scale = (1.02 + p * .1).toFixed(4);
    });
  })();

  /* ---------- Background Paths: a ribbon of spectrum lines that turns and parts around the pointer ---------- */
  var contact = $('.contact, .sec.connect');
  if (contact) { var pc = d.createElement('canvas'); pc.className = 'paths'; pc.setAttribute('aria-hidden', 'true'); pc.setAttribute('data-paths', ''); contact.prepend(pc); }
  each('[data-paths]', function (cv) {
    var small = V.w <= 820, g = cv.getContext('2d'), host = cv.parentElement, W = 0, H = 0, id = 0, last = 0, time = 4, vis = false, drawn = reduce ? 1 : 0, ptr = { x: 0, y: 0, a: 0, on: false }, grads = [];
    if (!g) return;
    var LAYERS = [[1, .16, .6, .7, .45], [1.25, .28, .3, .85, .75], [1.5, .46, 0, 1, 1]], PER = small ? 6 : 9, N = small ? 28 : 48;
    function size() {
      var r = Math.min(w.devicePixelRatio || 1, small ? 1 : 1.5); W = host.clientWidth; H = host.clientHeight;
      cv.width = W * r; cv.height = H * r; g.setTransform(r, 0, 0, r, 0, 0);
      grads = LAYERS.map(function (l) { var q = g.createLinearGradient(0, 0, W, 0); ['45,212,191', '134,239,172', '242,213,130', '251,146,60', '248,113,113'].forEach(function (c, i) { q.addColorStop(i / 4, 'rgba(' + c + ',' + l[1] + ')'); }); return q; });
      draw();
    }
    function draw() {
      g.clearRect(0, 0, W, H);
      var band = Math.min(H, W * .5) * .95, ends = Math.round(N * drawn);
      LAYERS.forEach(function (l, li) {
        var t = time * l[3]; g.lineWidth = l[0]; g.strokeStyle = grads[li]; g.beginPath();
        for (var i = 0; i < PER; i++) {
          var s = (i + li / 3) / (PER - 1) - .5, turn = .22 + .09 * Math.sin(t * .21 + l[2]), br = .3 * Math.sin(t * .5 + s * 4 + l[2]);
          for (var j = 0; j <= ends; j++) {
            var u = -.06 + 1.12 * j / N, x = u * W;
            var y = H * .5 - .12 * (x - W / 2) + band * .1 * Math.sin(Math.PI * 2 * (.75 * u + .1) + l[2] + t * .35) + s * band * 1.15 * Math.cos(Math.PI * (u - turn) + s * (.6 + br) + l[2]);
            if (ptr.a > .001) { var dx = x - ptr.x, dy = y - ptr.y; y += dy / (Math.abs(dy) + 24) * Math.exp(-(dx * dx + dy * dy) / 22500) * 56 * ptr.a * l[4]; }
            if (j) g.lineTo(x, y); else g.moveTo(x, y);
          }
        }
        g.stroke();
      });
    }
    function frame(now) {
      id = 0; var dt = Math.min(50, now - last) / 1000; last = now; time += dt; drawn = Math.min(1, drawn + dt / 1.6); ptr.a += ((ptr.on ? 1 : 0) - ptr.a) * Math.min(1, dt * 5);
      draw(); start();
    }
    function start() { if (vis && !reduce && !d.hidden && !id) id = requestAnimationFrame(frame); }
    host.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = host.getBoundingClientRect(); ptr.x = e.clientX - r.left; ptr.y = e.clientY - r.top; ptr.on = true; });
    host.addEventListener('pointerleave', function () { ptr.on = false; });
    d.addEventListener('visibilitychange', function () { last = performance.now(); start(); });
    var stale = true; new ResizeObserver(function () { stale = true; if (vis) { stale = false; size(); } }).observe(host);
    new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; last = performance.now(); if (vis && stale) { stale = false; size(); } start(); }).observe(host);
  });
})();
