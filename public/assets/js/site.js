/* Quantocos — progressive enhancement only. Content works with JS off. */
(function () {
  'use strict';
  var d = document, root = d.documentElement, body = d.body;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;

  /* ---------- Header state ---------- */
  var header = d.querySelector('.site-header');
  /* QS(px, fn): tells fn when the page has scrolled past a point. An invisible marker does the watching,
     so nothing has to be measured while the page moves. */
  window.QS = function (px, fn) {
    if (!('IntersectionObserver' in window)) { var was = null, chk = function () { var p = window.scrollY > px; if (p !== was) { was = p; fn(p); } }; window.addEventListener('scroll', chk, { passive: true }); chk(); return; }
    var m = d.createElement('i'); m.setAttribute('aria-hidden', 'true'); m.style.cssText = 'position:absolute;left:0;top:0;width:1px;height:' + Math.round(px) + 'px;pointer-events:none;visibility:hidden'; body.appendChild(m);
    new IntersectionObserver(function (en) { fn(!en[en.length - 1].isIntersecting); }).observe(m);
  };
  /* true when a 3D canvas would be drawn by the processor and not by a graphics chip */
  window.QSOFT = function (gl) {
    var x = gl.getExtension('WEBGL_debug_renderer_info'), n = String(gl.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
    if (!/swiftshader|llvmpipe|softpipe|software|basic render/i.test(n)) return false;
    x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext(); return true;
  };
  if (header) window.QS(24, function (past) { header.classList.toggle('scrolled', past); });

  /* ---------- Mega menus ---------- */
  var items = [].slice.call(d.querySelectorAll('.nav-item[data-mega]'));
  var openItem = null, closeTimer = null, openTimer = null;

  function setOpen(item, focusFirst) {
    if (openItem && openItem !== item) close(openItem);
    if (!item) return;
    var panel = item.querySelector('.mega');
    var btn = item.querySelector('.nav-trigger');
    panel.hidden = false;
    // next frame for transition
    requestAnimationFrame(function () { item.classList.add('open'); });
    btn.setAttribute('aria-expanded', 'true');
    header.classList.add('menu-open');
    body.classList.add('menu-active');
    openItem = item;
    if (focusFirst) { var f = panel.querySelector('a'); if (f) f.focus(); }
  }
  function close(item, returnFocus) {
    if (!item) return;
    var panel = item.querySelector('.mega');
    var btn = item.querySelector('.nav-trigger');
    item.classList.remove('open');
    btn.setAttribute('aria-expanded', 'false');
    panel.hidden = true;
    if (openItem === item) openItem = null;
    if (!openItem) { header.classList.remove('menu-open'); body.classList.remove('menu-active'); }
    if (returnFocus) btn.focus();
  }

  items.forEach(function (item) {
    var btn = item.querySelector('.nav-trigger');
    var panel = item.querySelector('.mega');
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      if (openItem === item) close(item); else setOpen(item);
    });
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); setOpen(item, true); }
    });
    if (finePointer) {
      item.addEventListener('mouseenter', function () {
        clearTimeout(closeTimer);
        clearTimeout(openTimer);
        openTimer = setTimeout(function () { setOpen(item); }, openItem ? 0 : 90);
      });
      item.addEventListener('mouseleave', function () {
        clearTimeout(openTimer);
        closeTimer = setTimeout(function () { close(item); }, 220);
      });
    }
    panel.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { close(item, true); }
    });
    panel.addEventListener('focusout', function (e) {
      if (e.relatedTarget && !item.contains(e.relatedTarget)) close(item);
    });
  });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && openItem) close(openItem, true); });
  d.addEventListener('click', function (e) { if (openItem && !openItem.contains(e.target)) close(openItem); });

  /* ---------- Mobile drawer ---------- */
  var burger = d.querySelector('.burger');
  var drawer = d.getElementById('drawer');
  if (burger && drawer) {
    burger.addEventListener('click', function () {
      var open = !body.classList.contains('nav-open');
      body.classList.toggle('nav-open', open);
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      drawer.setAttribute('aria-hidden', String(!open));
      if (open) { drawer.removeAttribute('inert'); body.style.overflow = 'hidden'; }
      else { drawer.setAttribute('inert', ''); body.style.overflow = ''; }
    });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && body.classList.contains('nav-open')) { burger.click(); burger.focus(); }
    });
  }

  /* ---------- Capabilities accordion ---------- */
  [].slice.call(d.querySelectorAll('[data-acc]')).forEach(function (acc) {
    var panels = [].slice.call(acc.querySelectorAll('.acc-panel'));
    function activate(p) {
      panels.forEach(function (x) {
        var on = x === p;
        x.classList.toggle('active', on);
        var b = x.querySelector('.acc-btn');
        if (b) b.setAttribute('aria-expanded', String(on));
        var bd = x.querySelector('.acc-body');
        if (bd) { if (on) bd.removeAttribute('inert'); else bd.setAttribute('inert', ''); }
      });
    }
    panels.forEach(function (p) {
      var b = p.querySelector('.acc-btn');
      b.addEventListener('click', function () { activate(p); var l = p.querySelector('.acc-body a'); if (l) setTimeout(function () { l.focus({ preventScroll: true }); }, 350); });
      if (finePointer) p.addEventListener('mouseenter', function () { activate(p); });
    });
    activate(panels.filter(function (p) { return p.classList.contains('active'); })[0] || panels[0]);
  });

  /* ---------- Industries preview ---------- */
  [].slice.call(d.querySelectorAll('[data-ind]')).forEach(function (wrap) {
    var rows = [].slice.call(wrap.querySelectorAll('.ind-row'));
    var imgs = [].slice.call(wrap.querySelectorAll('.ind-preview img'));
    var chips = [].slice.call(wrap.querySelectorAll('.ind-preview .chip'));
    function show(i) {
      rows.forEach(function (r, k) { r.classList.toggle('active', k === i); });
      imgs.forEach(function (im, k) { im.classList.toggle('on', k === i); });
      chips.forEach(function (c, k) { c.classList.toggle('on', k === i); });
    }
    rows.forEach(function (r, i) {
      r.addEventListener('mouseenter', function () { show(i); });
      r.addEventListener('focus', function () { show(i); });
    });
  });

  /* ---------- Tabs ---------- */
  [].slice.call(d.querySelectorAll('[role="tablist"]')).forEach(function (list) {
    var tabs = [].slice.call(list.querySelectorAll('[role="tab"]'));
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', String(on));
        x.tabIndex = on ? 0 : -1;
        var p = d.getElementById(x.getAttribute('aria-controls'));
        if (p) p.hidden = !on;
      });
      if (focus) t.focus();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var k = e.key, n = null;
        if (k === 'ArrowRight') n = tabs[(i + 1) % tabs.length];
        if (k === 'ArrowLeft') n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (k === 'Home') n = tabs[0];
        if (k === 'End') n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); select(n, true); }
      });
    });
  });

  /* ---------- Reveal on scroll ---------- */
  var rv = [].slice.call(d.querySelectorAll('.rv, .vision'));
  if (reduce || !('IntersectionObserver' in window)) {
    rv.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); en.target.dispatchEvent(new CustomEvent('qc:in', { bubbles: true })); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* ---------- Lead form → relay ---------- */
  [].slice.call(d.querySelectorAll('form[data-relay]')).forEach(function (form) {
    var status = form.querySelector('.form-status');
    form.addEventListener('submit', function (e) {
      if (!window.fetch) return;
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = {};
      new FormData(form).forEach(function (v, k) { data[k] = v; });
      if (data.website) return; // honeypot
      status.classList.remove('err');
      status.textContent = 'Sending…';
      fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { if (!r.ok) throw new Error(r.status); status.textContent = 'Thank you. A partner will reply within one business day.'; form.reset(); })
        .catch(function () { status.classList.add('err'); status.textContent = 'We could not send this right now. Please email hello@quantocos.example.'; });
    });
  });
})();

/* ---------- Section nav, share, cookie consent, locale menu ---------- */
(function () {
  'use strict';
  var d = document;

  /* sticky section nav: highlight the section in view */
  [].slice.call(d.querySelectorAll('[data-subnav]')).forEach(function (nav) {
    var links = [].slice.call(nav.querySelectorAll('a[href^="#"]:not(.btn)'));
    var map = links.map(function (a) { return d.getElementById(a.getAttribute('href').slice(1)); });
    if (!('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        var i = map.indexOf(en.target);
        links.forEach(function (a, k) { a.classList.toggle('on', k === i); if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
        if (i > -1 && links[i].scrollIntoView && nav.querySelector('ul').scrollWidth > nav.querySelector('ul').clientWidth) {
          nav.querySelector('ul').scrollLeft = links[i].offsetLeft - 21;
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    map.forEach(function (t) { if (t) io.observe(t); });
  });

  /* copy link */
  [].slice.call(d.querySelectorAll('.copy-link')).forEach(function (b) {
    b.addEventListener('click', function () {
      var url = b.getAttribute('data-url');
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(function () { b.textContent = 'Link copied'; setTimeout(function () { b.textContent = 'Copy link'; }, 2000); });
    });
  });

  /* cookie consent (GDPR): nothing non-essential runs until the visitor opts in */
  var KEY = 'qc-consent', box = d.getElementById('cookie');
  function read() { try { return JSON.parse(localStorage.getItem(KEY)); } catch (e) { return null; } }
  function save(analytics) {
    try { localStorage.setItem(KEY, JSON.stringify({ analytics: !!analytics, ts: new Date().toISOString(), v: 1 })); } catch (e) {}
    close();
  }
  function open(custom) {
    if (!box) return;
    box.hidden = false;
    var opts = box.querySelector('.ck-opts'), saveBtn = box.querySelector('[data-ck="save"]'), customBtn = box.querySelector('[data-ck="custom"]');
    var c = read(); var an = d.getElementById('ck-analytics'); if (an) an.checked = !!(c && c.analytics);
    opts.hidden = !custom; saveBtn.hidden = !custom; customBtn.hidden = !!custom;
  }
  function close() { if (box) box.hidden = true; }
  if (box) {
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-ck]'); if (!b) return;
      var act = b.getAttribute('data-ck');
      if (act === 'accept') save(true);
      else if (act === 'reject') save(false);
      else if (act === 'custom') open(true);
      else if (act === 'save') save(d.getElementById('ck-analytics').checked);
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !box.hidden && read()) close(); });
    if (!read()) open(false);
  }
  [].slice.call(d.querySelectorAll('[data-ck-open]')).forEach(function (b) { b.addEventListener('click', function () { open(true); }); });

  /* locale menu: one open at a time, close on outside click / Esc */
  var menus = [].slice.call(d.querySelectorAll('.locale-menu'));
  menus.forEach(function (m) { m.addEventListener('toggle', function () { if (m.open) menus.forEach(function (o) { if (o !== m) o.open = false; }); }); });
  d.addEventListener('click', function (e) { menus.forEach(function (m) { if (m.open && !m.contains(e.target)) m.open = false; }); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape') menus.forEach(function (m) { if (m.open) { m.open = false; m.querySelector('summary').focus(); } }); });
})();

/* ---------- Motion layer (carried over from the GC³ site) ----------
   Everything here is decoration on top of the finished page. Elements return to their original markup and
   styles when an effect ends, so layout, type and colours are untouched. Skipped under reduced motion. */
(function () {
  'use strict';
  var d = document, body = d.body;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if (!('IntersectionObserver' in window) || !body.animate) return;
  var finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  var EASE = 'cubic-bezier(.2,.7,.1,1)';
  d.documentElement.classList.add('fx');
  function all(sel, el) { return [].slice.call((el || d).querySelectorAll(sel)); }
  /* the element itself (if it matches) plus matching descendants */
  function within(el, sel) { return (el.matches(sel) ? [el] : []).concat(all(sel, el)); }
  function layer(cls, tag) {
    var n = d.createElement(tag || 'span');
    n.className = cls; n.setAttribute('aria-hidden', 'true');
    return n;
  }

  /* ---------- Scroll progress: spectrum hairline above the header ---------- */
  var bar = layer('fx-progress', 'div'), ticking = false;
  body.appendChild(bar);
  function progress() {
    ticking = false;
    var max = d.documentElement.scrollHeight - window.innerHeight;
    bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0) + ')';
  }
  function queue() { if (!ticking) { ticking = true; requestAnimationFrame(progress); } }
  /* where the browser can tie the bar to the scroll by itself (see .fx-progress in site.css), no script runs */
  if (!(window.CSS && CSS.supports('animation-timeline', 'scroll()'))) {
    window.addEventListener('scroll', queue, { passive: true });
    window.addEventListener('resize', queue, { passive: true });
    progress();
  }

  /* ---------- Endless animations rest while their section is off screen ---------- */
  (function () {
    var secs = all('main section, main .marquee, .un, .footer'), off = new Set(secs), ready = false;
    if (!d.getAnimations) return;
    function rest(list) {
      list.forEach(function (a) {
        var f = a.effect, t = f && f.target; if (!t || !a.animationName || f.getTiming().iterations !== Infinity) return;
        var s = t.closest('main section, main .marquee, .un, .footer'); while (s && !off.has(s)) s = s.parentElement && s.parentElement.closest('main section');
        if (s) t.classList.add('fx-rest');
      });
    }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (x.isIntersecting) { off.delete(x.target); within(x.target, '.fx-rest').forEach(function (n) { n.classList.remove('fx-rest'); }); }
        else { off.add(x.target); if (ready) rest(x.target.getAnimations({ subtree: true })); }
      });
    }, { rootMargin: '80px 0px' });
    secs.forEach(function (s) { io.observe(s); });
    window.addEventListener('load', function () { [1500, 5000].forEach(function (ms) { setTimeout(function () { ready = true; rest(d.getAnimations()); }, ms); }); });
  })();

  /* ---------- Section titles rise word by word ---------- */
  function splitTitle(h) {
    var original = [].slice.call(h.childNodes).map(function (n) { return n.cloneNode(true); });
    var height = h.offsetHeight, words = [];
    function restore() { h.replaceChildren.apply(h, original); }
    (function walk(node) {
      [].slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 1) { if (!n.matches('br, svg, img, .pill')) walk(n); return; }
        if (n.nodeType !== 3 || !n.data.trim()) return;
        var frag = d.createDocumentFragment();
        n.data.split(/(\s+)/).forEach(function (part) {
          if (!part) return;
          if (!part.trim()) { frag.appendChild(d.createTextNode(part)); return; }
          var w = d.createElement('span'), i = d.createElement('span');
          w.className = 'fx-w'; i.textContent = part;
          w.appendChild(i); frag.appendChild(w); words.push(i);
        });
        n.replaceWith(frag);
      });
    })(h);
    /* never let the split change how the title wraps */
    if (!words.length || h.offsetHeight !== height) { restore(); return; }
    var last;
    words.forEach(function (w, i) {
      last = w.animate([{ transform: 'translateY(110%)', opacity: 0 }, { transform: 'none', opacity: 1 }],
        { duration: 900, delay: Math.min(i, 14) * 55, easing: EASE, fill: 'backwards' });
    });
    last.onfinish = last.oncancel = restore;
  }

  /* ---------- Lists follow one after another ---------- */
  var LISTS = '.aug-list > li, .toc > li, .faq-list > details, .rrows > .rrow, .checks > li, .next > li, .svc-index > a';
  function stagger(el) {
    all(LISTS, el).forEach(function (item) {
      var i = [].indexOf.call(item.parentElement.children, item);
      item.animate([{ opacity: 0, translate: '0 21px' }, { opacity: 1, translate: '0 0' }],
        { duration: 800, delay: Math.min(i, 11) * 70, easing: EASE, fill: 'backwards' });
    });
  }

  /* ---------- Photos open from the top ---------- */
  var PHOTOS = '.vision > img, .split .media > img, .zmedia > img, .ktile > img, .st-media > img, .ls-media > img, .scen-media > img, .ic-media > img, .gimg > img';
  function wipe(el) {
    all(PHOTOS, el).forEach(function (img) {
      img.animate([{ clipPath: 'inset(0 0 100% 0)', scale: '1.12' }, { clipPath: 'inset(0 0 0 0)', scale: '1' }],
        { duration: 1200, easing: EASE, fill: 'backwards' });
    });
    if (el.matches('.vision')) {
      var scan = layer('fx-scan');
      el.appendChild(scan);
      scan.animate([{ top: '0', opacity: 1 }, { opacity: 1, offset: .8 }, { top: '100%', opacity: 0 }],
        { duration: 1600, easing: 'cubic-bezier(.4,0,.3,1)' }).onfinish = function () { scan.remove(); };
      /* then a few slow passes over the detected operator */
      var box = el.querySelector('.cv-box');
      if (box) box.appendChild(layer('scan fx-scan-loop'));
    }
  }

  /* ---------- Figures count up, bars and charts fill ---------- */
  var NUM = /^([^\d]*)(\d+)(\.\d+)?([^\d]*)$/;
  function count(el) {
    var node = [].slice.call(el.childNodes).filter(function (n) { return n.nodeType === 3 && n.data.trim(); })[0];
    var m = node && node.data.match(NUM), target = m && Number(m[2]);
    if (!target || target < 2) return;
    var full = node.data, t0 = performance.now();
    (function step(now) {
      var p = Math.min(1, Math.max(0, (now - t0) / 1300)), e = 1 - Math.pow(1 - p, 3);
      node.data = p < 1 ? m[1] + Math.round(target * e) + (m[3] || '') + m[4] : full;
      if (p < 1) requestAnimationFrame(step);
    })(t0);
  }
  function figures(el) {
    all('.stat .v, .telemetry .row b, .am-tiles b', el).concat(el.matches('.stat') ? all('.v', el) : [])
      .filter(function (n, i, list) { return list.indexOf(n) === i; }).forEach(count);
    all('.telemetry .bar i', el).forEach(function (b) {
      b.animate([{ transform: 'scaleX(0)', transformOrigin: '0 50%' }, { transform: 'scaleX(1)', transformOrigin: '0 50%' }],
        { duration: 1300, delay: 200, easing: EASE, fill: 'backwards' });
    });
    all('.am-chart i', el).forEach(function (b, i) {
      b.animate([{ transform: 'scaleY(0)', transformOrigin: '50% 100%' }, { transform: 'scaleY(1)', transformOrigin: '50% 100%' }],
        { duration: 900, delay: 150 + i * 45, easing: EASE, fill: 'backwards' });
    });
  }

  /* Once a card has arrived, drop the reveal classes: they override the card's own hover lift and timing. */
  var CARDS = '.pt, .card, .ps, .sb';
  function settle(el) {
    if (!el.matches(CARDS)) return;
    setTimeout(function () { el.classList.remove('rv', 'in', 'd-1', 'd-2', 'd-3', 'd-4'); }, 1500);
  }

  /* ---------- Line icons draw themselves ---------- */
  function drawIcon(svg) {
    all('path, circle, rect, line, polyline', svg).forEach(function (s, i) {
      var len = s.getTotalLength ? s.getTotalLength() : 0;
      if (!len) return;
      s.animate([{ strokeDasharray: len + ' ' + len, strokeDashoffset: len }, { strokeDasharray: len + ' ' + len, strokeDashoffset: 0 }],
        { duration: 1300, delay: 250 + i * 120, easing: 'cubic-bezier(.5,0,.2,1)', fill: 'backwards' });
    });
  }
  /* icons in page heroes are on screen from the start */
  all('.prhero .prico svg, .shero .sring svg').forEach(drawIcon);

  /* ---------- Small section labels decode into place ---------- */
  var GLYPHS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789/+';
  function decode(label) {
    if (label.children.length || label.childNodes.length !== 1 || label.offsetHeight > 26) return;
    var node = label.firstChild, full = node.data, t0 = performance.now();
    label.style.whiteSpace = 'nowrap';
    (function step(now) {
      var p = Math.min(1, Math.max(0, (now - t0) / 750)), n = Math.floor(full.length * p);
      node.data = full.slice(0, n) + full.slice(n).replace(/[^\s·—]/g, function () { return GLYPHS[Math.floor(Math.random() * GLYPHS.length)]; });
      if (p < 1) requestAnimationFrame(step); else label.style.whiteSpace = '';
    })(t0);
  }

  /* ---------- Timelines: the line draws, the points pop ---------- */
  function timeline(el) {
    if (!el.matches('.tl-step, .st')) return;
    el.parentElement.classList.add('fx-drawn');
    all('.node, .st-dot', el).forEach(function (n) {
      n.animate([{ scale: '0' }, { scale: '1.5', offset: .6 }, { scale: '1' }], { duration: 700, delay: 350, easing: EASE, fill: 'backwards' });
    });
  }

  /* ---------- Footer wordmark rises ---------- */
  var markIO = new IntersectionObserver(function (en) {
    en.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('fx-drawn'); markIO.unobserve(x.target); } });
  }, { threshold: .25 });
  all('.f-mark').forEach(function (m) { markIO.observe(m); });

  var played = new WeakSet();
  d.addEventListener('qc:in', function (e) {
    var el = e.target;
    if (played.has(el)) return;   /* once per element, so text effects never read half-finished text */
    played.add(el);
    within(el, 'h2').forEach(splitTitle);
    stagger(el); wipe(el); figures(el); settle(el);
    within(el, '.label').forEach(decode);
    all('.pt-ico svg, .prico svg, .sring svg, .layer svg', el).forEach(drawIcon);
    timeline(el);
  });

  /* ---------- Pointer effects (mouse and trackpad only) ---------- */
  if (finePointer) {
    /* gold light follows the pointer across a card; small cards also lean towards it */
    all('.pt, .card, .ps, .sb, .pod, .kcard, .feat:not(.pod), .tile, .story, .cta-band').forEach(function (c) {
      var spot = layer('fx-spot'), lean = c.matches('.pt-s, .card, .sb');
      c.classList.add('fx-host');
      if (lean) c.classList.add('fx-lean');
      c.appendChild(spot);
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
        spot.style.setProperty('--cx', x + 'px');
        spot.style.setProperty('--cy', y + 'px');
        if (lean) {
          c.style.setProperty('--ry', ((x / r.width - .5) * 5).toFixed(2) + 'deg');
          c.style.setProperty('--rx', ((y / r.height - .5) * -5).toFixed(2) + 'deg');
        }
      }, { passive: true });
      c.addEventListener('pointerleave', function () {
        c.style.removeProperty('--rx'); c.style.removeProperty('--ry');
      });
    });

    /* the dot matrix lights up around the pointer */
    all('.dots').forEach(function (s) {
      var lit = layer('fx-spot-dots');
      s.appendChild(lit);
      s.addEventListener('pointermove', function (e) {
        var r = s.getBoundingClientRect();
        lit.style.setProperty('--cx', (e.clientX - r.left) + 'px');
        lit.style.setProperty('--cy', (e.clientY - r.top) + 'px');
      }, { passive: true });
    });

    /* home hero has depth: the Earth shifts with the pointer and trails the scroll */
    var hero = d.querySelector('.hero'), earth = d.querySelector('.hero-earth');
    if (hero && earth) (function () {
      var mx = 0, my = 0, seen = true, wait = 0, layers = [], tall = 0;
      new IntersectionObserver(function (en) { seen = en[en.length - 1].isIntersecting; tall = en[en.length - 1].boundingClientRect.height; layers = all('.hero-earth', hero); }).observe(hero);
      function later() { if (seen && !wait) wait = requestAnimationFrame(place); }
      function place() {
        wait = 0; var y = Math.min(window.scrollY, tall || 9999);
        if (layers.length < 2) layers = all('.hero-earth', hero);
        var t = (mx * -20).toFixed(1) + 'px ' + (my * -10 + y * .09).toFixed(1) + 'px';
        layers.forEach(function (el) { el.style.translate = t; });
      }
      hero.addEventListener('pointermove', function (e) {
        mx = e.clientX / window.innerWidth - .5; my = e.clientY / window.innerHeight - .5; later();
      }, { passive: true });
      window.addEventListener('scroll', later, { passive: true });
    })();

    /* buttons lean a few pixels towards the pointer */
    all('.btn').forEach(function (b) {
      b.classList.add('fx-mag');
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        b.style.translate = ((e.clientX - r.left - r.width / 2) / r.width * 10).toFixed(1) + 'px ' +
          ((e.clientY - r.top - r.height / 2) / r.height * 8).toFixed(1) + 'px';
      }, { passive: true });
      b.addEventListener('pointerleave', function () { b.style.translate = ''; });
    });
  }

  /* ---------- Marquee: pause / play ---------- */
  all('.marquee').forEach(function (mq) {
    var b = d.createElement('button'), paused = false;
    b.type = 'button'; b.className = 'circle-btn fx-pause';
    b.innerHTML = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path class="fx-pause-on" d="M8 6h3v12H8zM13 6h3v12h-3z"/><path class="fx-pause-off" d="M9 6l9 6-9 6z"/></svg>';
    b.setAttribute('aria-label', 'Pause the moving capabilities list');
    b.addEventListener('click', function () {
      paused = !paused;
      mq.classList.toggle('fx-paused', paused);
      b.setAttribute('aria-label', (paused ? 'Play' : 'Pause') + ' the moving capabilities list');
    });
    mq.appendChild(b);

    /* the strip speeds up with the scroll, then settles */
    var track = mq.querySelector('.mq-track'), run = track && track.getAnimations()[0];
    if (!run) return;
    var lastY = -1, rate = 1, busy = false, seen = false;
    new IntersectionObserver(function (en) { seen = en[en.length - 1].isIntersecting; if (!seen) lastY = -1; }).observe(mq);
    function ease() {
      var y = window.scrollY; if (seen && lastY >= 0) rate = Math.min(6, rate + Math.abs(y - lastY) / 60); lastY = seen ? y : -1;
      rate += (1 - rate) * .06;
      if (rate < 1.02) { rate = 1; busy = false; } else requestAnimationFrame(ease);
      run.playbackRate = rate;
    }
    window.addEventListener('scroll', function () {
      if (seen && !busy) { busy = true; requestAnimationFrame(ease); }
    }, { passive: true });
  });

  /* ---------- Home hero: the Earth turns ----------
     A WebGL layer sits exactly over the photo. It splits the photo into light (soft, stays put) and surface detail
     (clouds, city lights), and carries the detail around the planet's own curve. The horizon and sunrise never move.
     Two overlapping passes hide the loop. Without WebGL2 the photo simply stays as it is. */
  var globe = d.querySelector('img.hero-earth');
  if (globe) (function () {
    var cv = layer('hero-earth fx-globe', 'canvas');
    var gl = cv.getContext('webgl2', { alpha: true, antialias: false, powerPreference: 'low-power', failIfMajorPerformanceCaveat: true });   /* no graphics chip: the photo stays still */
    if (!gl || window.QSOFT(gl)) return;
    var VS = '#version 300 es\nin vec2 p;out vec2 uv;void main(){uv=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}';
    /* C and R: planet centre and radius measured from the photo, in units of its width */
    var FS = '#version 300 es\nprecision highp float;in vec2 uv;out vec4 o;uniform sampler2D t;uniform float s,a,h;' +
      'const vec2 C=vec2(.5013,2.4331);const float R=2.2199;const float E=.035;' +
      'vec3 px(vec2 q){return texture(t,vec2(q.x,q.y/h)).rgb;}' +
      'vec3 soft(vec2 q){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 k=vec2(i%2==0?-.009:.009,i<2?-.009:.009);c+=textureLod(t,vec2(q.x+k.x,(q.y+k.y)/h),5.).rgb;}return c*.25;}' +
      'vec3 detail(vec2 q,float w){float g=w/R,c=cos(g),n=sin(g);vec2 v=q-C;vec2 m=C+vec2(c*v.x-n*v.y,n*v.x+c*v.y);return (px(m)+E)/(soft(m)+E)-1.;}' +
      'void main(){vec2 q=vec2(uv.x,uv.y*h);float d=R-distance(q,C);if(d<=0.){o=vec4(0.);return;}' +
      'float v=.22*(.22+.78*min(1.,sqrt(d/.22)));' +
      'float f1=fract(s),f2=fract(s+.5);float w1=smoothstep(.12,.88,1.-abs(2.*f1-1.)),w2=smoothstep(.12,.88,1.-abs(2.*f2-1.));' +
      'vec3 k=(detail(q,(f1-.5)*v)*w1+detail(q,(f2-.5)*v)*w2)/sqrt(w1*w1+w2*w2);' +
      'vec3 c=clamp((soft(q)+E)*(1.+k)-E,0.,1.);' +
      'float m=smoothstep(.003,.02,d)*a;o=vec4(c*m,m);}';
    function shader(type, src) { var x = gl.createShader(type); gl.shaderSource(x, src); gl.compileShader(x); return x; }
    var pr = gl.createProgram();
    gl.attachShader(pr, shader(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, shader(gl.FRAGMENT_SHADER, FS));
    gl.linkProgram(pr);
    if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) return;
    gl.useProgram(pr);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    var loc = gl.getAttribLocation(pr, 'p');
    gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    var uS = gl.getUniformLocation(pr, 's'), uA = gl.getUniformLocation(pr, 'a');
    var TURN = 22000, raf = 0, last = 0, time = 0, visible = false, ready = false;

    var late = 0;
    function frame(now) {
      /* a device that keeps missing frames gets the still photo back */
      late = Math.max(0, late + (now - last > 42 ? 1 : -.25));
      if (late > 14) { ready = false; cv.style.transition = 'opacity .8s'; cv.style.opacity = 0; setTimeout(function () { cv.remove(); }, 900); return; }
      time += Math.min(50, now - last); last = now;
      gl.uniform1f(uS, time / TURN + .25); gl.uniform1f(uA, Math.min(1, time / 1800));
      gl.drawArrays(gl.TRIANGLES, 0, 3);
      raf = requestAnimationFrame(frame);
    }
    function run() {
      cancelAnimationFrame(raf);
      if (ready && visible && !d.hidden) { last = performance.now(); raf = requestAnimationFrame(frame); }
    }
    function start() {
      var ratio = globe.naturalHeight / globe.naturalWidth;
      cv.width = Math.min(1600, Math.round(globe.offsetWidth * Math.min(window.devicePixelRatio || 1, 1.5)));
      cv.height = Math.round(cv.width * ratio);
      gl.viewport(0, 0, cv.width, cv.height);
      gl.uniform1f(gl.getUniformLocation(pr, 'h'), ratio);
      gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, globe);
      gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.MIRRORED_REPEAT);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
      globe.after(cv);
      cv.style.translate = globe.style.translate;
      /* share the photo's slow drift exactly, so the two never slide apart */
      var twins = globe.getAnimations(), mine = cv.getAnimations();
      Promise.all(twins.concat(mine).map(function (x) { return x.ready; })).then(function () {
        mine.forEach(function (x) {
          twins.forEach(function (y) { if (x.animationName && x.animationName === y.animationName) x.startTime = y.startTime; });
        });
        ready = true; run();
      }).catch(function () { cv.remove(); });
    }
    cv.addEventListener('webglcontextlost', function () { ready = false; run(); cv.remove(); });
    d.addEventListener('visibilitychange', run);
    new IntersectionObserver(function (en) { visible = en[en.length - 1].isIntersecting; run(); }).observe(globe.parentElement);
    globe.decode().then(start).catch(function () {});
  })();

  /* ---------- Home hero: gold dust drifting over the Earth photo ---------- */
  var media = d.querySelector('.hero .hero-media');
  if (media) (function () {
    var cv = layer('fx-dust', 'canvas'), g = cv.getContext('2d');
    if (!g) return;
    media.appendChild(cv);
    var W = 0, H = 0, dots = [], raf = 0, last = 0, visible = false;
    function size() {
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      W = media.clientWidth; H = media.clientHeight;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      var n = Math.round(Math.min(130, W * H / 10000));
      dots = [];
      while (dots.length < n) {
        var z = .25 + Math.random() * .75;
        dots.push({ x: Math.random() * W, y: Math.random() * H, z: z, r: (.5 + Math.random() * 1.1) * z,
          vx: (Math.random() - .5) * .06, vy: (.05 + Math.random() * .16) * z,
          ph: Math.random() * 6.28, tw: .6 + Math.random() * 1.8, glint: Math.random() < .05 });
      }
    }
    var late = 0;
    function frame(now) {
      late = Math.max(0, late + (now - last > 42 ? 1 : -.25)); if (late > 24) return;   /* too slow: the dust settles */
      var k = Math.min(50, now - last) / 16.7, t = now / 1000;
      last = now;
      g.clearRect(0, 0, W, H);
      dots.forEach(function (p) {
        p.x += p.vx * k; p.y += p.vy * k;
        if (p.y > H + 5) { p.y = -5; p.x = Math.random() * W; }
        if (p.x < -5) p.x = W + 5; else if (p.x > W + 5) p.x = -5;
        var tw = .5 + .5 * Math.sin(t * p.tw + p.ph), a = (.1 + .45 * p.z) * (.35 + .65 * tw);
        g.fillStyle = 'rgba(242,213,130,' + a.toFixed(3) + ')';
        g.beginPath(); g.arc(p.x, p.y, p.r, 0, 6.29); g.fill();
        if (p.glint && tw > .82) {
          var s = 3 + 5 * (tw - .82) / .18 * p.z;
          g.strokeStyle = 'rgba(255,236,190,' + (a * .9).toFixed(3) + ')';
          g.lineWidth = .7; g.beginPath();
          g.moveTo(p.x - s, p.y); g.lineTo(p.x + s, p.y); g.moveTo(p.x, p.y - s); g.lineTo(p.x, p.y + s); g.stroke();
        }
      });
      raf = requestAnimationFrame(frame);
    }
    function run() {
      cancelAnimationFrame(raf);
      if (visible && !d.hidden && late <= 24) { last = performance.now(); raf = requestAnimationFrame(frame); }
    }
    size();
    var timer;
    window.addEventListener('resize', function () {
      clearTimeout(timer);
      timer = setTimeout(function () { if (media.clientWidth !== W || Math.abs(media.clientHeight - H) > 80) size(); }, 150);
    });
    d.addEventListener('visibilitychange', run);
    new IntersectionObserver(function (en) { visible = en[en.length - 1].isIntersecting; run(); }).observe(media);
  })();
})();
