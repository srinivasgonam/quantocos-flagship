/* Quantocos — second feature set. Progressive enhancement on top of features.js (window.QF). */
(function () {
  'use strict';
  var F = window.QF, d = document, w = window; if (!F) return;
  var $ = F.$, $$ = F.$$, el = F.el;
  var note = { get: function () { try { return sessionStorage.getItem('qc-brief') || ''; } catch (e) { return ''; } }, set: function (v) { try { sessionStorage.setItem('qc-brief', v); } catch (e) { /* private mode */ } } };

  /* ---------- Brief builder ---------- */
  /* catalogue index → words that ask for it; specific phrases first, because a matched phrase is used up */
  var RULES = [
    [9, /(?:technical )?seo audits?|(?:site|technical|website) audits?/], [21, /(?:automation|workflow|process) (?:audits?|discovery)/],
    [18, /web ?ar\b|augmented reality|ar experiences?/], [17, /ar filters?|(?:instagram|snapchat|face) filters?/], [15, /(?:3d |product )?render(?:s|ings?)?\b/], [16, /3d(?: product)? models?|3d\b/],
    [8, /keyword (?:research|map|maps|plan|list)|keywords?/], [7, /(?:seo |blog |search )?(?:articles?|blog posts?|blogs?)\b/],
    [6, /on.?page(?: seo| optimi[sz]ation)?|optimi[sz]e (?:our |the |my )?(?:web)?(?:site|pages?)/],
    [4, /(?:web(?:site)?|landing page|page) cop(?:y|ywriting)|copywriting/], [10, /landing pages?|web ?pages?|websites?|microsites?/],
    [5, /(?:explainer |product |promo |short |launch )*(?:videos?|animations?)\b/], [1, /carousels?/],
    [2, /social (?:media )?(?:packs?|calendar|campaigns?)|monthly social/], [0, /(?:social|instagram|linkedin|facebook)(?: media)? (?:static )?posts?|posts?\b/], [2, /social media|instagram|linkedin|facebook/],
    [3, /brand (?:guidelines?|guide|book|identity)|style guide|logos?/], [14, /brand (?:strategy|positioning)|(?:re)?position(?:ing)?|rebrand(?:ing)?/],
    [12, /compet\w+(?: (?:research|analysis|landscape|review))?/], [13, /market (?:research|report|study|size|sizing)|customer research/],
    [11, /messag(?:ing|e)(?: framework)?|value proposition|tagline/],
    [22, /complex (?:workflow|automation)s?/], [19, /simple (?:workflow|automation)s?/], [20, /automat\w+|workflows?|integrat\w+|ai agents?|chatbots?/],
    [9, /\bseo\b|search (?:traffic|ranking)s?/]
  ];
  var WORDS = { a: 1, an: 1, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, twelve: 12 };
  /* a count is a number right before the phrase, with at most two plain words between ("4 new SEO articles") */
  var COUNT = /(?:^|[^\w.$€£₹])(\d{1,3}|two|three|four|five|six|seven|eight|nine|ten|twelve) (?:(?!seconds?|secs?|minutes?|mins?|hours?|days?|weeks?|months?|years?|and |or )[a-z]+ ){0,2}$/;
  function read(text) {
    var s = ' ' + text.toLowerCase().replace(/[’']/g, '').replace(/[-–—\/]/g, ' ').replace(/\s+/g, ' ') + ' ', got = {};
    RULES.forEach(function (r) {
      var re = new RegExp('(^|[^a-z0-9])(' + r[1].source + ')', 'g');
      s = s.replace(re, function (all, pre, hit, off, whole) {
        var before = whole.slice(0, off + pre.length), c = COUNT.exec(before), n = c ? (WORDS[c[1]] || +c[1]) : 1, i = r[0];
        if (/\b(?:no|not|without)(?: need| an?| any)? $/.test(before)) return pre + '|';
        if (i === 0 && (!c || n >= 12)) { i = 2; n = c ? Math.ceil(n / 12) : 1; }
        n = Math.max(1, Math.min(30, n));
        got[i] = got[i] ? (c ? { n: Math.max(got[i].n, n), why: hit } : got[i]) : { n: n, why: hit };
        return pre + '|';
      });
    });
    if (got[9] && got[9].why === 'seo' && (got[7] || got[6] || got[8])) delete got[9];
    return got;
  }
  F.each('[data-brief]', function (b) {
    if (!$('[data-bb-edit]', b)) return;
    var box = $('textarea', b), res = $('.bb-res', b), empty = $('.bb-empty', b), list = $('.bb-list', b), say = F.sayer($('[data-say]', b)), got = {};
    var edit = $('[data-bb-edit]', b), base = edit.getAttribute('href');
    var cat = $$('[data-catalogue] li', b).map(function (x) { return { n: x.textContent, cr: +x.getAttribute('data-cr'), t: x.getAttribute('data-track'), s: x.getAttribute('data-scoped') === '1' }; });
    var keys = function () { return Object.keys(got).map(Number).sort(function (x, y) { return x - y; }); };
    function tell(t, p) { res.hidden = true; empty.hidden = false; $('.h3', empty).textContent = t; $('p:last-child', empty).textContent = p; say(t + ' ' + p); }
    function show(still) {
      var ks = keys(), total = 0, scoped = {};
      if (!ks.length) { tell('Nothing matched yet.', 'Name the thing you need, such as a landing page, articles, a video or an audit. For anything else, book a call and describe it there.'); return; }
      empty.hidden = true; res.hidden = false; list.textContent = ''; list.classList.toggle('still', !!still);
      ks.forEach(function (k) {
        var c = cat[k], g = got[k], li = el('li'), name = el('span', '', (g.n > 1 ? g.n + ' × ' : '') + c.n), x = el('button');
        total += g.n * c.cr; if (c.s) scoped[c.t] = 1;
        name.appendChild(el('small', '', 'From “' + g.why + '” · ' + c.t));
        x.type = 'button'; x.setAttribute('aria-label', 'Remove ' + c.n);
        x.innerHTML = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="m3 3 10 10M13 3 3 13"/></svg>';
        x.addEventListener('click', function () { var at = keys().indexOf(k); delete got[k]; show(true); var bs = $$('button', list); (bs[Math.min(at, bs.length - 1)] || box).focus(); });
        li.append(name, el('b', '', F.fmt(g.n * c.cr)), x); list.appendChild(li);
      });
      F.odo($('[data-odo=bb]', b), F.fmt(total)); $('[data-bb-money]', b).textContent = F.usd(total) + ' at $25 a credit';
      var fit = F.POOLS.filter(function (p) { return p[0] >= total; })[0], sc = Object.keys(scoped);
      $('.bb-fit', b).textContent = (sc.length ? sc.join(' and ') + ' work is priced in writing, so treat this as a guide. ' : '') +
        (fit ? 'Fits inside the ' + fit[1] + ' pool of ' + fit[0] + ' credits, with ' + F.fmt(fit[0] - total) + ' to spare.' : 'Larger than any single published pool. We would scope this with you.');
      edit.setAttribute('href', base + '#e=' + ks.map(function (k) { return k + '.' + got[k].n; }).join('-'));
      say(ks.length + (ks.length === 1 ? ' deliverable, ' : ' deliverables, ') + F.fmt(total) + ' credits. ' + $('.bb-fit', b).textContent);
    }
    function go() { if (!box.value.trim()) { tell('Start with a sentence.', 'Say what you need done, or pick one of the examples.'); box.focus(); return; } got = read(box.value); show(); }
    $('form', b).addEventListener('submit', function (e) { e.preventDefault(); go(); });
    box.addEventListener('keydown', function (e) { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); go(); } });
    $$('[data-fill]', b).forEach(function (c) { c.addEventListener('click', function () { box.value = c.getAttribute('data-fill'); go(); }); });
    $('[data-bb-book]', b).addEventListener('click', function () {
      var ks = keys(); note.set(box.value.trim());
      F.store.set({ q: ks.map(function (k) { return [k, got[k].n]; }), items: ks.map(function (k) { return got[k].n + ' × ' + cat[k].n; }), credits: ks.reduce(function (s, k) { return s + got[k].n * cat[k].cr; }, 0) });
    });
  });
  /* the booking form picks up the words from the brief */
  (function () { var t = d.getElementById('b-out'), v = note.get(); if (t && v && !t.value) t.value = v; })();

  /* ---------- Sample statement ---------- */
  F.each('[data-statement]', function (s) {
    var bar = $('.st-bar', s.parentNode), rows = $$('tbody tr', s), pool = +s.getAttribute('data-pool'), say = F.sayer($('[data-say]', s)), out = function (k) { return $('[data-st=' + k + ']', s); };
    function show(wk, first) {
      var drawn = 0;
      rows.forEach(function (r) { var on = +r.getAttribute('data-week') <= wk; r.classList.toggle('later', !on); if (on) r.removeAttribute('aria-hidden'); else r.setAttribute('aria-hidden', 'true'); if (on) drawn += +r.getAttribute('data-cr'); });
      out('drawn').textContent = F.fmt(drawn); out('left').textContent = F.fmt(pool - drawn); out('value').textContent = F.usd(drawn);
      $('.st-prog i', s).style.setProperty('--p', drawn / pool);
      $('[data-st-week]', s).textContent = wk === 4 ? 'Week 4, month closed' : 'As of week ' + wk;
      $$('[data-w]', bar).forEach(function (b) { b.setAttribute('aria-pressed', String(+b.getAttribute('data-w') === wk)); });
      if (!first) say('Week ' + wk + ': ' + F.fmt(drawn) + ' credits drawn, ' + F.fmt(pool - drawn) + ' remaining.');
    }
    $$('[data-w]', bar).forEach(function (b) { b.addEventListener('click', function () { show(+b.getAttribute('data-w')); }); });
    $('[data-print]', bar).addEventListener('click', function () { d.body.classList.add('print-st'); w.print(); });
    w.addEventListener('afterprint', function () { d.body.classList.remove('print-st'); });
    show(4, true);
  });

  /* ---------- Glossary search ---------- */
  F.each('[data-glossary]', function (g) {
    var q = $('#gl-q', g), out = $('.fq-c', g), t, items = $$('.gl-i', g).map(function (x) { var a = $('dt', x), b = $('dd p', x); return { x: x, a: a, b: b, at: a.textContent, bt: b.textContent, k: $('.gl-k', x), kt: x.getAttribute('data-k') }; });
    function run() {
      var ws = F.split(q.value), n = 0, last = '';
      items.forEach(function (i) {
        var hay = (i.at + ' ' + i.bt).toLowerCase(), on = ws.every(function (v) { return hay.indexOf(v) > -1; });
        i.x.hidden = !on; F.mark(i.a, i.at, on ? ws : []); F.mark(i.b, i.bt, on ? ws : []);
        if (on) { n++; i.k.textContent = i.kt === last ? '' : i.kt; last = i.kt; }
      });
      out.textContent = n + (n === 1 ? ' term' : ' terms'); $('.fq-none', g).hidden = n > 0;
    }
    q.addEventListener('input', function () { clearTimeout(t); t = setTimeout(run, 120); });
    run();
  });

  /* ---------- Inline terms: definition on hover and focus; a tap opens the glossary ---------- */
  (function () {
    var terms = $$('.tm[data-def]'); if (!terms.length) return;
    var tip = el('div', 'tip'), t; tip.id = 'tip'; tip.setAttribute('role', 'tooltip'); d.body.appendChild(tip);
    function hide() { clearTimeout(t); tip.classList.remove('on'); }
    function open(a) {
      tip.textContent = a.getAttribute('data-def');
      var r = a.getBoundingClientRect(), x = Math.max(16, Math.min(d.documentElement.clientWidth - tip.offsetWidth - 16, r.left + r.width / 2 - tip.offsetWidth / 2)), y = r.top - tip.offsetHeight - 10;
      if (y < 80) y = r.bottom + 10;
      tip.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)'; tip.classList.add('on');
    }
    terms.forEach(function (a) {
      a.setAttribute('aria-describedby', 'tip');
      a.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { clearTimeout(t); t = setTimeout(function () { open(a); }, 120); } });
      a.addEventListener('pointerleave', hide); a.addEventListener('focus', function () { open(a); }); a.addEventListener('blur', hide);
    });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape') hide(); });
    w.addEventListener('scroll', hide, { passive: true });
  })();

  /* ---------- Section rail ---------- */
  F.each('[data-srail]', function (n) {
    if (!('IntersectionObserver' in w)) return;
    var links = $$('a', n), secs = links.map(function (a) { var x = d.getElementById(a.getAttribute('href').slice(1)); return x && (x.id === 'main' ? $('.hero', x) : x.closest('section')); });
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (x) {
        if (!x.isIntersecting) return;
        var i = secs.indexOf(x.target);
        links.forEach(function (a, k) { a.classList.toggle('on', k === i); if (k === i) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current'); });
      });
    }, { rootMargin: '-48% 0px -50% 0px' });
    secs.forEach(function (s) { if (s) io.observe(s); });
    var seen = null; function past() { var p = w.scrollY > F.V.h * 0.9; if (p !== seen) { seen = p; n.classList.toggle('show', p); } }
    w.addEventListener('scroll', past, { passive: true }); past();
  });
})();
