/* Quantocos — fourth feature set, used across every page. Runs after scenes.js. */
(function () {
  'use strict';
  var F = window.QF, d = document, w = window; if (!F) return;
  var $ = F.$, $$ = F.$$, el = F.el, reduce = w.matchMedia('(prefers-reduced-motion: reduce)').matches, IO = 'IntersectionObserver' in w;
  var SPEC = [[45, 212, 191], [134, 239, 172], [242, 213, 130], [251, 146, 60], [248, 113, 113]];
  function spec(t) { t = Math.max(0, Math.min(.9999, t)) * 4; var i = t | 0, f = t - i; return 'rgb(' + SPEC[i].map(function (v, k) { return Math.round(v + (SPEC[i + 1][k] - v) * f); }).join() + ')'; }
  function keep(k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* private mode */ } }
  function near(node, fn, m) { if (!IO) return fn(); var io = new IntersectionObserver(function (en) { if (en.some(function (x) { return x.isIntersecting; })) { io.disconnect(); fn(); } }, { rootMargin: m || '300px 0px' }); io.observe(node); }
  /* step(now) runs each frame while the node is on screen and step keeps returning true; kick() wakes it */
  function loop(node, step) {
    var vis = false, raf = 0;
    function frame(t) { raf = 0; if (vis && !d.hidden && step(t)) kick(); }
    function kick() { if (vis && !raf) raf = requestAnimationFrame(frame); }
    if (IO) new IntersectionObserver(function (en) { vis = en[en.length - 1].isIntersecting; kick(); }).observe(node); else vis = true;
    d.addEventListener('visibilitychange', kick); return kick;
  }
  function burst(node) {
    if (reduce || !node.animate) return; var r = node.getBoundingClientRect();
    for (var i = 0; i < 22; i++) (function (i) {
      var s = el('span', 'spark'), a = Math.random() * 6.28, v = 50 + Math.random() * 90; s.style.left = r.left + r.width / 2 + 'px'; s.style.top = r.top + r.height / 2 + 'px'; s.style.background = spec(i / 21); d.body.appendChild(s);
      s.animate([{ transform: 'none', opacity: 1 }, { transform: 'translate(' + Math.cos(a) * v + 'px,' + (Math.sin(a) * v + 40) + 'px) rotate(' + v * 3 + 'deg) scale(.3)', opacity: 0 }], { duration: 650 + Math.random() * 350, easing: 'cubic-bezier(.1,.7,.3,1)' }).onfinish = function () { s.remove(); };
    })(i);
  }

  /* ---------- Footer wordmark ---------- */
  F.each('.f-mark', function (m) {
    var busy = false;
    m.addEventListener('pointermove', function (e) { if (e.pointerType !== 'mouse') return; busy = true; var r = m.getBoundingClientRect(); m.style.setProperty('--mx', e.clientX - r.left + 'px'); m.style.setProperty('--my', e.clientY - r.top + 'px'); m.classList.add('lit'); });
    m.addEventListener('pointerleave', function () { m.classList.remove('lit'); });
    if (!reduce) near(m, function () {   /* one pass of light when it first appears */
      var t0 = performance.now(); m.classList.add('lit');
      (function go(t) { if (busy) return; var k = (t - t0) / 1900; m.style.setProperty('--mx', (-15 + Math.max(0, k) * 130) + '%'); if (k < 1) requestAnimationFrame(go); else m.classList.remove('lit'); })(t0);
    }, '0px 0px -12% 0px');
  });

  /* ---------- Light ribbons ---------- */
  F.each('.statement', function (s) { near(s, function () {
    var cv = el('canvas', 'lv'), gl = cv.getContext('webgl', { premultipliedAlpha: true, antialias: false, powerPreference: 'low-power', failIfMajorPerformanceCaveat: true }); if (!gl || w.QSOFT(gl)) return;
    function sh(t, src) { var x = gl.createShader(t); gl.shaderSource(x, src); gl.compileShader(x); return x; }
    var p = gl.createProgram();
    gl.attachShader(p, sh(gl.VERTEX_SHADER, 'attribute vec2 a;varying vec2 u;void main(){u=a*.5+.5;gl_Position=vec4(a,0.,1.);}'));
    gl.attachShader(p, sh(gl.FRAGMENT_SHADER, 'precision mediump float;varying vec2 u;uniform float t,m;void main(){vec3 c=vec3(0.);for(int i=0;i<5;i++){float f=float(i);vec3 k=i==0?vec3(.18,.83,.75):i==1?vec3(.53,.94,.67):i==2?vec3(.95,.84,.51):i==3?vec3(.98,.57,.24):vec3(.97,.44,.44);' +
      'float x=u.x*2.4+f*.35;float y=.5+.2*sin(x+t*.35+f*.5)+.11*sin(x*2.1-t*.27+f*1.3)+(m-.5)*.12*u.x+(f-2.)*.035;float w=.018+.05*(.5+.5*sin(x*1.4+t*.2+f*2.));float q=(u.y-y)/w;float e=exp(-q*q)*.36+smoothstep(.0,1.,1.-abs(q)*.32)*.05;c+=k*e*(.55+.45*sin(x*1.8-t*.4+f));}c=min(c,vec3(.62));gl_FragColor=vec4(c,max(c.r,max(c.g,c.b)));}'));
    gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) return; gl.useProgram(p);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(p, 0, 'a');
    var at = gl.getAttribLocation(p, 'a'); gl.enableVertexAttribArray(at); gl.vertexAttribPointer(at, 2, gl.FLOAT, false, 0, 0);
    var T = gl.getUniformLocation(p, 't'), M = gl.getUniformLocation(p, 'm'), m = .5, tm = .5, W = 0;
    s.classList.add('has-lv'); s.prepend(cv);
    s.addEventListener('pointermove', function (e) { var r = s.getBoundingClientRect(); tm = 1 - (e.clientY - r.top) / r.height; });
    loop(s, function (now) { if (W !== s.clientWidth) { W = s.clientWidth; cv.width = Math.round(W * .6); cv.height = Math.round(s.clientHeight * .6); gl.viewport(0, 0, cv.width, cv.height); } m += (tm - m) * .04; gl.uniform1f(T, reduce ? 8 : now / 1000); gl.uniform1f(M, m); gl.drawArrays(gl.TRIANGLES, 0, 3); return !reduce; })();
  }); });

  /* ---------- Approval flow ---------- */
  F.each('[data-flow]', function (b) {
    var li = $$('li', b), say = $('[data-wk-say]', b), run = $('[data-wk-run]', b), ok = $('[data-wk-ok]', b), back = $('[data-wk-back]', b), line = $('.wk-line', b), timer = 0, touched = false, rounds = 0;
    function name(i) { return $('b', li[i]).textContent; }
    function at(i) { li.forEach(function (x, k) { x.classList.toggle('done', k < i); x.classList.toggle('now', k === i); }); $('i', line).style.setProperty('--w', Math.min(1, i / 4)); }
    function wait(on, focus) { ok.hidden = back.hidden = !on; run.hidden = true; if (on && focus) ok.focus({ preventScroll: true }); }
    function go(i, focus) {
      clearTimeout(timer); at(i);
      if (i === 2) { say.textContent = rounds ? 'Revised and back with you. Approve it, or send it back again.' : 'Waiting for you: ' + name(2) + '.'; wait(true, focus); return; }
      if (i > 4) { say.textContent = 'Done. One person decided; the rest ran on its own.'; run.textContent = 'Run it again'; run.hidden = false; if (focus) run.focus({ preventScroll: true }); burst($('.wk-i', li[4])); return; }
      say.textContent = 'Step ' + (i + 1) + ' of 5: ' + name(i) + '.'; timer = setTimeout(function () { go(i + 1, focus); }, reduce ? 500 : 1150);
    }
    run.addEventListener('click', function () { touched = true; rounds = 0; run.hidden = true; b.focus && 0; go(0, true); });
    ok.addEventListener('click', function () { burst(ok); wait(false); go(3, true); });
    back.addEventListener('click', function () { rounds++; wait(false); say.textContent = 'Sent back with your notes.'; at(1); timer = setTimeout(function () { go(2, true); }, 1300); });
    function size() { line.style.setProperty('--lh', li[4].offsetTop - li[0].offsetTop + 'px'); }
    if ('ResizeObserver' in w) new ResizeObserver(size).observe(b); size();
    if (!reduce) near(b, function () { if (!touched) { run.hidden = true; go(0); } }, '-25% 0px');
  });

  /* ---------- Departures board ---------- */
  F.each('[data-board-dep]', function (b) {
    var rows = $$('li', b), say = F.sayer($('[data-say]', b)), CH = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', wide = w.matchMedia('(min-width:769px)').matches;
    function spin(row, delay) {
      if (reduce) return;
      $$('.dp-g i', row).forEach(function (c, i) {
        var end = c.getAttribute('data-c'), n = 3 + Math.random() * 7 | 0; clearInterval(c.t); c.classList.add('f');
        setTimeout(function () { clearInterval(c.t); c.t = setInterval(function () { if (n-- > 0) c.textContent = CH[Math.random() * 26 | 0]; else { clearInterval(c.t); c.textContent = end; c.classList.remove('f'); } }, 55); }, delay + i * 14);
      });
    }
    if (wide) $$('.dp-t', b).forEach(function (t) {
      var n = +t.getAttribute('data-n'), s = t.textContent; if (!n) return;
      t.textContent = ''; t.appendChild(el('span', 'sr-only', s)); var g = el('span', 'dp-g'); g.setAttribute('aria-hidden', 'true');
      for (var i = 0; i < Math.max(n, s.length); i++) { var c = el('i', '', s[i] || ''); c.setAttribute('data-c', s[i] || ''); g.appendChild(c); } t.appendChild(g);
    });
    near(b, function () { rows.forEach(function (r, i) { spin(r, i * 130); }); }, '-12% 0px');
    $$('[data-dp]', b).forEach(function (f) { f.addEventListener('click', function () {
      var k = f.getAttribute('data-dp'), n = 0; $$('[data-dp]', b).forEach(function (x) { x.setAttribute('aria-pressed', String(x === f)); });
      rows.forEach(function (r) { var show = k === 'All' || r.getAttribute('data-team') === k; r.hidden = !show; if (show) spin(r, n++ * 110); }); say(n + (n === 1 ? ' role' : ' roles') + ' shown.');
    }); });
    $$('a', b).forEach(function (a) { a.addEventListener('click', function () { var m = $('#c-msg'); if (m && !m.value) m.value = (b.classList.contains('dp-roles') ? 'I would like to talk about the role: ' : 'I have a question about: ') + a.getAttribute('data-ask') + '.'; }); });
  });

  /* ---------- Gravity picker: each tag is a capsule, two points held apart ---------- */
  F.each('[data-gravity]', function (g) {
    var box = $('.gv-s', g), tags = $$('.gv-t', g), say = $('[data-gv-say]', g), go = $('[data-gv-go]', g), shake = $('[data-gv-shake]', g), B = [], W = 0, H = 0, still = 0, held = null, kick = null;
    function tell() {
      var on = tags.filter(function (t) { return t.getAttribute('aria-pressed') === 'true'; }), k = {}; on.forEach(function (t) { k[t.getAttribute('data-d')] = 1; });
      var ds = Object.keys(k), build = k.development || k.technology, pod = !on.length ? '' : ds.length > 2 || (k.strategy && ds.length > 1) ? 'Custom' : build ? 'Digital' : k.strategy ? 'Strategy' : 'Creative';
      var list = on.map(function (t) { return t.textContent; }).join(', '); say.textContent = '';
      if (!on.length) { say.textContent = 'Nothing picked yet.'; return; }
      say.append(el('b', '', 'Closest fit: ' + pod + ' pod'), d.createTextNode(list)); go.dataset.v = 'We need help with: ' + list + '. Closest fit: ' + pod + ' pod.';
    }
    go.addEventListener('click', function () { if (go.dataset.v && $('[aria-pressed=true]', g)) keep('qc-brief', go.dataset.v); });
    tags.forEach(function (t) { t.addEventListener('click', function () { if (t.moved) { t.moved = false; return; } t.setAttribute('aria-pressed', String(t.getAttribute('aria-pressed') !== 'true')); tell(); }); });
    if (reduce) { shake.hidden = true; return; }
    function start() {
      W = box.clientWidth; H = box.clientHeight;
      var sz = tags.map(function (t) { return [t.offsetWidth, t.offsetHeight]; }); box.style.height = H + 'px'; box.classList.add('live');
      B = tags.map(function (t, i) { var L = sz[i][0] - sz[i][1], r = sz[i][1] / 2, x = r + Math.random() * Math.max(1, W - sz[i][0]), y = -40 - i * 62, a = (Math.random() - .5) * 1.1; return { t: t, L: L, r: r, w: sz[i][0], a: [x, y, x, y], c: [x + L * Math.cos(a), y + L * Math.sin(a), x + L * Math.cos(a), y + L * Math.sin(a)] }; });
      kick = loop(box, step); kick();
    }
    function hit(p, q) {   /* closest points of two segments, then push apart */
      var ux = p.c[0] - p.a[0], uy = p.c[1] - p.a[1], vx = q.c[0] - q.a[0], vy = q.c[1] - q.a[1], wx = p.a[0] - q.a[0], wy = p.a[1] - q.a[1], R = p.r + q.r;
      if (Math.abs(wx + (ux - vx) / 2) > (p.w + q.w) / 2 || Math.abs(wy + (uy - vy) / 2) > (p.w + q.w) / 2) return;
      var A = ux * ux + uy * uy || 1, b = ux * vx + uy * vy, C = vx * vx + vy * vy || 1, D = ux * wx + uy * wy, E = vx * wx + vy * wy, K = A * C - b * b, cl = function (n) { return n < 0 ? 0 : n > 1 ? 1 : n; };
      var s = K > 1 ? cl((b * E - C * D) / K) : .5, t = cl((b * s + E) / C); s = cl((b * t - D) / A);
      var dx = wx + ux * s - vx * t, dy = wy + uy * s - vy * t, l = Math.sqrt(dx * dx + dy * dy); if (l >= R) return; if (l < .01) { dx = 0; dy = -1; l = 1; }
      var push = (R - l) * .45, nx = dx / l, ny = dy / l; move(p, s, nx * push, ny * push); move(q, t, -nx * push, -ny * push);
    }
    function move(p, s, x, y) { var k = 1 / ((1 - s) * (1 - s) + s * s); p.a[0] += x * (1 - s) * k; p.a[1] += y * (1 - s) * k; p.c[0] += x * s * k; p.c[1] += y * s * k; }
    function step() {
      var most = 0, i, j, k;
      B.forEach(function (p) { [p.a, p.c].forEach(function (e) { var x = (e[0] - e[2]) * .985, y = (e[1] - e[3]) * .985; x = Math.max(-34, Math.min(34, x)); y = Math.max(-34, Math.min(34, y)); most = Math.max(most, Math.abs(x) + Math.abs(y)); e[2] = e[0]; e[3] = e[1]; e[0] += x; e[1] += y + .55; }); });
      for (k = 0; k < 8; k++) {
        if (held) { var h = held.p, s = held.s; move(h, s, (held.x - (h.a[0] + (h.c[0] - h.a[0]) * s)) * .35, (held.y - (h.a[1] + (h.c[1] - h.a[1]) * s)) * .35); }
        for (i = 0; i < B.length; i++) for (j = i + 1; j < B.length; j++) hit(B[i], B[j]);
        B.forEach(function (p) {
          var x = p.c[0] - p.a[0], y = p.c[1] - p.a[1], l = Math.sqrt(x * x + y * y) || 1, f = (l - p.L) / l / 2; p.a[0] += x * f; p.a[1] += y * f; p.c[0] -= x * f; p.c[1] -= y * f;
          [p.a, p.c].forEach(function (e) { if (e[0] < p.r) e[0] = p.r; if (e[0] > W - p.r) e[0] = W - p.r; if (e[1] > H - p.r) { e[1] = H - p.r; e[2] += (e[0] - e[2]) * .12; } });
        });
      }
      B.forEach(function (p) {
        var a = Math.atan2(p.c[1] - p.a[1], p.c[0] - p.a[0]), mx = (p.a[0] + p.c[0]) / 2, my = (p.a[1] + p.c[1]) / 2; if (a > Math.PI / 2) a -= Math.PI; else if (a < -Math.PI / 2) a += Math.PI;   /* labels never hang upside down */
        p.t.style.transform = 'translate(' + (mx - p.w / 2).toFixed(1) + 'px,' + (my - p.r).toFixed(1) + 'px) rotate(' + a.toFixed(3) + 'rad)';
      });
      still = most < .75 && !held ? still + 1 : 0; return still < 45;
    }
    function wake() { still = 0; if (kick) kick(); }
    tags.forEach(function (t, i) {
      t.addEventListener('pointerdown', function (e) { var p = B[i]; if (!p) return; var r = box.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, ux = p.c[0] - p.a[0], uy = p.c[1] - p.a[1], s = ((x - p.a[0]) * ux + (y - p.a[1]) * uy) / (ux * ux + uy * uy || 1); held = { p: p, s: Math.max(0, Math.min(1, s)), x: x, y: y, x0: e.clientX, y0: e.clientY }; t.moved = false; t.setPointerCapture(e.pointerId); t.classList.add('held'); wake(); });
      t.addEventListener('pointermove', function (e) { if (!held || held.p !== B[i]) return; var r = box.getBoundingClientRect(); held.x = e.clientX - r.left; held.y = Math.max(0, e.clientY - r.top); if (Math.abs(e.clientX - held.x0) + Math.abs(e.clientY - held.y0) > 7) t.moved = true; });
      ['pointerup', 'pointercancel'].forEach(function (n) { t.addEventListener(n, function () { held = null; t.classList.remove('held'); wake(); setTimeout(function () { t.moved = false; }, 60); }); });
    });
    shake.addEventListener('click', function () { B.forEach(function (p) { var x = (Math.random() - .5) * 34, y = 14 + Math.random() * 16; p.a[2] = p.a[0] - x; p.c[2] = p.c[0] - x; p.a[3] = p.a[1] + y; p.c[3] = p.c[1] + y * Math.random(); }); wake(); });
    if ('ResizeObserver' in w) new ResizeObserver(function () { if (B.length && Math.abs(box.clientWidth - W) > 4) { W = box.clientWidth; wake(); } }).observe(box);
    near(box, function () { (d.fonts && d.fonts.ready ? d.fonts.ready : Promise.resolve()).then(start); }, '-10% 0px');
  });

  /* ---------- Bent reel ---------- */
  F.each('[data-reel]', function (v) {
    if (reduce || !w.matchMedia('(min-width:769px)').matches) return;
    var ul = $('ul', v), real = $$('li', v), n = real.length, li = real.slice(), nav = v.nextElementSibling, cap = $('[data-rr-now]', nav), pos = 0, to = 0, drag = null, front = -1, moved = false;
    while (li.length < 11) real.forEach(function (x) { var c = x.cloneNode(true); c.setAttribute('aria-hidden', 'true'); $('a', c).tabIndex = -1; ul.appendChild(c); li.push(c); });
    var N = li.length, stepA = 360 / N, cw = Math.max(240, Math.min(320, w.innerWidth * .2)), R = Math.round((cw + 26) / 2 / Math.tan(Math.PI / N)); v.style.setProperty('--cw', cw + 'px'); v.style.setProperty('--r', Math.round(R * .82) + 'px'); v.classList.add('live'); nav.hidden = false;
    function draw() {
      if (!drag) pos += (to - pos) * .09;
      li.forEach(function (x, i) { var a = ((i - pos) * stepA % 360 + 540) % 360 - 180, hide = Math.abs(a) > 78; x.style.visibility = hide ? 'hidden' : ''; if (!hide) x.style.transform = 'rotateY(' + (-a).toFixed(2) + 'deg) translateZ(' + -R + 'px)'; });
      var f = ((Math.round(pos) % n) + n) % n; if (f !== front) { front = f; cap.textContent = $('b', real[f]).textContent; }
      return !!drag || Math.abs(to - pos) > .002;
    }
    var kick = loop(v, draw);
    $$('[data-rr]', nav).forEach(function (b) { b.addEventListener('click', function () { to = Math.round(to) + +b.getAttribute('data-rr'); kick(); }); });
    real.forEach(function (x, i) { $('a', x).addEventListener('focus', function () { if (drag) return; to = pos + (((i - pos) % n + n * 1.5) % n - n / 2); to = Math.round(to); v.scrollLeft = 0; kick(); }); });
    v.addEventListener('pointerdown', function (e) { if (e.button) return; drag = [e.clientX, pos, e.clientX, performance.now(), 0]; moved = false; });
    w.addEventListener('pointermove', function (e) { if (!drag) return; var dx = e.clientX - drag[0]; if (Math.abs(dx) > 6 && !moved) { moved = true; v.classList.add('drag'); } var t = performance.now(); drag[4] = (e.clientX - drag[2]) / Math.max(8, t - drag[3]); drag[2] = e.clientX; drag[3] = t; pos = to = drag[1] - dx / cw; kick(); });
    ['pointerup', 'pointercancel'].forEach(function (k) { w.addEventListener(k, function () { if (!drag) return; to = Math.round(pos - drag[4] * 1.1); drag = null; v.classList.remove('drag'); kick(); }); });
    v.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } }, true);
  });

  /* ---------- Dots to photo ---------- */
  F.each('[data-dz]', function (b) {
    var im = $('img', b); if (!im || reduce) return;
    near(b, function () {
      im.loading = 'eager'; (im.decode ? im.decode() : Promise.resolve()).then(init, function () {});
      function init() {
        var cv = el('canvas'), cx = cv.getContext('2d'), W = b.clientWidth, H = b.clientHeight, S = 9, nx = Math.ceil(W / S), ny = Math.ceil(H / S), dpr = Math.min(1.5, w.devicePixelRatio || 1), lum = [], r = new Float32Array(nx * ny), q = el('canvas'), qx = q.getContext('2d'), mx = -999, my = -999, sweep = -1, done = false;
        q.width = nx; q.height = ny; var k = Math.max(nx / im.naturalWidth, ny / im.naturalHeight), iw = im.naturalWidth * k, ih = im.naturalHeight * k; qx.drawImage(im, (nx - iw) / 2, (ny - ih) / 2, iw, ih);
        var px = qx.getImageData(0, 0, nx, ny).data; for (var i = 0; i < nx * ny; i++) lum.push((px[i * 4] * .3 + px[i * 4 + 1] * .59 + px[i * 4 + 2] * .11) / 255);
        b.classList.add('dz-w'); cv.width = W * dpr; cv.height = H * dpr; b.appendChild(cv); cx.scale(dpr, dpr);
        var hues = []; for (i = 0; i < 24; i++) hues.push(spec(i / 23));
        function draw() {
          var live = false; cx.clearRect(0, 0, W, H); if (sweep >= 0) sweep += 1.1;
          for (var y = 0, i = 0; y < ny; y++) for (var x = 0; x < nx; x++, i++) {
            var dx = x * S - mx, dy = y * S - my, dd = dx * dx + dy * dy, goal = done || (sweep >= 0 && x + y * .5 < sweep) ? 1 : dd < 24000 ? 1 : 0;
            if (r[i] !== goal) { r[i] += (goal - r[i]) * (goal ? .2 : .035); if (Math.abs(goal - r[i]) < .01) r[i] = goal; else live = true; }
            if (r[i] === 1) continue; var a = 1 - r[i];
            cx.fillStyle = '#080B12'; cx.globalAlpha = Math.min(1, a * 1.6); cx.fillRect(x * S, y * S, S + .5, S + .5);
            cx.fillStyle = hues[((x / nx + y / ny) * 11.9) | 0]; cx.globalAlpha = a; var z = (.12 + Math.sqrt(lum[i]) * .62) * S * a; cx.fillRect(x * S + (S - z) / 2, y * S + (S - z) / 2, z, z);
          }
          cx.globalAlpha = 1; if (sweep > nx + ny) { done = true; sweep = -1; } return live || sweep >= 0;
        }
        var kick = loop(b, draw); kick();
        b.addEventListener('pointermove', function (e) { var R = b.getBoundingClientRect(); mx = e.clientX - R.left; my = e.clientY - R.top; kick(); });
        b.addEventListener('pointerleave', function () { mx = my = -999; kick(); });
        near(b, function () { setTimeout(function () { sweep = 0; kick(); }, 1400); }, '-30% 0px');   /* the photo always resolves on its own */
        b.addEventListener('click', function () { if (done) { done = false; r.fill(0); } else sweep = 0; kick(); });
      }
    });
  });

  /* ---------- 404 made of dots ---------- */
  F.each('[data-nf]', function (s) {
    if (reduce) return; var cv = $('canvas', s), cx = cv.getContext('2d'), P = [], W, H, dpr, mx = -999, my = -999;
    function build() {
      W = s.clientWidth; H = s.clientHeight; dpr = Math.min(1.75, w.devicePixelRatio || 1); cv.width = W * dpr; cv.height = H * dpr;
      var q = el('canvas'), x = q.getContext('2d'), fs = Math.min(W * .46, H * .56), pts = [], gap = Math.max(5, fs / 62); q.width = W; q.height = H; x.font = '900 ' + fs + 'px Urbanist,sans-serif'; x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText('404', W / 2, H * .36);
      var px = x.getImageData(0, 0, W, H).data; for (var b = 0; b < H; b += gap) for (var a = 0; a < W; a += gap) if (px[((b | 0) * W + (a | 0)) * 4 + 3] > 120) pts.push([a, b]);
      P = pts.map(function (p, i) { var o = P[i]; return { x: o ? o.x : Math.random() * W, y: o ? o.y : Math.random() * H, vx: 0, vy: 0, hx: p[0], hy: p[1], c: spec((p[0] - W / 2 + fs * .85) / (fs * 1.7)), s: gap * (.45 + Math.random() * .25) }; });
    }
    (d.fonts && d.fonts.load ? d.fonts.load('900 40px Urbanist') : Promise.resolve()).then(function () {
      s.classList.add('on'); build(); w.addEventListener('resize', function () { build(); kick(); });
      var kick = loop(s, function (now) { cx.setTransform(dpr, 0, 0, dpr, 0, 0); cx.clearRect(0, 0, W, H); P.forEach(function (p, i) { var dx = p.x - mx, dy = p.y - my, l = dx * dx + dy * dy; if (l < 14400) { l = Math.sqrt(l) || 1; var f = (120 - l) / 120 * 2.6; p.vx += dx / l * f; p.vy += dy / l * f; } p.vx = (p.vx + (p.hx + Math.sin(now / 1400 + i) * 1.4 - p.x) * .022) * .88; p.vy = (p.vy + (p.hy + Math.cos(now / 1600 + i) * 1.4 - p.y) * .022) * .88; p.x += p.vx; p.y += p.vy; cx.fillStyle = p.c; cx.fillRect(p.x, p.y, p.s, p.s); }); return true; }); kick();
      s.addEventListener('pointermove', function (e) { var r = cv.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; });
      s.addEventListener('pointerleave', function () { mx = my = -999; });
      s.addEventListener('pointerdown', function (e) { if (e.target.closest('a')) return; var r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top; P.forEach(function (p) { var dx = p.x - x, dy = p.y - y, l = Math.sqrt(dx * dx + dy * dy) || 1, f = 2600 / (l + 60); p.vx += dx / l * f; p.vy += dy / l * f; }); });
    });
  });

  /* ---------- Copy a quote from an article or policy ---------- */
  F.each('.prose', function (p) {
    if (!navigator.clipboard) return; var b = null;
    function off() { if (b) { b.remove(); b = null; } }
    d.addEventListener('selectionchange', function () {
      var s = d.getSelection(), t = s.toString().trim(); if (t.length < 12 || !p.contains(s.anchorNode) || !p.contains(s.focusNode)) { off(); return; }
      var r = s.getRangeAt(0).getBoundingClientRect(); if (!b) { b = el('button', 'qp', 'Copy quote with link'); b.type = 'button'; b.addEventListener('pointerdown', function (e) { e.preventDefault(); }); b.addEventListener('click', function () { navigator.clipboard.writeText('“' + b.q + '” ' + location.href.split('#')[0]).then(function () { if (b) { b.textContent = 'Copied'; burst(b); setTimeout(off, 1100); } }, off); }); d.body.appendChild(b); }
      b.q = t; b.textContent = 'Copy quote with link'; b.style.left = Math.max(10, Math.min(w.innerWidth - 200, r.left + r.width / 2 - 90)) + 'px'; b.style.top = (r.top > 140 ? r.top - 54 : r.bottom + 10) + 'px';
    });
    w.addEventListener('scroll', off, { passive: true });
  });
})();
