# Fifth feature set: capability labs, photo sphere, morphing group bento, and hooks for site-wide effects in studio.js.
# Executed in build.py's namespace after motion.py. Ideas studied: React Bits (Rewrite Diff, Circular Text, Flowing Menu, Topography,
# Infinite Menu, Focus Lens, Click Spark), Watermelon UI (Scroll Island, Labeled Progress Indicator, Browser), MotionSites (Photo Globe,
# Bento Morph Studio), 21st.dev (Receipt Printer), Kokonut UI (Topo background), getlayers.ai (Blueprint Tabs). All code written for this site.

def _lab(title, lede, inner, note):
    return f'''<section class="sec s-cream same lab" id="lab" aria-labelledby="lab-h"><div class="wrap">{fx_head("Try it", title, lede, "lab-h")}
    <div class="lab-b rv">{inner}<p class="footnote">{note}</p></div></div></section>'''

def _lab_creative():
    H = [('We', None), (' leverage best-in-class synergies to', 'design, write and ship'), ('your brand', None), ('journey', 'every week'), (', for', None), ('key stakeholders across all touchpoints.', 'the people who buy from you.')]
    t = ''
    for a, b in H:
        t += e(a) + ' ' if b is None and a not in ('.',) else (a if b is None else f'<span class="df" data-df><button type="button" class="df-o" aria-label="Keep: {e(a.strip())}">{e(a.strip())}</button> <button type="button" class="df-n" aria-label="Accept: {e(b)}">{e(b)}</button></span> ')
    t = t.replace('</span> , for', '</span>, for').replace('</span> .', '</span>.')
    return _lab('Edit the copy<br>with us.', 'We suggest, you decide. Tap the new wording to accept it, or the old wording to keep it.',
        f'<div data-diff><p class="df-t">{t}</p><div class="lab-f"><p role="status" data-df-say>3 suggestions to review.</p><div><button type="button" class="btn btn-ghost" data-df-reset>Start again</button><button type="button" class="btn btn-gold" data-df-all>Accept all</button></div></div></div>', 'A sample sentence, not client copy.')

def _lab_development():
    b = ''.join(f'<button type="button" data-w="{w}">{n}</button>' for n, w in (('Phone', 340), ('Tablet', 680), ('Desktop', 1200)))
    cards = ''.join(f'<li><i>{ICONS[ic]}</i><b>{t}</b><span></span><span></span></li>' for ic, t in (('chip', 'Fast'), ('eye', 'Clear'), ('people', 'Usable')))
    return _lab('One page,<br>every width.', 'Pick a width, or drag the edge on a larger screen. The same page rearranges itself each time.',
        f'''<div data-resize><div class="rz-c"><div class="lab-seg" role="group" aria-label="Preview width">{b}</div><output data-rz-out></output></div>
        <div class="rz-s"><div class="rz-w"><div class="rz-bar" aria-hidden="true"><i></i><i></i><i></i><span>yourcompany.example</span></div><div class="rz-p" aria-hidden="true"><div class="rz-n"><b>Yourco</b><span>Work</span><span>Pricing</span><span>Contact</span><em></em></div><div class="rz-h"><div><p>Built once.<br>Right everywhere.</p><u>Get started</u></div>{img("lab", "", sizes="400px")}</div><ul>{cards}</ul></div>
        <input class="rz-r" type="range" min="320" max="1200" step="10" value="1200" aria-label="Preview width in pixels"></div></div></div>''', 'A sample page, not a client project.')

_BOX = [(300,112,48,18,98,1),(299,133,49,17,96,1),(297,172,51,15,94,1),(296,193,51,16,91,1),(301,242,47,16,90,1),(304,265,43,15,88,1),(390,115,44,16,93,1),(388,152,47,16,97,1),(387,172,48,15,62,1),(387,192,49,15,95,1),(387,216,48,16,92,1),(387,242,49,16,90,1),(386,263,49,15,94,1),(300,226,48,16,55,1),(221,170,15,47,86,1),(237,128,15,45,84,1),(564,320,37,29,78,1),(300,326,34,14,74,1),(228,258,20,22,48,1),(472,152,20,20,58,1),
        (128,195,16,29,41,0),(640,170,36,24,33,0),(56,497,30,30,27,0),(6,112,62,14,37,0),(120,470,66,58,45,0),(546,480,40,34,52,0),(98,196,14,28,66,0)]

def _lab_technology():
    s = ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" data-c="{c}" data-t="{t}"/>' for x, y, w, h, c, t in _BOX)
    return _lab('How sure is<br>sure enough?', 'Every vision model needs a threshold. Move it and see the trade between missed vehicles and false alarms.',
        f'''<div data-threshold><div class="th-p">{img("vision-aerial", "Aerial view of a freight yard with parked trucks", sizes="(max-width:1024px) 100vw, 900px")}<svg viewBox="0 0 720 540" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg></div>
        <div class="th-s"><label for="th-r">Confidence needed <output for="th-r"></output></label><input id="th-r" type="range" min="20" max="99" value="25"><dl><div><dt>Found</dt><dd data-th="hit"></dd></div><div><dt>Missed</dt><dd data-th="miss"></dd></div><div><dt>False alarms</dt><dd data-th="bad"></dd></div></dl><p role="status" data-th-say></p></div></div>''', 'Boxes placed by hand to explain the idea, not live model output.')

def _lab_strategy():
    qs = [('own', 'Does it make you different?'), ('risk', 'Would losing it hurt customers?'), ('often', 'Do you need it every month?')]
    q = ''.join(f'<div class="bb3-q" role="group" aria-labelledby="q-{k}"><p id="q-{k}">{t}</p><div class="lab-seg"><button type="button" data-k="{k}" data-v="1" aria-pressed="false">Yes</button><button type="button" data-k="{k}" data-v="0" aria-pressed="false">No</button></div></div>' for k, t in qs)
    return _lab('Own it, buy it<br>or rent it?', 'Think of one thing your team runs today, then answer three questions. This is the rule we use ourselves.',
        f'<div class="bb3" data-own><div>{q}</div><div class="bb3-r" role="status"><p class="bb3-v" data-own-v>Three answers to go.</p><p data-own-w>The recommendation appears here.</p></div></div>', 'A starting point for a conversation, not advice on your specific case.')

def cap_lab(slug):
    return {'creative': _lab_creative, 'development': _lab_development, 'technology': _lab_technology, 'strategy': _lab_strategy}[slug]()


def square(name):
    return f'<img src="/assets/img/{name}-sq.webp" width="256" height="256" alt="" loading="lazy" decoding="async">'

def sphere_block(surface='s-void', label='Explore', title='The whole group,<br>in one place.', lede='Spin it, then open whatever faces you.'):
    it = [(f'/industries/{x["slug"]}/', x['name'], x['img']) for x in INDUSTRIES] + [(f'/capabilities/{x["slug"]}/', x['name'], x['img']) for x in CAPABILITIES] \
       + [(f'/solutions/{x["slug"]}/', x['name'], x['img']) for x in SOLUTIONS] + [(b['url'], b['full'], b['img']) for b in BUSINESSES] + [(f'/insights/{x["slug"]}/', x['title'], x['img']) for x in ARTICLES]
    n = len(it); it = [it[(i * 7) % n] for i in range(n)] if n % 7 else it   # neighbours on the ball should not share a photo
    li = ''.join(f'<li><a href="{u}" draggable="false">{square(im)}<span>{e(t)}</span></a></li>' for u, t, im in it)
    return f'''<section class="sec {surface} sph" id="explore" aria-labelledby="sph-h"><div class="wrap sph-g"><div class="rv"><p class="label">{label}</p><h2 class="h2" id="sph-h">{title}</h2><p class="lede">{lede}</p>
      <p class="sph-n" data-sph-now hidden></p><a class="btn btn-gold" data-sph-go hidden href="/company/">Open this {ARROW}</a></div><div class="sph-b" data-sphere><ul>{li}</ul></div></div></section>'''


def morph_block():
    T = [('gc3', 0), ('pixerio', 1), ('qrl', 2), ('cecl', 3)]
    tiles = ''.join(f'<li class="mo-{i}">{img(im, "", sizes="(max-width:900px) 90vw, 50vw")}</li>' for i, im in enumerate([b['img'] for b in BUSINESSES] + ['team-boardroom', 'hero-ops']))
    txt = ''.join(f'<li{" class=on" if i == 0 else ""}><h3 class="h2">{e(b["full"])}</h3><p class="lede">{e(b["desc"])}</p><a class="link-arrow" href="{b["url"]}">Visit {e(b["name"])} {ARROW}</a></li>' for i, b in enumerate(BUSINESSES))
    return f'''<section class="s-void mo" id="group" aria-labelledby="mo-h" data-morph><div class="mo-stage"><div class="wrap mo-g"><div><h2 class="label" id="mo-h">Four businesses</h2><ol>{txt}</ol></div><ul class="mo-t" aria-hidden="true">{tiles}</ul></div></div></section>'''
