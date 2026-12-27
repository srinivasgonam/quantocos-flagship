/* Quantocos — sixth feature set. Runs after studio.js. */
(function () {
  'use strict';
  var F = window.QF, d = document, w = window; if (!F) return;
  var $ = F.$, $$ = F.$$, el = F.el, reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches, fine = w.matchMedia('(hover:hover) and (pointer:fine)').matches, NS = 'http://www.w3.org/2000/svg';
  function press(bs, on) { bs.forEach(function (b) { b.setAttribute('aria-pressed', String(b === on)); }); }
  function near(node, fn, th) { if (!('IntersectionObserver' in w)) return fn(); var io = new IntersectionObserver(function (en) { if (en[0].isIntersecting) { io.disconnect(); fn(); } }, { threshold: th || .35 }); io.observe(node); }
  function pop(n) { if (!reduce) n.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 420, easing: 'cubic-bezier(.2,.7,.1,1)' }); }
  /* puts list items in a new order and slides each one to its place */
  function shuffle(ul, items) {
    if (items.every(function (x, i) { return ul.children[i] === x; })) return;
    var was = items.map(function (x) { return x.getBoundingClientRect().top; }), f = d.activeElement; items.forEach(function (x) { ul.appendChild(x); }); if (f && ul.contains(f)) f.focus({ preventScroll: true });
    if (!reduce) items.forEach(function (x, i) { var dy = was[i] - x.getBoundingClientRect().top; if (dy) x.animate([{ transform: 'translateY(' + dy + 'px)' }, { transform: 'none' }], { duration: 520, easing: 'cubic-bezier(.2,.7,.1,1)' }); });
  }

  /* ---------- Sketch: compares the drawing with six shapes, point by point ---------- */
  F.each('[data-sketch]', function (b) {
    var cv = $('canvas', b), cx = cv.getContext('2d'), say = $('[data-sk-say]', b), li = $$('.sk-s li', b), S = [], cur = null, t = 0, run = 0;
    function poly(p) { return [p.concat([p[0]])]; }
    var T = 6.28318, circ = [], heart = [], star = [], penta = [], i;
    for (i = 0; i <= 48; i++) circ.push([Math.cos(i / 48 * T), Math.sin(i / 48 * T)]);
    for (i = 0; i <= 48; i++) { var a = i / 48 * T; heart.push([16 * Math.pow(Math.sin(a), 3), -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a))]); }
    for (i = 0; i < 10; i++) { var r = i % 2 ? .42 : 1; star.push([Math.sin(i / 10 * T) * r, -Math.cos(i / 10 * T) * r]); }
    for (i = 0; i < 5; i++) penta.push([Math.sin(i * 2 / 5 * T), -Math.cos(i * 2 / 5 * T)]);
    var M = { Circle: [[circ]], Square: [poly([[0, 0], [1, 0], [1, 1], [0, 1]]), poly([[0, 0], [1.5, 0], [1.5, 1], [0, 1]])], Triangle: [poly([[.5, 0], [1, .87], [0, .87]]), poly([[.5, 0], [.8, 1], [.2, 1]]), poly([[0, 0], [0, 1], [1, 1]])], Star: [poly(star), poly(penta)], Heart: [[heart]], Tick: [[[[0, .55], [.35, 1], [1, 0]]], [[[0, .7], [.25, 1], [1, 0]]]] };
    function cloud(ss) {
      var len = 0, p = [], n = 72; ss.forEach(function (s) { for (var i = 1; i < s.length; i++) len += Math.hypot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1]); }); if (!len) return null;
      ss.forEach(function (s) { for (var i = 1; i < s.length; i++) { var L = Math.hypot(s[i][0] - s[i - 1][0], s[i][1] - s[i - 1][1]), k = Math.max(1, Math.round(L / len * n)); for (var j = 0; j < k; j++) p.push([s[i - 1][0] + (s[i][0] - s[i - 1][0]) * j / k, s[i - 1][1] + (s[i][1] - s[i - 1][1]) * j / k]); } });
      var xs = p.map(function (q) { return q[0]; }), ys = p.map(function (q) { return q[1]; }), x0 = Math.min.apply(0, xs), x1 = Math.max.apply(0, xs), y0 = Math.min.apply(0, ys), y1 = Math.max.apply(0, ys), z = Math.max(x1 - x0, y1 - y0);
      return p.map(function (q) { return [(q[0] - (x0 + x1) / 2) / z, (q[1] - (y0 + y1) / 2) / z]; });
    }
    function gap(A, B) { return A.reduce(function (s, p) { var m = 9; B.forEach(function (q) { var x = p[0] - q[0], y = p[1] - q[1], k = x * x + y * y; if (k < m) m = k; }); return s + Math.sqrt(m); }, 0) / A.length; }
    Object.keys(M).forEach(function (k) { M[k] = M[k].map(cloud); });
    function line(s, from) { cx.strokeStyle = '#F2D582'; cx.lineWidth = 11; cx.lineCap = cx.lineJoin = 'round'; cx.beginPath(); for (var i = Math.max(0, from); i < s.length; i++) cx[i === from || !i ? 'moveTo' : 'lineTo'](s[i][0], s[i][1]); cx.stroke(); }
    function wipe() { clearTimeout(t); run++; S = []; cur = null; cx.clearRect(0, 0, 720, 540); b.classList.remove('used'); say.textContent = 'Waiting for a line.'; li.forEach(function (l) { l.className = ''; $('i', l).style.setProperty('--p', 0); $('b', l).textContent = '0%'; }); }
    function guess() {
      var c = cloud(S), pts = S.reduce(function (n, s) { return n + s.length; }, 0); if (!c || pts < 6) return;
      var g = li.map(function (l) { return Math.min.apply(0, M[l.getAttribute('data-s')].map(function (m) { return (gap(c, m) + gap(m, c)) / 2; })); }), lo = Math.min.apply(0, g), e = g.map(function (x) { return Math.exp(-(x - lo) / .012); }), sum = e.reduce(function (x, y) { return x + y; }, 0), trust = Math.max(0, Math.min(1, (.16 - lo) / .09)), best = 0;
      var p = e.map(function (x, i) { if (e[i] > e[best]) best = i; return x / sum * trust; });
      li.forEach(function (l, i) { l.className = i === best && p[i] >= .5 ? 'top' : ''; $('i', l).style.setProperty('--p', p[i].toFixed(3)); $('b', l).textContent = Math.round(p[i] * 100) + '%'; });
      var n = li[best].getAttribute('data-s').toLowerCase(); say.textContent = p[best] >= .8 ? 'That’s a ' + n + '.' : p[best] >= .5 ? 'Probably a ' + n + '.' : 'Not sure. A person should look.'; pop(say);
    }
    function at(e) { var r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * 720, (e.clientY - r.top) / r.height * 540]; }
    cv.addEventListener('pointerdown', function (e) { if (e.button) return; if (S.auto) wipe(); clearTimeout(t); b.classList.add('used'); cur = [at(e)]; S.push(cur); try { cv.setPointerCapture(e.pointerId); } catch (x) {} });
    cv.addEventListener('pointermove', function (e) { if (!cur) return; (e.getCoalescedEvents ? e.getCoalescedEvents() : [e]).concat(e).forEach(function (v) { cur.push(at(v)); }); line(cur, Math.max(0, cur.length - 14)); });
    ['pointerup', 'pointercancel'].forEach(function (k) { cv.addEventListener(k, function () { if (cur) { cur = null; t = setTimeout(guess, 450); } }); });
    $('[data-sk-clear]', b).addEventListener('click', wipe);
    li.forEach(function (l) { $('button', l).addEventListener('click', function () {
      wipe(); b.classList.add('used'); S.auto = true; var my = run, src = M[l.getAttribute('data-s')][0], s = [], k = 0, a = Math.random() * 6; src.concat(l.getAttribute('data-s') === 'Tick' ? [] : [src[0]]).forEach(function (p, i) { s.push([360 + p[0] * 370 + Math.sin(i * .3 + a) * 7, 270 + p[1] * 370 + Math.cos(i * .23 + a) * 7]); }); S.push(s);
      (function go() { if (my !== run) return; var n = reduce ? s.length : Math.min(s.length, k + 2); line(s.slice(0, n), Math.max(0, k - 1)); k = n; if (k < s.length) requestAnimationFrame(go); else guess(); })();
    }); });
  });

  /* ---------- One message, every format ---------- */
  F.each('[data-formats]', function (b) {
    var a = $('.fm-a', b), p = $('p', a), st = $('.fm-s', b), inp = $('input', b), fs = $$('[data-f]', b), ms = $$('[data-m].x,button[data-m]', b), f = '1/1', probe = el('p');
    probe.style.cssText = 'visibility:hidden;transition:none;pointer-events:none;height:auto;bottom:auto'; probe.setAttribute('aria-hidden', 'true'); a.appendChild(probe);
    function draw() {
      var q = f.split('/'), r = q[0] / q[1], W = st.clientWidth - 42, H = st.clientHeight - 42, x = Math.min(W, H * r), y = x / r, wide = r > 3, tall = r < .8, m = a.getAttribute('data-m'), full = m === 'night', pad = Math.max(12, Math.min(x, y) * .06);
      a.style.width = x + 'px'; a.style.height = y + 'px'; a.style.setProperty('--pw', full || !(wide || r > 1.4) ? '100%' : wide ? '32%' : '46%'); a.style.setProperty('--ph', full || wide || r > 1.4 ? '100%' : tall ? '56%' : '50%');
      var tw = !full && (wide || r > 1.4) ? x * (wide ? .68 : .54) : x, th = full ? y * (wide ? .86 : .62) : wide ? y * .86 : r > 1.4 ? y * .72 : y * (tall ? .44 : .5); probe.textContent = p.textContent; probe.style.width = tw + 'px'; probe.style.padding = p.style.padding = pad + 'px'; p.style.width = tw + 'px';
      var lo = 10, hi = 170; while (hi - lo > 1) { var z = (lo + hi) / 2; probe.style.fontSize = z + 'px'; if (probe.offsetHeight <= th && probe.scrollWidth <= Math.ceil(tw)) lo = z; else hi = z; } p.style.fontSize = lo + 'px';
      var tag = $('span', a); tag.style.visibility = wide ? 'hidden' : ''; tag.style.color = !full && !tall && r < 1.4 || !full && tall ? 'var(--paper)' : ''; tag.style.textShadow = tag.style.color ? '0 1px 8px rgba(8,11,18,.8)' : '';
    }
    fs.forEach(function (x) { x.addEventListener('click', function () { f = x.getAttribute('data-f'); press(fs, x); draw(); }); }); ms.forEach(function (x) { x.addEventListener('click', function () { a.setAttribute('data-m', x.getAttribute('data-m')); press(ms, x); draw(); }); });
    inp.addEventListener('input', function () { p.textContent = inp.value.trim() || 'Your line here.'; draw(); });
    if ('ResizeObserver' in w) new ResizeObserver(draw).observe(st); if (d.fonts) d.fonts.ready.then(draw); draw();
  });

  /* ---------- Swipe: hand it over or keep it ---------- */
  F.each('[data-swipe]', function (b) {
    var li = $$('.cq-d li', b), v = $('[data-cq-v]', b), y = $('[data-cq-w]', b), bs = $$('[data-pick]', b), dots = $$('ol li', b), at = 0, ok = 0, st = null; b.classList.add('live');
    function lay() { li.forEach(function (l, i) { var k = i - at; l.classList.toggle('gone', k < 0); l.classList.toggle('top', !k); l.style.zIndex = 20 - i; l.style.setProperty('--k', Math.max(0, Math.min(3, k))); if (k >= 0) l.style.transform = ''; if (k) l.setAttribute('aria-hidden', 'true'); else l.removeAttribute('aria-hidden'); }); }
    function pick(a) {
      if (at >= li.length) { at = ok = 0; dots.forEach(function (x) { x.className = ''; }); bs[0].hidden = false; bs[1].textContent = 'A person decides'; v.textContent = 'What would you do?'; y.textContent = 'There is a short reason after each answer.'; lay(); return; }
      var l = li[at], good = l.getAttribute('data-a') === a, s = a === 'ai' ? -1 : 1; if (good) ok++; dots[at].className = good ? 'y' : 'n'; l.style.transform = 'translate(' + s * 130 + '%,30px) rotate(' + s * 16 + 'deg)'; at++;
      v.textContent = good ? 'We agree.' : l.getAttribute('data-a') === 'ai' ? 'We would hand it over.' : 'We would keep it.'; y.textContent = l.getAttribute('data-w');
      if (at === li.length) { y.textContent += ' That was the last one: you agreed with us on ' + ok + ' of ' + li.length + '.'; bs[0].hidden = true; bs[1].textContent = 'Start again'; } lay(); pop(v);
    }
    bs.forEach(function (x) { x.addEventListener('click', function () { pick(x.getAttribute('data-pick')); }); });
    li.forEach(function (l) {
      l.addEventListener('pointerdown', function (e) { if (l !== li[at] || e.button) return; st = [e.clientX, 0]; try { l.setPointerCapture(e.pointerId); } catch (x) {} l.classList.add('drag'); });
      l.addEventListener('pointermove', function (e) { if (!st || l !== li[at]) return; st[1] = e.clientX - st[0]; l.style.transform = 'translateX(' + st[1] + 'px) rotate(' + st[1] / 16 + 'deg)'; });
      ['pointerup', 'pointercancel'].forEach(function (k) { l.addEventListener(k, function () { if (!st) return; var x = k === 'pointerup' ? st[1] : 0; st = null; l.classList.remove('drag'); if (Math.abs(x) > 80) pick(x < 0 ? 'ai' : 'person'); else l.style.transform = ''; }); });
    });
    lay();
  });

  /* ---------- Connection map ---------- */
  F.each('[data-map]', function (b) {
    var m = $('.mp-m', b), bs = $$('[data-go]', b), ol = $$('ol', b), N = {}, run = 0, s = d.createElementNS(NS, 'svg'); b.classList.add('live');
    s.setAttribute('class', 'mp-w'); s.setAttribute('viewBox', '0 0 100 100'); s.setAttribute('preserveAspectRatio', 'none'); s.setAttribute('aria-hidden', 'true'); m.prepend(s);
    $$('li', m).forEach(function (l) { var x = +l.getAttribute('data-x'), y = +l.getAttribute('data-y'); l.style.left = x + '%'; l.style.top = y + '%'; N[l.getAttribute('data-n')] = { l: l, x: x, y: y }; });
    function path(a, c, k) { var p = d.createElementNS(NS, 'path'), mx = (a.x + c.x) / 2, my = (a.y + c.y) / 2 + (Math.abs(a.y - c.y) < 12 ? 9 : 0); p.setAttribute('d', 'M' + a.x + ' ' + a.y + 'Q' + mx + ' ' + my + ' ' + c.x + ' ' + c.y); p.setAttribute('class', k); s.appendChild(p); return p; }
    Object.keys(N).forEach(function (k) { if (k !== 'apara') path(N.apara, N[k], 'b'); });
    function go(i) {
      var my = ++run, st = $$('li', ol[i]), k = 0; ol.forEach(function (o, j) { o.hidden = j !== i; }); $$('.g', s).forEach(function (p) { p.remove(); }); Object.keys(N).forEach(function (n) { N[n].l.classList.toggle('on', n === 'apara'); }); st.forEach(function (l) { l.classList.remove('on'); });
      (function step() {
        if (my !== run) return; var n = N[st[k].getAttribute('data-n')]; st[k].classList.add('on'); n.l.classList.add('on'); if (++k >= st.length) return; var p = path(n, N[st[k].getAttribute('data-n')], 'g'); if (reduce) return step();
        p.setAttribute('pathLength', 1); p.style.strokeDasharray = '1 1'; p.style.vectorEffect = 'none'; p.style.strokeWidth = '.6px'; p.animate([{ strokeDashoffset: 1 }, { strokeDashoffset: 0 }], { duration: 750, delay: 250, fill: 'both', easing: 'ease-in-out' }).onfinish = step;
      })();
    }
    bs.forEach(function (x, i) { x.addEventListener('click', function () { press(bs, x); go(i); }); }); near(m, function () { if (!run) go(0); });
  });

  /* ---------- Exploded stack ---------- */
  F.each('[data-layers]', function (b) {
    if (reduce) { b.classList.add('open'); return; } near(b, function () { b.classList.add('open'); }, .5);
    if (fine) { b.addEventListener('pointermove', function (e) { var r = b.getBoundingClientRect(); b.style.setProperty('--rx', ((e.clientX - r.left) / r.width - .5) * 14 + 'deg'); b.style.setProperty('--ry', (.5 - (e.clientY - r.top) / r.height) * 10 + 'deg'); }); b.addEventListener('pointerleave', function () { b.style.removeProperty('--rx'); b.style.removeProperty('--ry'); }); }
  });

  /* ---------- Role finder ---------- */
  F.each('[data-roles]', function (b) {
    var ts = $$('[data-en]', b), ul = $('ul', b), li = $$('li', ul), say = $('[data-rf-say]', b);
    ts.forEach(function (t) { t.addEventListener('click', function () {
      t.setAttribute('aria-pressed', String(t.getAttribute('aria-pressed') !== 'true')); var on = ts.filter(function (x) { return x.getAttribute('aria-pressed') === 'true'; }), s = li.map(function () { return 0; });
      on.forEach(function (x) { x.getAttribute('data-en').split(' ').forEach(function (i, k) { s[i] += k ? .6 : 1; }); }); li.forEach(function (l, i) { $('i', l).style.setProperty('--p', on.length ? Math.min(1, s[i] / on.length).toFixed(2) : 0); });
      var o = li.slice().sort(function (p, q) { return s[li.indexOf(q)] - s[li.indexOf(p)] || li.indexOf(p) - li.indexOf(q); }); shuffle(ul, o); say.textContent = on.length ? 'Closest match: ' + $('b', o[0]).textContent + '.' : 'Nothing chosen yet, so roles are in no special order.';
    }); });
    $$('[data-role]', b).forEach(function (a) { a.addEventListener('click', function (e) { var r = a.getAttribute('data-role'), m = $$('[data-board-dep] [data-ask]').filter(function (x) { return x.getAttribute('data-ask') === r; })[0]; if (m) { e.preventDefault(); m.click(); } }); });
  });

  /* ---------- Press kit ---------- */
  F.each('[data-press]', function (b) {
    var say = $('[data-pk-say]', b), bs = $$('[data-len]', b), c = $('[data-pk-copy]', b);
    function copy(t, node, was) { var end = function (m) { node.textContent = m; say.textContent = m; setTimeout(function () { node.textContent = was; }, 1600); }; if (navigator.clipboard) navigator.clipboard.writeText(t).then(function () { end('Copied'); }, function () { end('Copy failed'); }); else end('Copy not available'); }
    bs.forEach(function (x) { x.addEventListener('click', function () { press(bs, x); $$('[data-v]', b).forEach(function (p) { p.hidden = p.getAttribute('data-v') !== x.getAttribute('data-len'); }); }); });
    c.addEventListener('click', function () { copy($('[data-v]:not([hidden])', b).textContent, c, 'Copy text'); });
    $$('[data-hex]', b).forEach(function (x) { var h = x.getAttribute('data-hex'); x.addEventListener('click', function () { copy(h, $('span', x), h); }); });
  });

  /* ---------- Flash cards, taken from the list on the page ---------- */
  F.each('[data-cards]', function (b) {
    var all = $$('.gl-i').map(function (x) { return [$('dt', x).textContent, $('dd p', x).textContent]; }); if (!all.length) return;
    var c = $('.fc-c', b), n = $('[data-fc-n]', b), p = $('.fc-p', b), bs = $$('[data-fc]', b), q = [], f = $('.fc-f', c), k = $('.fc-k', c);
    function face() { var o = c.classList.contains('flip'); f.setAttribute('aria-hidden', String(o)); k.setAttribute('aria-hidden', String(!o)); }
    function show() { var done = !q.length; c.classList.remove('flip'); face(); p.style.setProperty('--p', 1 - q.length / all.length); n.textContent = done ? 'All ' + all.length + ' learned.' : q.length + (q.length === 1 ? ' card left' : ' cards left'); bs[0].hidden = done; bs[1].textContent = done ? 'Start again' : 'I knew it'; $('b', f).textContent = done ? 'Finished' : q[0][0]; setTimeout(function () { $('em', k).textContent = done ? 'You now speak fluent Quantocos.' : q[0][1]; }, reduce ? 0 : 250); }
    function deal() { q = all.slice(); for (var i = q.length - 1; i; i--) { var j = Math.random() * (i + 1) | 0, t = q[i]; q[i] = q[j]; q[j] = t; } show(); }
    c.addEventListener('click', function () { c.classList.toggle('flip'); face(); });
    bs.forEach(function (x) { x.addEventListener('click', function () { if (!q.length) return deal(); var t = q.shift(); if (x.getAttribute('data-fc') === 'again') q.push(t); show(); if (!reduce) c.animate([{ transform: 'translateX(' + (x.getAttribute('data-fc') === 'ok' ? 34 : -34) + 'px)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 380, easing: 'cubic-bezier(.2,.7,.1,1)' }); }); }); deal();
  });

  /* ---------- Agent that stops and asks ---------- */
  F.each('[data-agent]', function (b) {
    var li = $$('ol li', b), log = $('[role=log]', b), again = $('[data-ag-again]', b), my = 0; b.classList.add('live');
    function put(t, s, c) { var x = el('li', c); x.append(el('b', '', t), el('span', '', s)); log.appendChild(x); pop(x); }
    function go(i, id) {
      if (id !== my) return; if (i === li.length) { again.hidden = false; return; } var l = li[i], t = $('b', l).textContent; l.classList.add('now');
      if (l.getAttribute('data-g') === '0') { setTimeout(function () { if (id !== my) return; l.className = 'done'; put(t, 'Done by the agent.', ''); go(i + 1, id); }, reduce ? 0 : 1300); return; }
      var r = el('div', 'ag-b'); [['Approve', 'data-y', 'you'], ['Decline', 'data-n', 'no']].forEach(function (o) { var x = el('button', '', o[0]); x.type = 'button'; x.setAttribute('aria-label', o[0] + ': ' + t); x.addEventListener('click', function () { r.remove(); l.className = 'done'; put(t, (o[2] === 'you' ? 'Approved by you. ' : 'Declined by you. ') + l.getAttribute(o[1]), o[2]); go(i + 1, id); var nx = $('.ag-b button', b); (nx || again).focus({ preventScroll: true }); }); r.appendChild(x); }); l.appendChild(r); pop(r);
    }
    function start() { my++; again.hidden = true; log.textContent = ''; li.forEach(function (l) { l.className = ''; var r = $('.ag-b', l); if (r) r.remove(); }); go(0, my); }
    again.addEventListener('click', start); near(b, start);
  });

  /* ---------- Best fit ---------- */
  F.each('[data-fit]', function (b) {
    var rs = $$('input', b), ul = $('ul', b), li = $$('li', ul), v = $('[data-cw-v]', b), W = ['Not important', 'Nice to have', 'Important', 'Essential'];
    function upd() {
      var s = [0, 0, 0, 0], max = 0; rs.forEach(function (r) { var k = +r.value; r.nextElementSibling.textContent = W[k]; r.setAttribute('aria-valuetext', W[k]); max += k * 3; r.getAttribute('data-w').split(' ').forEach(function (n, i) { s[i] += k * n; }); });
      li.forEach(function (l, i) { var p = max ? s[i] / max : 0; $('i', l).style.setProperty('--p', p.toFixed(3)); $('span', l).textContent = Math.round(p * 100) + '%'; }); var o = li.slice().sort(function (p, q) { return s[li.indexOf(q)] - s[li.indexOf(p)] || li.indexOf(p) - li.indexOf(q); }); shuffle(ul, o);
      var tie = max && s[li.indexOf(o[0])] === s[li.indexOf(o[1])], t = !max ? 'Move a slider.' : tie ? 'Too close to call.' : { Freelancer: 'Hire a freelancer.', Agency: 'Use an agency.', 'In-house hire': 'Hire in-house.' }[$('b', o[0]).textContent] || 'Try a GC³ pod.'; if (v.textContent !== t) { v.textContent = t; pop(v); }
    }
    rs.forEach(function (r) { r.addEventListener('input', upd); }); upd();
  });

  /* ---------- Reading list that fits the time ---------- */
  F.each('[data-reading]', function (b) {
    var r = $('input', b), out = $('[data-rp-m]', b), say = $('[data-rp-say]', b), ul = $('ul', b), li = $$('li', ul), M = li.map(function (l) { return +l.getAttribute('data-m'); });
    function upd() { var t = +r.value, best = 0, sum = -1; for (var k = 1; k < 1 << li.length; k++) { var s = 0; for (var i = 0; i < li.length; i++) if (k >> i & 1) s += M[i]; if (s <= t && s > sum) { sum = s; best = k; } } var inn = li.filter(function (l, i) { return best >> i & 1; }), no = li.filter(function (l, i) { return !(best >> i & 1); }); inn.forEach(function (l) { l.classList.remove('out'); }); no.forEach(function (l) { l.classList.add('out'); }); shuffle(ul, inn.concat(no)); out.textContent = t; say.textContent = inn.length + (inn.length === 1 ? ' article, ' : ' articles, ') + sum + ' minutes of reading.'; }
    r.addEventListener('input', upd); upd();
  });
})();
