/* Quantocos — third feature set, on top of features.js (QF) and the scroll loop in showcase.js (QC). */
(function () {
  'use strict';
  var F = window.QF, C = window.QC, d = document, w = window; if (!F) return;
  var $ = F.$, $$ = F.$$, el = F.el, reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var keep = { get: function (k) { try { return sessionStorage.getItem(k) || ''; } catch (e) { return ''; } }, set: function (k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* private mode */ } } };
  var SPEC = [[45, 212, 191], [134, 239, 172], [242, 213, 130], [251, 146, 60], [248, 113, 113]];
  function spec(t) { t = Math.max(0, Math.min(.9999, t)) * 4; var i = t | 0, f = t - i, a = SPEC[i], b = SPEC[i + 1]; return 'rgb(' + a.map(function (v, k) { return Math.round(v + (b[k] - v) * f); }).join() + ')'; }
  /* runs step(now) every frame while the element is on screen and the tab is visible */
  function loop(node, step) {
    var vis = false, raf = 0;
    function frame(t) { raf = 0; if (!vis || d.hidden) return; step(t); if (!reduce) raf = requestAnimationFrame(frame); }
    function kick() { if (vis && !raf) raf = requestAnimationFrame(frame); }
    if ('IntersectionObserver' in w) new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; kick(); }, { rootMargin: '80px 0px' }).observe(node);
    d.addEventListener('visibilitychange', kick);
    return kick;
  }
  function when(node, fn) { if (!('IntersectionObserver' in w)) return fn(); var io = new IntersectionObserver(function (en) { if (en.some(function (x) { return x.isIntersecting; })) { io.disconnect(); fn(); } }, { rootMargin: '400px 0px' }); io.observe(node); }

  /* ---------- Split-flap digits ---------- */
  function flap(node, text) {
    if (node.getAttribute('data-v') === text) return;
    if (!node.children.length) {
      node.setAttribute('aria-label', text);
      text.split('').forEach(function (c) { var s = el('span', 'fl' + (c === ':' ? ' sep' : '')); s.setAttribute('aria-hidden', 'true'); if (c === ':') s.textContent = c; else { s.v = 0; s.append(el('b', 't', 0), el('b', 'u', 0)); } node.appendChild(s); });
      node.setAttribute('role', 'text');
    }
    node.setAttribute('data-v', text); node.setAttribute('aria-label', text);
    text.split('').forEach(function (c, i) { var s = node.children[i]; if (c !== ':') { s.to = +c; turn(s); } });
  }
  function turn(s) {
    if (s.busy || s.v === s.to) return;
    var old = s.v, nw = reduce ? s.to : (old + 1) % 10;   /* a real flap board only turns forward, one leaf at a time */
    s.v = nw; s.children[0].textContent = nw;
    if (reduce) { s.children[1].textContent = nw; return; }
    s.busy = true;
    var a = el('b', 't ft', old), b = el('b', 'u fb', nw); s.append(a, b);
    setTimeout(function () { s.children[1].textContent = nw; a.remove(); b.remove(); s.busy = false; turn(s); }, 330);
  }

  /* ---------- Globe + shared hours ---------- */
  F.each('[data-reach]', function (g) { when(g, function () {
    var rows = $$('.rc-row', g), home = $('[data-home]', g), range = $('#rc-s', g), say = F.sayer($('[data-say]', g)), cur = null;
    var HYD = [17.4, 78.5], IST = 330;
    function offset(tz) {   /* minutes ahead of UTC, right now, daylight saving included */
      var now = new Date(), p = {};
      new Intl.DateTimeFormat('en-US', { timeZone: tz, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric' }).formatToParts(now).forEach(function (x) { p[x.type] = +x.value; });
      return Math.round((Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - Math.floor(now / 60000) * 60000) / 60000);
    }
    var hhmm = function (m) { m = ((Math.round(m) % 1440) + 1440) % 1440; return ('0' + (m / 60 | 0)).slice(-2) + ':' + ('0' + m % 60).slice(-2); };
    var span = function (m) { var h = m / 60 | 0, r = Math.round(m % 60); return (h ? h + ' h' : '') + (h && r ? ' ' : '') + (r ? r + ' min' : '') || '0 h'; };
    rows.forEach(function (r) { r.off = offset(r.getAttribute('data-tz')); });
    /* start from the visitor's own clock: the city that shares it, or a row of their own */
    var here = '', mine = null;
    try { here = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) { /* keep the list */ }
    if (here) {
      var o = -new Date().getTimezoneOffset();
      mine = rows.filter(function (r) { return r.getAttribute('data-tz') === here; })[0] || rows.filter(function (r) { return r.off === o; })[0];
      if (!mine && o !== IST) {
        mine = rows[0].cloneNode(true); mine.off = o; $('.rc-city', mine).textContent = here.split('/').pop().replace(/_/g, ' ');
        ['data-lat', 'data-lon'].forEach(function (k) { mine.removeAttribute(k); }); mine.setAttribute('data-opt', 'Other');
        var li = el('li'); li.appendChild(mine); $('.rc-board ul', g).prepend(li); rows.unshift(mine);
      }
    }
    /* both days on the client's 24-hour clock */
    function shared(off, start) {
      var a = 540, b = 1080, s = start * 60 - IST + off, out = [];
      [-2880, -1440, 0, 1440, 2880].forEach(function (k) { var x = Math.max(a, s + k), y = Math.min(b, s + k + 540); if (y > x) out.push([x, y]); });
      return out;
    }
    var total = function (l) { return l.reduce(function (n, x) { return n + x[1] - x[0]; }, 0); };
    function best(off) {   /* the smallest move from a 09:00 start that gives four shared hours, or the most there is */
      var pick = 9, top = -1;
      for (var k = 0; k <= 12; k++) for (var q = -1; q <= 1; q += 2) { var s = 9 + q * k / 2; if (s < 6 || s > 15) continue; var t = total(shared(off, s)); if (t >= 240) return s; if (t > top) { top = t; pick = s; } }
      return pick;
    }
    function bar(i, x, y) { i.style.setProperty('--l', x / 1440); i.style.setProperty('--w', Math.max(0, y - x) / 1440); }
    function plan(quiet) {
      var st = +range.value, both = shared(cur.off, st), t = total(both), name = $('.rc-city', cur).textContent, s = ((st * 60 - IST + cur.off) % 1440 + 1440) % 1440, pods = $$('.pdy', g), ov = $$('.rc-both i', g);
      $('[data-rc-sum]', g).textContent = t ? span(t) + ' together, every working day' : 'No shared hours at this setting';
      $('[data-rc-when]', g).textContent = t ? both.map(function (x) { return hhmm(x[0]) + ' to ' + hhmm(x[1]); }).join(' and ') + ', ' + name + ' time.' : 'Move the pod’s day earlier or later.';
      $('[data-rc-shift]', g).textContent = hhmm(st * 60) + ' to ' + hhmm(st * 60 + 540) + ' IST'; range.setAttribute('aria-valuetext', hhmm(st * 60) + ' to ' + hhmm(st * 60 + 540) + ' in Hyderabad');
      $('[data-rc-you]', g).textContent = name;
      bar($('.you', g), 540, 1080); bar(pods[0], s, Math.min(1440, s + 540)); bar(pods[1], 0, Math.max(0, s + 540 - 1440));
      [0, 1].forEach(function (k) { bar(ov[k], both[k] ? both[k][0] : 0, both[k] ? both[k][1] : 0); });
      if (!quiet) say(name + ': ' + $('[data-rc-sum]', g).textContent + '. ' + $('[data-rc-when]', g).textContent);
    }
    function clocks() { var u = Date.now() / 60000; flap(home, hhmm(Math.floor(u) + IST)); rows.forEach(function (r) { flap($('[data-flap]', r), hhmm(Math.floor(u) + r.off)); }); }
    function pick(r, quiet) { cur = r; rows.forEach(function (x) { x.setAttribute('aria-pressed', String(x === r)); }); range.value = best(r.off); plan(quiet); aim(); }
    rows.forEach(function (r) { $('.rc-sh', r).textContent = total(shared(r.off, best(r.off))) / 60 + ' h shared'; r.addEventListener('click', function () { pick(r); }); });
    range.addEventListener('input', function () { plan(); });
    $('[data-rc-book]', g).addEventListener('click', function () { keep.set('qc-tz', cur.getAttribute('data-opt')); });

    /* the globe: land dots on a sphere, seen straight on */
    var cv = $('canvas', g), cx = cv.getContext('2d'), R = Math.PI / 180, dots = [], hex = cv.getAttribute('data-land'), bit = 0;
    for (var la = 82; la >= -56; la = +(la - 2.4).toFixed(4)) for (var n = Math.max(1, Math.floor(360 * Math.cos(la * R) / 2.4 + .5)), i = 0; i < n; i++, bit++) if (parseInt(hex[bit >> 2], 16) >> (3 - (bit & 3)) & 1) dots.push([Math.sin(la * R), Math.cos(la * R), (-180 + 360 * i / n) * R]);
    var lon = 60 * R, lat = 20 * R, tlon = lon, tlat = lat, S = 0, dpr = 1, arc = null, born = 0, drag = null, kick;
    var vec = function (p) { var a = p[0] * R, b = p[1] * R; return [Math.cos(a) * Math.cos(b), Math.cos(a) * Math.sin(b), Math.sin(a)]; };
    function see(v, k) { var c = Math.cos(lon), s = Math.sin(lon), x = v[1] * c - v[0] * s, q = v[0] * c + v[1] * s; return [x * k, (v[2] * Math.cos(lat) - q * Math.sin(lat)) * k, (v[2] * Math.sin(lat) + q * Math.cos(lat)) * k]; }
    function aim() {
      var a = vec(HYD), la2 = cur.getAttribute('data-lat'), m;
      if (la2 === null) { arc = null; tlon = cur.off / 4 * R; tlat = 20 * R; }
      else {
        var b = vec([+la2, +cur.getAttribute('data-lon')]), om = Math.acos(a[0] * b[0] + a[1] * b[1] + a[2] * b[2]); arc = [];
        for (var k = 0; k <= 64; k++) { var t = k / 64, p = Math.sin((1 - t) * om) / Math.sin(om), q = Math.sin(t * om) / Math.sin(om); arc.push([a[0] * p + b[0] * q, a[1] * p + b[1] * q, a[2] * p + b[2] * q, 1 + om * .13 * Math.sin(Math.PI * t)]); }
        m = arc[32]; tlat = Math.max(-30, Math.min(46, Math.asin(m[2]) / R * .8)) * R; tlon = Math.atan2(m[1], m[0]);
      }
      while (tlon - lon > Math.PI) tlon -= 2 * Math.PI; while (tlon - lon < -Math.PI) tlon += 2 * Math.PI;
      born = performance.now(); if (reduce) { lon = tlon; lat = tlat; } if (kick) kick();
    }
    function size() { dpr = Math.min(w.devicePixelRatio || 1, 1.75); var c = cv.clientWidth; if (!c) return; S = c; cv.width = cv.height = Math.round(c * dpr); }
    function draw(now) {
      if (!S) size(); if (!S) return;
      if (!drag) { lon += (tlon - lon) * .06; lat += (tlat - lat) * .06; }
      var r = S * .43, o = S / 2, cl = Math.cos(lat), sl = Math.sin(lat), z = S / 640;
      cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, S, S);
      var gr = cx.createRadialGradient(o - r * .35, o - r * .4, r * .1, o, o, r); gr.addColorStop(0, '#182033'); gr.addColorStop(1, '#0B0F19');
      cx.fillStyle = gr; cx.beginPath(); cx.arc(o, o, r, 0, 7); cx.fill();
      var rim = cx.createLinearGradient(o - r, o - r, o + r, o + r); SPEC.forEach(function (c, k) { rim.addColorStop(k / 4, 'rgba(' + c + ',.75)'); }); cx.strokeStyle = rim; cx.lineWidth = 1.2; cx.stroke();
      var bins = [[], [], [], []];
      for (var i = 0; i < dots.length; i++) { var p = dots[i], dl = p[2] - lon, cd = p[1] * Math.cos(dl), zz = sl * p[0] + cl * cd; if (zz < .04) continue; bins[Math.min(3, zz * 4 | 0)].push(p[1] * Math.sin(dl), cl * p[0] - sl * cd); }
      bins.forEach(function (b, k) { cx.fillStyle = 'rgba(243,241,234,' + [.2, .42, .62, .8][k] + ')'; var q = (1.5 + k * .42) * Math.max(.62, z); cx.beginPath(); for (var j = 0; j < b.length; j += 2) { var x = o + b[j] * r, y = o - b[j + 1] * r; cx.moveTo(x + q / 2, y); cx.arc(x, y, q / 2, 0, 6.3); } cx.fill(); });
      function mark(v, c, label, side) { var p = see(v, 1); if (p[2] < .02) return; var x = o + p[0] * r, y = o - p[1] * r; cx.fillStyle = c; cx.beginPath(); cx.arc(x, y, 4.5, 0, 7); cx.fill(); if (!reduce) { var t = (now % 2200) / 2200; cx.globalAlpha = 1 - t; cx.strokeStyle = c; cx.lineWidth = 1.2; cx.beginPath(); cx.arc(x, y, 4.5 + t * 15, 0, 7); cx.stroke(); cx.globalAlpha = 1; }
        cx.font = '600 ' + (S < 420 ? 14 : 15) + 'px "Noto Sans",sans-serif'; cx.textBaseline = 'middle'; var tw = cx.measureText(label).width, lx = side > 0 ? x + 12 : x - 12 - tw; lx = Math.max(2, Math.min(S - tw - 2, lx)); cx.lineWidth = 4; cx.lineJoin = 'round'; cx.strokeStyle = 'rgba(8,11,18,.85)'; cx.strokeText(label, lx, y); cx.fillStyle = '#F3F1EA'; cx.fillText(label, lx, y); }
      var hv = vec(HYD), east = 1;
      if (arc) {
        var grow = reduce ? 1 : Math.min(1, Math.max(0, (now - born - 250) / 1100)), upto = Math.floor(grow * 64), last = null;
        cx.lineCap = 'round';
        for (var k = 0; k <= upto; k++) { var a = arc[k], p = see(a, a[3]), hid = p[2] < 0 && p[0] * p[0] + p[1] * p[1] < 1, at = [o + p[0] * r, o - p[1] * r]; if (last && !hid) { cx.strokeStyle = spec(k / 64); cx.lineWidth = 2.2; cx.beginPath(); cx.moveTo(last[0], last[1]); cx.lineTo(at[0], at[1]); cx.stroke(); } last = hid ? null : at; }
        if (grow === 1 && !reduce) { var f = (now % 2600) / 2600 * 64, a2 = arc[f | 0], p2 = see(a2, a2[3]); if (p2[2] > 0 || p2[0] * p2[0] + p2[1] * p2[1] > 1) { cx.fillStyle = '#fff'; cx.beginPath(); cx.arc(o + p2[0] * r, o - p2[1] * r, 3, 0, 7); cx.fill(); } }
        east = see(arc[64], 1)[0] > see(hv, 1)[0] ? -1 : 1;
        if (grow > .9) mark(arc[64], '#F2D582', $('.rc-city', cur).textContent, -east);
      }
      mark(hv, '#2DD4BF', 'Hyderabad', east);
    }
    cv.addEventListener('pointerdown', function (e) { drag = [e.clientX, e.clientY, lon, lat]; cv.setPointerCapture(e.pointerId); cv.classList.add('drag'); });
    cv.addEventListener('pointermove', function (e) { if (!drag) return; lon = drag[2] - (e.clientX - drag[0]) / (S * .43); lat = Math.max(-1, Math.min(1, drag[3] + (e.pointerType === 'mouse' ? (e.clientY - drag[1]) / (S * .43) : 0))); tlon = lon; tlat = lat; if (reduce) draw(0); });
    ['pointerup', 'pointercancel'].forEach(function (x) { cv.addEventListener(x, function () { drag = null; cv.classList.remove('drag'); }); });
    if ('ResizeObserver' in w) new ResizeObserver(function () { size(); if (reduce) draw(0); }).observe(cv);
    kick = loop(cv, draw); pick(mine || rows[0], true); clocks(); setInterval(function () { if (!d.hidden) clocks(); }, 5000);
  }); });
  /* the booking form keeps what was chosen elsewhere */
  (function () {
    var z = $('#b-tz'), co = $('#b-co'), tz = keep.get('qc-tz'), n = keep.get('qc-co'); if (!z) return;
    if (tz) [].forEach.call(z.options, function (o) { if (o.text === tz) z.value = o.value; });
    if (n && co && !co.value) co.value = n;
    if (keep.get('qc-pilot')) { var r = $$('input[name=goal]').filter(function (x) { return /Pilot/.test(x.value); })[0]; if (r && !$('input[name=goal]:checked')) r.checked = true; }
  })();

  /* ---------- Review board ---------- */
  F.each('[data-board]', function (b) {
    var st = $('.bd-stage', b), side = $('.bd-side', b), bs = $$('[data-fix]', b), you = $('.c-you', b), pod = $('.c-pod', b), say = F.sayer($('[data-say]', b)), done = [], again = $('[data-bd-reset]', b);
    var AT = [[.5, .33], [.8, .4], [.25, .8]], WORDS = ['Headline rewritten', 'Photo replaced', 'Button restyled'];
    function to(c, x, y) { c.style.transform = 'translate(' + Math.round(st.clientWidth * x) + 'px,' + Math.round(st.clientHeight * y) + 'px)'; }
    function rest() { to(you, .62, .8); to(pod, .06, .06); }
    function show() {
      var n = done.filter(Boolean).length, ok = n === 3;
      bs.forEach(function (x, i) { st.classList.toggle('f' + i, !!done[i]); x.setAttribute('aria-pressed', String(!!done[i])); $('.bd-s', x).textContent = done[i] ? WORDS[i] : 'Resolve'; });
      $('[data-bd-count]', b).textContent = ok ? 'Approved' : n + ' of 3'; $('[data-bd-state]', b).textContent = ok ? 'at G4, client review' : 'notes resolved';
      $('[data-bd-done]', b).textContent = ok ? 'All notes are resolved. The work moves to G5, go-live.' : 'Approval opens when every note is resolved.';
      side.classList.toggle('ok', ok); again.hidden = !n;
    }
    bs.forEach(function (x, i) { x.addEventListener('click', function () {
      if (done[i]) { done[i] = false; show(); return; }
      to(you, AT[i][0] + .08, AT[i][1] + .1); to(pod, AT[i][0], AT[i][1]);
      done[i] = true; setTimeout(show, reduce ? 0 : 620); say(WORDS[i] + '. ' + done.filter(Boolean).length + ' of 3 notes resolved.');
    }); });
    again.addEventListener('click', function () { done = []; show(); rest(); bs[0].focus(); });
    if ('ResizeObserver' in w) new ResizeObserver(function () { if (!done.some(Boolean)) rest(); }).observe(st); else rest();
    show();
  });

  /* ---------- Numeral steps ---------- */
  F.each('[data-numerals]', function (g) {
    if (!C) return; var li = $$('li', g), reel = $('.ns-num span', g), pr = $('.ns-prog i', g), at = -1;
    C.scene(g, function () { return w.QV.w > 1024; }, function () {}, function () { li.forEach(function (x) { x.classList.remove('lit'); }); }, function () {
      var r = C.rect(g), t = C.clamp((w.QV.h / 2 - r.top) / r.height, 0, 1), k = Math.min(li.length - 1, Math.floor(t * li.length));
      pr.style.setProperty('--q', t.toFixed(4));
      if (k !== at || !li[k].classList.contains('lit')) { at = k; reel.style.setProperty('--k', k); li.forEach(function (x, i) { x.classList.toggle('lit', i === k); }); }
    });
  });

  /* ---------- Pilot pass ---------- */
  F.each('[data-pass]', function (p) {
    var c = $('.pp-c', p), f = $('[data-pass-form]'), inp = $('#pp-n'), name = $('[data-pass-name]', p);
    inp.addEventListener('input', function () { name.textContent = inp.value.trim() || 'Your company'; });
    f.addEventListener('submit', function (e) { e.preventDefault(); keep.set('qc-co', inp.value.trim()); keep.set('qc-pilot', '1'); location.href = f.getAttribute('action'); });
    if (reduce) return;
    function tilt(x, y) { c.style.setProperty('--ry', (x * 14).toFixed(2) + 'deg'); c.style.setProperty('--rx', (-y * 10).toFixed(2) + 'deg'); c.style.setProperty('--fx', (50 + x * 100).toFixed(1) + '%'); }
    p.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = p.getBoundingClientRect(); c.classList.add('live'); tilt((e.clientX - r.left) / r.width - .5, (e.clientY - r.top) / r.height - .5); });
    p.addEventListener('pointerleave', function () { c.classList.remove('live'); tilt(0, 0); });
    tilt(-.2, .05);
  });

  /* ---------- Particle story: one cloud, four shapes, driven by the scroll ---------- */
  F.each('[data-forms]', function (s) {
    if (!C || reduce) return;
    var cv = $('canvas', s), cx = cv.getContext('2d'), li = $$('li', s), N = 0, P = [], shapes = [], W = 0, H = 0, dpr = 1, t = 0, mark = null, mx = -999, my = -999, on = false, SPR = [];
    var im = new Image(), want = false;
    im.onload = function () {
      var q = 150, c = el('canvas'), x = c.getContext('2d', { willReadFrequently: true }); c.width = c.height = q; x.drawImage(im, 0, 0, q, q);
      var px = x.getImageData(0, 0, q, q).data; mark = [];
      for (var i = 0; i < q * q; i++) if (px[i * 4 + 3] > 110) mark.push([(i % q) / q - .5, (i / q | 0) / q - .5]);
      if (on) build();
    };
    for (var k = 0; k < 24; k++) SPR.push(spec(k / 23));
    function build() {
      dpr = Math.min(w.devicePixelRatio || 1, 1.5); W = cv.clientWidth; H = cv.clientHeight; if (!W) return;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      N = 3400; var big = Math.min(H * .7, W * .44), ox = W * .7, oy = H / 2 + 30, rnd = mul(7);
      var sc = [], grid = [], ball = [], q = [];
      var cols = 5, per = Math.ceil(N / cols), sub = 9, rowsN = Math.ceil(per / sub);
      for (var i = 0; i < N; i++) {
        sc.push([W * (.02 + rnd() * .96), H * (.03 + rnd() * .94), 0]);
        var c = i % cols, j = (i / cols) | 0; grid.push([ox + (c - 2) * big * .215 + (j % sub - 4) * big * .0175, oy + ((j / sub | 0) / rowsN - .5) * big, 0]);
        var y = 1 - 2 * (i + .5) / N, r = Math.sqrt(1 - y * y), a = i * 2.39996; ball.push([Math.cos(a) * r, y, Math.sin(a) * r]);
        var m = mark && mark.length ? mark[(i * 7919) % mark.length] : [Math.cos(a) * .4, Math.sin(a) * .4]; q.push([ox + (m[0] + (rnd() - .5) / 150) * big * 1.04, oy + (m[1] + (rnd() - .5) / 150) * big * 1.04, 0]);
      }
      shapes = [sc, grid, ball, q]; s.ox = ox; s.oy = oy; s.big = big;
      if (P.length !== N) { P = sc.map(function (p) { return { x: p[0], y: p[1], d: rnd(), s: 1.5 + rnd() * 1.5 }; }); }
    }
    function mul(a) { return function () { a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
    function goal(k, i, now, out) {
      var p = shapes[k][i];
      if (k === 2) { var a = now / 5200, c = Math.cos(a), n = Math.sin(a), x = p[0] * c + p[2] * n, z = p[2] * c - p[0] * n; out[0] = s.ox + x * s.big * .47; out[1] = s.oy + p[1] * s.big * .47; out[2] = .35 + .65 * (z + 1) / 2; }
      else { out[0] = p[0] + (k ? 0 : Math.sin(now / 1700 + i) * 9); out[1] = p[1] + (k ? 0 : Math.cos(now / 2100 + i * 1.7) * 9); out[2] = k ? 1 : .6; }
    }
    var A = [0, 0, 0], B = [0, 0, 0];
    function draw(now) {
      if (!on || !shapes.length) return;
      /* hold on each shape, then travel to the next */
      var pos = t * 3.35, seg = Math.min(2, pos | 0), f = C.clamp((pos - seg - .3) / .62, 0, 1); if (pos >= 3) { seg = 2; f = 1; }
      cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, W, H);
      var paths = SPR.map(function () { return []; });
      for (var i = 0; i < N; i++) {
        var p = P[i], g = C.clamp(f * 1.45 - p.d * .45, 0, 1); g = g * g * (3 - 2 * g);
        goal(seg, i, now, A); goal(seg + 1, i, now, B);
        var x = A[0] + (B[0] - A[0]) * g, y = A[1] + (B[1] - A[1]) * g, lift = Math.sin(g * Math.PI) * 60 * (p.d - .5); y += lift; x += lift * .6;
        var dx = x - mx, dy = y - my, dd = dx * dx + dy * dy; if (dd < 12100) { var u = (1 - Math.sqrt(dd) / 110) * 42, h = Math.sqrt(dd) || 1; x += dx / h * u; y += dy / h * u; }
        p.x += (x - p.x) * .16; p.y += (y - p.y) * .16;
        var col = Math.max(0, Math.min(23, (((p.x - s.ox + p.y - s.oy) / s.big * .5 + .5) * 24) | 0)), al = A[2] + (B[2] - A[2]) * g;
        paths[col].push(p.x, p.y, p.s * (.55 + al * .6));
      }
      paths.forEach(function (b, c) { if (!b.length) return; cx.fillStyle = SPR[c]; cx.beginPath(); for (var j = 0; j < b.length; j += 3) cx.rect(b[j], b[j + 1], b[j + 2], b[j + 2]); cx.fill(); });
      var at = Math.min(3, Math.round(seg + f)); li.forEach(function (x, i) { x.classList.toggle('on', i === at); x.classList.toggle('past', i < at); });
    }
    C.scene(s, function () { return w.QV.w > 900 && w.QV.h >= 560; }, function () { on = true; if (!want) { want = true; im.src = s.getAttribute('data-img'); } if (W !== cv.clientWidth || H !== cv.clientHeight) build(); }, function () { on = false; }, function () { t = C.through(s); });
    s.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; var r = cv.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
    s.addEventListener('pointerleave', function () { mx = my = -999; });
    loop(s, draw);
  });

  /* ---------- Article reader: the browser's own voice, with the spoken word marked ---------- */
  F.each('[data-listen]', function (b) {
    var S = w.speechSynthesis, bar = $('[data-listen-bar]'), prose = $('.prose'); if (!S || !w.SpeechSynthesisUtterance || !bar || !prose) return;
    var parts = $$('h2,p', prose).filter(function (x) { return !x.closest('.takeaways,.about-piece'); }), at = -1, rate = 1, state = 'idle', run = 0, tog = $('[data-ls=toggle]', bar), now = $('[data-ls-now]', bar), pro = $('.ls-p i', bar), RATES = [1, 1.25, 1.5, .8];
    var paint = w.Highlight && w.CSS && CSS.highlights;
    function clear() { parts.forEach(function (p) { p.classList.remove('reading-now'); }); if (paint) CSS.highlights.delete('spoken'); }
    function ui() { var p = state === 'play'; bar.classList.toggle('playing', p); b.classList.toggle('playing', p); $('span', b).textContent = p ? 'Pause' : state === 'pause' ? 'Resume' : 'Listen'; tog.setAttribute('aria-label', p ? 'Pause' : 'Resume'); bar.hidden = state === 'idle'; }
    function word(p, i, len) { if (!paint) return; var tw = d.createTreeWalker(p, 4), n; while ((n = tw.nextNode())) { if (i < n.length) { var r = d.createRange(); r.setStart(n, i); r.setEnd(n, Math.min(n.length, i + len)); CSS.highlights.set('spoken', new w.Highlight(r)); return; } i -= n.length; } }
    function speak(i) {
      var me = ++run; S.cancel(); clear();
      if (i >= parts.length) { stop(); return; }
      at = i; state = 'play'; var p = parts[i], text = p.textContent, u = new SpeechSynthesisUtterance(text); u.lang = 'en-US'; u.rate = rate;
      p.classList.add('reading-now'); now.textContent = text; pro.style.setProperty('--p', i / parts.length);
      var r = p.getBoundingClientRect(); if (r.top < 90 || r.bottom > w.innerHeight - 110) p.scrollIntoView({ block: 'center', behavior: reduce ? 'auto' : 'smooth' });
      u.onboundary = function (e) { if (me !== run || e.name === 'sentence') return; var m = /^[^\s]+/.exec(text.slice(e.charIndex)); if (m) word(p, e.charIndex, m[0].replace(/[.,;:!?”)]+$/, '').length || 1); pro.style.setProperty('--p', (i + e.charIndex / text.length) / parts.length); };
      u.onend = function () { if (me === run && state === 'play') speak(i + 1); };
      u.onerror = function (e) { if (me === run && e.error !== 'interrupted' && e.error !== 'canceled') { stop(); $('span', b).textContent = 'No voice available'; } };
      S.speak(u); ui();
    }
    function stop() { run++; S.cancel(); state = 'idle'; at = -1; clear(); ui(); }
    function toggle() { if (state === 'play') { state = 'pause'; run++; S.cancel(); ui(); } else speak(Math.max(0, at)); }   /* resume from the start of the paragraph: pause() is unreliable on phones */
    b.hidden = false; b.addEventListener('click', toggle); tog.addEventListener('click', toggle);
    $('[data-ls=stop]', bar).addEventListener('click', function () { stop(); b.focus(); });
    $('[data-ls=rate]', bar).addEventListener('click', function () { rate = RATES[(RATES.indexOf(rate) + 1) % RATES.length]; this.textContent = rate + '×'; this.setAttribute('aria-label', 'Reading speed, ' + rate + ' times'); if (state === 'play') speak(at); });
    w.addEventListener('pagehide', function () { S.cancel(); });
  });
})();
