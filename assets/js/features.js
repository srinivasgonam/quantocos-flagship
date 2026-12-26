/* Quantocos — added features. Progressive enhancement: content reads with JS off.
   Dot Field is a compact port of Kokonut UI's component (MIT, © 2025 kokonutUI). */
(function () {
  'use strict';
  var d = document, w = window;
  var reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var el = function (t, c, x) { var n = d.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  /* written by hand: the first toLocaleString call loads the browser's whole number library (about 300 ms on a phone) */
  var commas = function (n, dp) { var p = n.toFixed(dp).split('.'); return p[0].replace(/\B(?=(\d{3})+$)/g, ',') + (p[1] ? '.' + p[1] : ''); };
  var fmt = function (n) { return commas(+n.toFixed(2), (String(+n.toFixed(2)).split('.')[1] || '').length); };
  var usd = function (cr) { var v = cr * 25; return '$' + commas(v, v % 1 ? 2 : 0); };
  var store = {
    get: function () { try { return JSON.parse(localStorage.getItem('qc-estimate')) || {}; } catch (e) { return {}; } },
    set: function (v) { try { localStorage.setItem('qc-estimate', JSON.stringify(v)); } catch (e) { /* private mode */ } }
  };
  /* screen size, read once and again on resize: every read forces a layout */
  var V = w.QV = {};
  function measure() { V.w = w.innerWidth; V.h = w.innerHeight; }
  measure(); w.addEventListener('resize', measure);
  /* blocks start after the first paint, one by one in short slices, so the page answers taps while it loads */
  var jobs = [], going = false, chan = new MessageChannel();
  function run() { var t = performance.now(); while (jobs.length && performance.now() - t < 6) { try { jobs.shift()(); } catch (e) { setTimeout(function (x) { throw x; }, 0, e); } } if (jobs.length) chan.port2.postMessage(0); else going = false; }
  chan.port1.onmessage = run;
  w.QJ = function (fn) { jobs.push(fn); if (!going) { going = true; setTimeout(run, d.readyState === 'complete' ? 0 : 60); } };
  function each(sel, fn) { $$(sel).forEach(function (x) { w.QJ(function () { fn(x); }); }); }
  var POOLS = [[60, 'Pilot Sprint'], [120, 'Creative pod'], [240, 'Digital pod'], [360, 'Strategy pod']];

  /* ---------- Rolling digits ---------- */
  /* far away the number is plain text; the digits are built when it comes near */
  var near = !reduce && 'IntersectionObserver' in w && new IntersectionObserver(function (en) {
    en.forEach(function (x) { if (!x.isIntersecting) return; var n = x.target, v = n.textContent; near.unobserve(n); n.rolls = true; odo(n, v); });
  }, { rootMargin: '300px 0px' });
  function odo(node, text) {
    if (!node) return;
    if (!near || !node.rolls) { node.textContent = text; if (near) near.observe(node); return; }
    if (node.getAttribute('data-v') === text) return;
    node.setAttribute('data-v', text);
    var chars = text.split(''), fresh = false, digits = [];
    if (node.childElementCount !== chars.length) {
      node.textContent = '';
      chars.forEach(function () { node.appendChild(el('span')); });
    }
    chars.forEach(function (ch, i) {
      var s = node.children[i];
      if (!/\d/.test(ch)) { s.className = ''; s.style.width = ''; s.textContent = ch; return; }
      if (!s.classList.contains('od')) {
        s.className = 'od'; s.textContent = ''; fresh = true;
        var col = el('i'); for (var k = 0; k < 10; k++) col.appendChild(el('b', '', k)); s.appendChild(col);
      }
      digits.push([s, +ch]);
    });
    if (fresh) void node.offsetHeight;   /* one layout for all digits, then the roll starts from 0 */
    var widths = digits.map(function (x) { return x[0].firstChild.children[x[1]].getBoundingClientRect().width; });
    digits.forEach(function (x, i) { x[0].firstChild.style.transform = 'translateY(-' + x[1] + '0%)'; if (widths[i]) x[0].style.width = widths[i] + 'px'; });
  }
  if (d.fonts && d.fonts.ready) d.fonts.ready.then(function () { $$('.odo[data-v]').forEach(function (o) { var v = o.getAttribute('data-v'); o.removeAttribute('data-v'); odo(o, v); }); });
  function sayer(node) { var t; return function (m) { clearTimeout(t); t = setTimeout(function () { if (node) node.textContent = m; }, 500); }; }

  /* shared with extras.js */
  w.QF = { V: V, $: $, $$: $$, el: el, fmt: fmt, usd: usd, odo: odo, store: store, each: each, sayer: sayer, POOLS: POOLS, mark: function (n, t, ws) { mark(n, t, ws); }, split: function (q) { return split(q); } };

  /* ---------- Credit calculator ---------- */
  each('[data-calc]', function (c) {
    var r = $('input[type=range]', c), cr = $('[data-odo=credits]', c), val = $('[data-odo=value]', c), fit = $('.calc-fit', c), say = sayer($('[data-say]', c));
    cr.setAttribute('aria-hidden', 'true'); val.setAttribute('aria-hidden', 'true');
    function show(first) {
      var n = +r.value, exact = POOLS.filter(function (p) { return p[0] === n; })[0], next = POOLS.filter(function (p) { return p[0] >= n; })[0];
      r.style.setProperty('--p', ((n - 20) / 460 * 100).toFixed(2) + '%');
      r.setAttribute('aria-valuetext', n + ' credits, ' + usd(n));
      odo(cr, String(n)); odo(val, usd(n));
      fit.textContent = '';
      if (exact) { fit.append(n === 60 ? 'Matches the ' : 'Matches the ', el('b', '', exact[1]), n === 60 ? ', $1,500 for 14 days.' : '.'); }
      else if (next) { fit.append('Next published pool: ', el('b', '', next[1]), ' at ' + next[0] + ' credits.'); }
      else { fit.append('Above the largest published pool. ', el('b', '', 'We scope this with you.')); }
      $$('.pool', c).forEach(function (b) { b.setAttribute('aria-pressed', String(+b.getAttribute('data-pool') === n)); });
      $$('.covers li', c).forEach(function (li) { var k = Math.floor(n / +li.getAttribute('data-unit')); $('.cv-n', li).textContent = k; li.classList.toggle('zero', !k); });
      if (!first) say(n + ' credits, ' + usd(n) + '. ' + fit.textContent);
    }
    r.addEventListener('input', function () { show(); });
    $$('.pool', c).forEach(function (b) { b.addEventListener('click', function () { r.value = b.getAttribute('data-pool'); show(); }); });
    show(true);
  });

  /* ---------- Estimator ---------- */
  each('[data-estimator]', function (g) {
    var rows = $$('.est-row', g), say = sayer($('[data-say]', g)), est = {};
    var shared = /[#&]e=([\d.\-]+)/.exec(location.hash);
    if (shared) {
      shared[1].split('-').forEach(function (p) { var a = p.split('.'); if (rows[+a[0]] && +a[1] > 0) est[+a[0]] = Math.min(99, Math.floor(+a[1])); });
      requestAnimationFrame(function () { d.getElementById('estimate').scrollIntoView(); });
    } else { (store.get().q || []).forEach(function (a) { if (rows[a[0]]) est[a[0]] = Math.min(99, a[1]); }); }
    function sync(announce) {
      var total = 0, list = $('.est-list', g), tracks = {}, items = [];
      list.textContent = '';
      rows.forEach(function (row, i) {
        var q = est[i] || 0, cr = +row.getAttribute('data-cr'), t = row.getAttribute('data-track');
        $('output', row).textContent = q; $('[data-d="-1"]', row).disabled = !q; row.classList.toggle('has', q > 0);
        if (!q) return;
        total += q * cr; tracks[t] = (tracks[t] || 0) + q;
        items.push(q + ' × ' + row.getAttribute('data-name'));
        var li = el('li'); li.append(el('span', '', q + ' × ' + row.getAttribute('data-name')), el('b', '', fmt(q * cr))); list.appendChild(li);
      });
      $$('[data-tabn]', g).forEach(function (b) { var n = tracks[b.getAttribute('data-tabn')]; b.hidden = !n; b.textContent = n || ''; });
      odo($('[data-odo=est]', g), fmt(total));
      $('[data-est-money]', g).textContent = usd(total);
      $('.est-bar i', g).style.setProperty('--p', Math.min(100, total / 360 * 100) + '%');
      var fit = POOLS.filter(function (p) { return p[0] >= total; })[0];
      $('.est-fit', g).textContent = !total ? 'No deliverables added yet.' : fit ? 'Fits the ' + fit[1] + ' (' + fit[0] + ' credits), with ' + fmt(fit[0] - total) + ' to spare.' : 'Larger than any single published pod. We would scope this with you.';
      store.set(total ? { q: Object.keys(est).filter(function (k) { return est[k]; }).map(function (k) { return [+k, est[k]]; }), items: items, credits: total } : {});
      if (announce) say(fmt(total) + ' credits, ' + usd(total) + '. ' + $('.est-fit', g).textContent);
    }
    rows.forEach(function (row, i) {
      $$('[data-d]', row).forEach(function (b) {
        b.addEventListener('click', function () {
          est[i] = Math.max(0, Math.min(99, (est[i] || 0) + +b.getAttribute('data-d'))); sync(true);
          if (b.disabled) $('[data-d="1"]', row).focus();
        });
      });
    });
    $('[data-reset]', g).addEventListener('click', function () { est = {}; sync(true); });
    $('[data-copy]', g).addEventListener('click', function () {
      var b = this, code = Object.keys(est).filter(function (k) { return est[k]; }).map(function (k) { return k + '.' + est[k]; }).join('-');
      var url = location.origin + location.pathname + (code ? '#e=' + code : '');
      var done = function (m) { b.textContent = m; setTimeout(function () { b.textContent = 'Copy link'; }, 1800); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { done('Link copied'); }, function () { done('Copy failed'); }); else done('Copy not available');
    });
    sync(false);
  });

  /* ---------- Vendors → one team ---------- */
  each('[data-scatter]', function (s) {
    var btns = $$('[data-to]', s), touched = false;
    function set(v) { s.setAttribute('data-state', v); btns.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-to') === v)); }); }
    btns.forEach(function (b) { b.addEventListener('click', function () { touched = true; set(b.getAttribute('data-to')); }); });
    if (reduce || !('IntersectionObserver' in w)) return;
    set('was');
    var io = new IntersectionObserver(function (en) {
      if (!en[0].isIntersecting) return;
      io.disconnect(); setTimeout(function () { if (!touched) set('now'); }, 1500);
    }, { threshold: 0.55 });
    io.observe($('.sc-stage', s));
  });

  /* ---------- Pod carousel ---------- */
  each('[data-coverflow]', function (cf) {
    var stage = $('.cf-stage', cf), cards = $$('.cf-card', cf), n = cards.length, cur = 0, x0 = null, dx = 0, moved = false;
    var name = $('.cf-count b', cf), count = $('.cf-count span', cf);
    cf.classList.add('on');
    function place(shift) {
      cards.forEach(function (c, i) {
        var o = i - cur; if (o > n / 2) o -= n; if (o < -n / 2) o += n; if (o === -n / 2) o = n / 2;
        var f = o + (shift || 0), a = Math.abs(f);
        c.style.setProperty('--o', f); c.style.setProperty('--a', a); c.style.setProperty('--s', Math.max(-1, Math.min(1, f)));
        c.style.zIndex = 10 - Math.round(a * 2); c.style.visibility = a > 2.4 ? 'hidden' : 'visible';
        var on = o === 0; c.classList.toggle('cur', on);
        var body = $('.cf-body', c); if (on) body.removeAttribute('inert'); else body.setAttribute('inert', '');
      });
    }
    function go(k) { cur = (k + n) % n; name.textContent = $('h3', cards[cur]).textContent; count.textContent = (cur + 1) + ' of ' + n; place(); }
    $('.cf-prev', cf).addEventListener('click', function () { go(cur - 1); });
    $('.cf-next', cf).addEventListener('click', function () { go(cur + 1); });
    cf.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') { e.preventDefault(); go(cur - 1); } if (e.key === 'ArrowRight') { e.preventDefault(); go(cur + 1); } });
    cards.forEach(function (c, i) { c.addEventListener('click', function (e) { if (moved) { e.preventDefault(); return; } if (i !== cur) go(i); }); });
    stage.addEventListener('dragstart', function (e) { e.preventDefault(); });
    stage.addEventListener('pointerdown', function (e) { if (e.button) return; x0 = e.clientX; dx = 0; moved = false; });
    w.addEventListener('pointermove', function (e) {
      if (x0 === null) return; dx = e.clientX - x0;
      if (Math.abs(dx) > 8) { moved = true; stage.classList.add('drag'); place(dx / (cards[0].offsetWidth * 0.9)); }
    });
    function end() {
      if (x0 === null) return; x0 = null; stage.classList.remove('drag');
      if (moved) { var s = dx / (cards[0].offsetWidth * 0.9); go(cur - (Math.round(s) || (Math.abs(s) > 0.18 ? (s > 0 ? 1 : -1) : 0))); setTimeout(function () { moved = false; }, 0); }
    }
    w.addEventListener('pointerup', end); w.addEventListener('pointercancel', end);
    go(0);
  });

  /* ---------- Gates: progress follows the generic tabs ---------- */
  each('[data-gates]', function (g) {
    var tabs = $$('.gt', g);
    function sync() {
      var at = tabs.findIndex(function (t) { return t.getAttribute('aria-selected') === 'true'; });
      g.style.setProperty('--g', at * 25 + '%');
      tabs.forEach(function (t, i) { t.classList.toggle('done', i < at); });
    }
    new MutationObserver(sync).observe($('.gt-list', g), { subtree: true, attributeFilter: ['aria-selected'] });
    sync();
  });

  /* ---------- Comparison picker (small screens) ---------- */
  each('[data-cmpx]', function (c) {
    var b = $$('.seg button', c);
    b.forEach(function (x) { x.addEventListener('click', function () { c.setAttribute('data-col', x.getAttribute('data-col')); b.forEach(function (y) { y.setAttribute('aria-pressed', String(y === x)); }); }); });
  });

  /* ---------- Month: the list and the calendar point at each other ---------- */
  each('[data-month]', function (m) {
    var all = $$('[data-k]', m);
    all.forEach(function (x) {
      x.addEventListener('mouseenter', function () { m.classList.add('foc'); all.forEach(function (y) { y.classList.toggle('on', y.getAttribute('data-k') === x.getAttribute('data-k')); }); });
      x.addEventListener('mouseleave', function () { m.classList.remove('foc'); all.forEach(function (y) { y.classList.remove('on'); }); });
    });
  });

  /* ---------- Highlight matches without innerHTML ---------- */
  function mark(node, text, words) {
    node.textContent = '';
    if (!words.length) { node.textContent = text; return; }
    var re = new RegExp('(' + words.map(function (x) { return x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'ig');
    text.split(re).forEach(function (p, i) { if (p) node.append(i % 2 ? el('mark', '', p) : p); });
  }
  var split = function (q) { return q.trim().toLowerCase().split(/\s+/).filter(Boolean); };

  /* ---------- FAQ search ---------- */
  each('[data-faq]', function (f) {
    var q = $('#fq-q', f), groups = $$('.fq-g', f), chips = $$('[data-cat]', $('.seg', f)), cat = 'all', out = $('.fq-c', f), t;
    var items = $$('details', f).map(function (x) { var s = $('summary', x), pm = $('.pm', s), a = $('.a', x), sp = el('span', '', s.firstChild.textContent); s.replaceChild(sp, s.firstChild); return { x: x, sp: sp, a: a, q: sp.textContent, t: a.textContent, pm: pm }; });
    function run() {
      var ws = split(q.value), n = 0;
      items.forEach(function (i) {
        var hay = (i.q + ' ' + i.t).toLowerCase(), hit = ws.every(function (x) { return hay.indexOf(x) > -1; }), g = i.x.closest('.fq-g').getAttribute('data-cat');
        var on = hit && (cat === 'all' || cat === g); i.x.hidden = !on; if (on) n++;
        mark(i.sp, i.q, on ? ws : []); mark(i.a, i.t, on ? ws : []);
      });
      groups.forEach(function (g) { g.hidden = !$('details:not([hidden])', g); });
      $('.fq-none', f).hidden = n > 0;
      out.textContent = n + (n === 1 ? ' answer' : ' answers');
    }
    q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(run, 120); });
    chips.forEach(function (c) { c.addEventListener('click', function () { cat = c.getAttribute('data-cat'); chips.forEach(function (y) { y.setAttribute('aria-pressed', String(y === c)); }); run(); }); });
    function hash() { var x = location.hash.length > 1 && d.getElementById(location.hash.slice(1)); if (x && x.tagName === 'DETAILS') { x.open = true; x.scrollIntoView({ block: 'center' }); } }
    w.addEventListener('hashchange', hash); run(); hash();
  });

  /* ---------- Site search ---------- */
  (function () {
    var dlg = d.getElementById('cmdk'); if (!dlg || !dlg.showModal) return;
    var q = $('#ck-q', dlg), list = $('#ck-list', dlg), say = sayer($('#ck-say', dlg)), start = [].slice.call(list.childNodes), idx = null, at = -1;
    if (/Mac|iP(hone|ad)/.test(navigator.platform)) $$('.search-btn kbd').forEach(function (k) { k.textContent = '⌘ K'; });
    var opts = function () { return $$('.ck-i', list); };
    function pick(i) {
      var o = opts(); if (!o.length) { at = -1; q.removeAttribute('aria-activedescendant'); return; }
      at = (i + o.length) % o.length;
      o.forEach(function (x, k) { x.setAttribute('aria-selected', String(k === at)); });
      q.setAttribute('aria-activedescendant', o[at].id); o[at].scrollIntoView({ block: 'nearest' });
    }
    function open() {
      if (dlg.open) return;
      if (d.body.classList.contains('nav-open')) $('.burger').click();
      dlg.showModal(); q.focus(); q.select(); pick(0);
      if (!idx) fetch('/quantocos-flagship/search.json').then(function (r) { return r.json(); }).then(function (x) { idx = x; if (q.value) run(); }).catch(function () { idx = null; });
    }
    function run() {
      var ws = split(q.value); list.textContent = '';
      if (!ws.length) { start.forEach(function (x) { list.appendChild(x); }); pick(0); return; }
      var hits = (idx || []).map(function (p) {
        var t = p.t.toLowerCase(), all = (t + ' ' + p.d + ' ' + p.g).toLowerCase();
        if (!ws.every(function (x) { return all.indexOf(x) > -1; })) return null;
        return { p: p, s: ws.reduce(function (n, x) { return n + (t.indexOf(x) === 0 ? 5 : new RegExp('\\b' + x.replace(/\W/g, '')).test(t) ? 3 : t.indexOf(x) > -1 ? 2 : 0); }, 0) };
      }).filter(Boolean).sort(function (a, b) { return b.s - a.s; }).slice(0, 12);
      if (!hits.length) { list.appendChild(el('p', 'ck-none', idx ? 'Nothing matches “' + q.value.trim() + '”. Try a service, an industry or “pricing”.' : 'Loading…')); pick(0); if (idx) say('No results'); return; }
      var order = [], by = {};
      hits.forEach(function (h) { if (!by[h.p.g]) { by[h.p.g] = []; order.push(h.p.g); } by[h.p.g].push(h.p); });
      var k = 0;
      order.forEach(function (g) {
        var box = el('div'); box.setAttribute('role', 'group'); box.setAttribute('aria-label', g);
        var gh = el('p', 'ck-g', g); gh.setAttribute('aria-hidden', 'true'); box.appendChild(gh);
        by[g].forEach(function (p) {
          var a = el('a', 'ck-i'); a.href = p.u; a.id = 'ckr-' + k++; a.tabIndex = -1; a.setAttribute('role', 'option');
          var t = el('span', 't'), s = el('span', 'd'); mark(t, p.t, ws); mark(s, p.d, ws);
          a.append(t, s, start[0].querySelector('svg').cloneNode(true)); box.appendChild(a);
        });
        list.appendChild(box);
      });
      pick(0); say(hits.length + ' results');
    }
    $$('[data-search-open]').forEach(function (b) { b.addEventListener('click', open); });
    $('[data-search-close]', dlg).addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
    list.addEventListener('mousemove', function (e) { var o = e.target.closest('.ck-i'), i = opts().indexOf(o); if (i > -1 && i !== at) pick(i); });
    list.addEventListener('click', function (e) { if (e.target.closest('.ck-i')) dlg.close(); });
    q.addEventListener('input', run);
    q.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { e.preventDefault(); dlg.close(); return; }
      if (e.key === 'ArrowDown') { e.preventDefault(); pick(at + 1); }
      if (e.key === 'ArrowUp') { e.preventDefault(); pick(at - 1); }
      if (e.key === 'Enter') { e.preventDefault(); var o = opts()[at]; if (o) o.click(); }
    });
    d.addEventListener('keydown', function (e) { if ((e.metaKey || e.ctrlKey) && !e.altKey && e.key.toLowerCase() === 'k') { e.preventDefault(); if (dlg.open) dlg.close(); else open(); } });
  })();

  /* ---------- Booking steps ---------- */
  each('form[data-steps]', function (f) {
    var steps = $$('[data-step]', f), at = 0, back = $('[data-back]', f), next = $('[data-next]', f), send = $('[type=submit]', f), prog = $$('.bk-prog li', f);
    f.classList.add('stepped');
    function show(i, focus) {
      at = i; steps.forEach(function (s, k) { s.hidden = k !== i; }); prog.forEach(function (p, k) { p.classList.toggle('on', k <= i); });
      back.hidden = i === 0; next.hidden = i === steps.length - 1; send.hidden = i !== steps.length - 1;
      if (focus) { var x = $('input:not([type=hidden]),select,textarea', steps[i]); if (x) x.focus(); }
    }
    function ok() { return $$('input,select,textarea', steps[at]).every(function (x) { return x.reportValidity(); }); }
    next.addEventListener('click', function () { if (ok()) show(at + 1, true); });
    back.addEventListener('click', function () { show(at - 1, true); });
    f.addEventListener('keydown', function (e) { if (e.key === 'Enter' && e.target.tagName === 'INPUT' && at < steps.length - 1) { e.preventDefault(); next.click(); } });
    var box = $('[data-bk-est]', f), e = store.get();
    if (e.items && e.items.length) {
      box.hidden = false; $('b', box).textContent = 'Your estimate is attached';
      $('span', box).textContent = e.items.length + (e.items.length === 1 ? ' deliverable, ' : ' deliverables, ') + fmt(e.credits) + ' credits, ' + usd(e.credits);
      $('input', box).value = e.items.join('; ') + ' = ' + fmt(e.credits) + ' credits';
      $('button', box).addEventListener('click', function () { $('input', box).value = ''; box.hidden = true; });
    }
    show(0);
  });

  /* ---------- Mobile action bar: after the hero, away from forms and footer ---------- */
  (function () {
    var bar = $('[data-mbar]'); if (!bar || !('IntersectionObserver' in w) || $('form.book')) return;
    var hide = 0, past = false;
    function sync() { bar.classList.toggle('show', past && !hide); }
    var io = new IntersectionObserver(function (en) { en.forEach(function (x) { if (x.target.qcIn !== x.isIntersecting) { if (x.isIntersecting) hide++; else if (x.target.qcIn) hide--; x.target.qcIn = x.isIntersecting; } }); sync(); });
    $$('.contact, .footer, .ctax').forEach(function (x) { io.observe(x); });
    w.addEventListener('scroll', function () { var p = w.scrollY > V.h * 0.8; if (p !== past) { past = p; sync(); } }, { passive: true });
  })();

  /* ---------- Dot Field: a sprung membrane of dots that a pointer can stir ---------- */
  each('[data-dotfield]', function (cv) {
    var ctx = cv.getContext('2d'), host = cv.parentNode, G = 21, W, H, C, R, ox, oy, vx, vy, raf = 0, vis = false, awake = 0, last = 0, px = null, py = 0, col;
    function size() {
      var b = cv.getBoundingClientRect(), dpr = Math.min(w.devicePixelRatio || 1, 2);
      if (!b.width) return; W = b.width; H = b.height; cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      C = Math.ceil(W / G) + 2; R = Math.ceil(H / G) + 2; ox = new Float32Array(C * R); oy = new Float32Array(C * R); vx = new Float32Array(C * R); vy = new Float32Array(C * R);
      col = getComputedStyle(cv).color; draw(0);
    }
    function draw(t) {
      ctx.clearRect(0, 0, W, H); ctx.fillStyle = col;
      for (var b = 0; b < 5; b++) {
        ctx.beginPath(); ctx.globalAlpha = 0.2 + b * 0.13;
        for (var j = 0; j < R; j++) for (var i = 0; i < C; i++) {
          var tone = 0.5 + 0.28 * Math.sin(i * 0.21 + t * 0.35) + 0.28 * Math.sin(j * 0.27 - t * 0.28 + i * 0.09);
          var k = j * C + i, m = Math.abs(ox[k]) + Math.abs(oy[k]), s = Math.max(0, Math.min(4, Math.floor(tone * 4 + m * 0.12)));
          if (s !== b) continue;
          var r = 0.6 + s * 0.45, x = i * G + ox[k], y = j * G + oy[k]; ctx.moveTo(x + r, y); ctx.arc(x, y, r, 0, 6.2832);
        }
        ctx.fill();
      }
      ctx.globalAlpha = 1;
    }
    function step(h) {
      var e = 0, i, j, k;
      for (j = 0; j < R; j++) for (i = 0; i < C; i++) {
        k = j * C + i;
        var sx = (i ? ox[k - 1] : 0) + (i < C - 1 ? ox[k + 1] : 0) + (j ? ox[k - C] : 0) + (j < R - 1 ? ox[k + C] : 0);
        var sy = (i ? oy[k - 1] : 0) + (i < C - 1 ? oy[k + 1] : 0) + (j ? oy[k - C] : 0) + (j < R - 1 ? oy[k + C] : 0);
        vx[k] += (-26 * ox[k] + 340 * (sx - 4 * ox[k]) - 2.4 * vx[k]) * h; vy[k] += (-26 * oy[k] + 340 * (sy - 4 * oy[k]) - 2.4 * vy[k]) * h;
      }
      for (k = 0; k < ox.length; k++) { ox[k] += vx[k] * h; oy[k] += vy[k] * h; e = Math.max(e, Math.abs(vx[k]), Math.abs(ox[k]) * 8); }
      return e;
    }
    function frame(now) {
      raf = 0; if (!vis) return;
      if (awake || now - last > 40) {
        if (awake) { var e = 0; for (var s = 0; s < 2; s++) e = step(1 / 120); if (e < 2) { awake = 0; ox.fill(0); oy.fill(0); vx.fill(0); vy.fill(0); } }
        draw(now / 1000); last = now;
      }
      raf = requestAnimationFrame(frame);
    }
    function start() { if (vis && !raf && !reduce && W) raf = requestAnimationFrame(frame); }
    host.addEventListener('pointermove', function (e) {
      if (reduce || !W || e.pointerType === 'touch') return;
      var b = cv.getBoundingClientRect(), x = e.clientX - b.left, y = e.clientY - b.top;
      if (px !== null) {
        var mx = Math.max(-40, Math.min(40, x - px)), my = Math.max(-40, Math.min(40, y - py));
        for (var j = Math.max(0, Math.floor((y - 80) / G)); j < Math.min(R, (y + 80) / G); j++) for (var i = Math.max(0, Math.floor((x - 80) / G)); i < Math.min(C, (x + 80) / G); i++) {
          var f = 1 - Math.hypot(i * G - x, j * G - y) / 80; if (f > 0) { vx[j * C + i] += mx * f * f * 6; vy[j * C + i] += my * f * f * 6; }
        }
        awake = 1; start();
      }
      px = x; py = y;
    });
    host.addEventListener('pointerleave', function () { px = null; });
    var stale = true; new ResizeObserver(function () { stale = true; if (vis) { stale = false; size(); } }).observe(cv);
    new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; if (vis && stale) { stale = false; size(); } start(); }).observe(cv);
  });
})();
