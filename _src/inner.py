# Inner-page showcase blocks (exec'd into build.py's namespace, before sections.py).
# All are extra layers: without script, on small screens or with reduced motion the plain layout stays.

def _pic(name, sizes):
    return img(name, '', sizes=sizes, eager=True).replace(' fetchpriority="high"', '')

def _ar(name):
    """Class for the photo's own shape, so its frame never crops it."""
    w, h = IMG_DIMS.get(name, (1280, 720))
    return f'ar-{round(w / h * 100)}'

def _svg(body, vb='0 0 320 190'):
    return f'<svg viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'

def _line(d, n=0, cls=''):
    return f'<path class="dr dr-{n} {cls}" pathLength="1" d="{d}"/>'

def _dot(x, y, r=5, n=0, cls=''):
    return f'<circle class="pp pp-{n} {cls}" cx="{x}" cy="{y}" r="{r}"/>'

CAP_ART = {
 'creative': ('Shape, type, colour', _svg(
    _line('M20 150C80 20 150 20 170 95S270 170 300 40', 0, 'hi') + _line('M20 150L62 58M170 95L150 28M300 40L268 128', 1, 'lo')
    + _dot(20, 150, 5, 1) + _dot(170, 95, 5, 2) + _dot(300, 40, 5, 3) + _dot(62, 58, 3, 2) + _dot(150, 28, 3, 3) + _dot(268, 128, 3, 4))),
 'development': ('Written, reviewed, shipped', _svg(
    ''.join(_line(f'M{x} {y}h{w}', n % 5, c) for n, (x, y, w, c) in enumerate([(20, 24, 70, 'hi'), (100, 24, 90, 'lo'), (40, 50, 120, 'lo'), (40, 76, 54, 'hi'), (104, 76, 130, 'lo'), (60, 102, 96, 'lo'), (60, 128, 150, 'lo'), (40, 154, 60, 'hi'), (20, 180, 24, 'lo')]))
    + _line('M262 128l12 12 26-30', 4, 'hi'))),
 'technology': ('Connected, observed, secure', _svg(
    _line('M50 95H130M190 95h40', 0, 'hi') + _line('M160 65V35h100M160 125v30h100', 1, 'lo')
    + '<rect class="pp pp-0" x="16" y="78" width="34" height="34" rx="9"/><rect class="pp pp-1" x="130" y="65" width="60" height="60" rx="14"/><rect class="pp pp-2" x="230" y="78" width="34" height="34" rx="9"/><rect class="pp pp-3" x="260" y="18" width="34" height="34" rx="9"/><rect class="pp pp-4" x="260" y="138" width="34" height="34" rx="9"/>'
    + _line('M146 96l10 10 20-22', 3, 'hi'))),
 'strategy': ('Measure, decide, move', _svg(
    _line('M20 170H300M20 130H300M20 90H300M20 50H300', 0, 'lo') + _line('M20 160C70 150 90 120 130 124S190 80 220 84 270 40 300 28', 1, 'hi')
    + _dot(130, 124, 4, 2) + _dot(220, 84, 4, 3) + _dot(300, 28, 6, 4, 'hi'))),
}

CAP_STRIP = {'creative': ['studio', 'team-boardroom', 'ind-retail', 'ai-workforce', 'academy'], 'development': ['lab', 'delivery', 'studio', 'ai-workforce', 'ind-manufacturing'],
             'technology': ['ind-energy', 'vision-aerial', 'lab', 'data-dark', 'ind-logistics'], 'strategy': ['ind-finance', 'team-boardroom', 'academy', 'vision-aerial', 'studio'],
             '': ['studio', 'team-boardroom', 'lab', 'delivery', 'ind-finance']}

def photo_strip(slug=''):
    """Five photos under a capability hero; they rise in and drift at different speeds."""
    return '<div class="cstrip" data-cstrip aria-hidden="true">' + ''.join(f'<span class="{_ar(i)}">{_pic(i, "(max-width:820px) 60vw, 34vw")}</span>' for i in CAP_STRIP[slug]) + '</div>'

def cap_stage(slug):
    """Pinned frame beside the services. Script fills it with the service photos."""
    cap, art = CAP_ART[slug]
    return f'<div class="zp" aria-hidden="true"><div class="zp-pics"></div><div class="zp-art">{art}<p><span>{cap}</span><b class="zp-n"></b></p></div></div>'

def shero_rings():
    return '<div class="sorb" aria-hidden="true"><i></i><i></i><i></i></div>'

def before_after(image, name):
    pic = img(image, '', sizes='(max-width:1024px) 100vw, 720px')
    return f'''<div class="ba {_ar(image)} rv d-1" data-ba><div class="ba-after">{pic}<span class="ba-box"></span><span class="ba-box"></span></div><div class="ba-before" aria-hidden="true">{pic}</div>
      <span class="chip ba-l" aria-hidden="true">Before</span><span class="chip ba-r" aria-hidden="true">After</span><i class="ba-line" aria-hidden="true"></i>
      <input type="range" min="0" max="100" value="50" aria-label="Slide between before and after: {e(name)}"></div>'''

def layers_section(head, stack):
    """Three layers that start apart and lock together as the page scrolls."""
    planes = ''.join(f'<i><u>{ICONS[k]}</u></i>' for k in ('people', 'spark', 'grid'))
    return f'''<section class="sec s-void dots dots-br s3" id="stack" data-s3><div class="s3-stage"><div class="wrap">{head}<div class="s3-g"><div class="stack">{stack}</div>
      <div class="s3-art" aria-hidden="true"><div class="s3-cam">{planes}</div></div></div></div></div></section>'''

def orbit_section(inds, icon):
    return f'''<section class="sec s-cream same" id="applied"><div class="wrap orbw"><div class="head-split"><div class="rv"><p class="label">Applied in</p><h2 class="h2">Where it<br>shows up.</h2></div></div>
      <div class="orb" data-orb><span class="orb-core" aria-hidden="true">{ICONS[icon]}</span><div class="ichips">{inds}</div></div></div></section>'''

def adapter_beams(names, icon):
    lis = ''.join(f'<li class="chip">{e(a)}</li>' for a in names)
    return f'<div class="beam rv d-1" data-beam><svg class="beam-l" aria-hidden="true"></svg><span class="beam-hub edge lit" aria-hidden="true">{ICONS[icon]}</span><ul class="chips">{lis}</ul></div>'

def product_fan():
    c = ''.join(f'<a href="/products/{p["slug"]}/"><span class="prico sm" aria-hidden="true">{ICONS[p["icon"]]}</span><span class="t">{e(p["name"])}</span><span class="k">{e(p["kind"])}</span></a>' for p in PRODUCTS)
    return f'<nav class="pfan" data-pfan aria-label="Platforms at a glance">{c}</nav>'

# two columns of two: tall over wide, wide over tall
COLS = {'Careers': ['studio', 'team-boardroom', 'ai-workforce', 'academy'], 'Partners': ['ind-finance', 'delivery', 'team-boardroom', 'studio'],
        'Newsroom': ['lab', 'team-boardroom', 'vision-aerial', 'academy'], 'Studio': ['ind-retail', 'team-boardroom', 'ai-workforce', 'studio'],
        'Research': ['lab', 'vision-aerial', 'data-dark', 'ind-manufacturing'], 'Academy': ['academy', 'ai-workforce', 'team-boardroom', 'ind-healthcare'],
        '': ['studio', 'team-boardroom', 'ai-workforce', 'lab']}

def photo_cols(label):
    p = COLS.get(label, COLS[''])
    col = lambda xs: '<div>' + ''.join(_pic(i, '220px') for i in xs) + '</div>'
    return f'<div class="mcols" data-mcols aria-hidden="true">{col(p[:2])}{col(p[2:])}</div>'

ATOM = '<svg class="q-atom" viewBox="-200 -200 400 400" fill="none" aria-hidden="true"><defs><linearGradient id="qg" x1="0" x2="1"><stop stop-color="#2DD4BF"/><stop offset=".25" stop-color="#86EFAC"/><stop offset=".5" stop-color="#F2D582"/><stop offset=".75" stop-color="#FB923C"/><stop offset="1" stop-color="#F87171"/></linearGradient></defs>' \
       + ''.join(f'<g transform="rotate({r})"><ellipse rx="180" ry="62" stroke="url(#qg)" stroke-width="1.2"/><circle r="5" fill="#F3F1EA"><animateMotion dur="{5+n*1.5}s" repeatCount="indefinite" path="M180 0A180 62 0 1 1-180 0A180 62 0 1 1 180 0"/></circle></g>' for n, r in enumerate((0, 60, 120))) \
       + '<circle r="14" fill="#F2D582"/></svg>'

def story_fan(arts):
    return '<div class="mfan" data-mfan aria-hidden="true">' + ''.join(f'<span>{_pic(a["img"], "260px")}</span>' for a in arts[:3]) + '</div>'

# ---------------------------------------------------------------- GC³ and contact
HART = {'gc3': ('GC³', 'One pod', ['Design', 'Build', 'Content', 'Strategy', 'QA']), 'how': ('5', 'gates', ['Brief', 'Direction', 'QA', 'Review', 'Go-live']),
        'pilot': ('14', 'days', ['Brief', 'Direction', 'Produce', 'Review', 'Release']), 'compare': ('1', 'brief', ['Freelancer', 'Agency', 'Hire', 'Pod']),
        'calc': ('$25', 'per credit', ['60', '120', '240', '360'])}

def with_dial(hero, kind):
    """A turning dial beside a GC³ hero. Decorative: every word in it is also in the page text."""
    big, small, nodes = HART[kind]
    dial = f'<div class="hart hart-{len(nodes)}" aria-hidden="true"><i class="hart-s"></i><i class="hart-t"></i>' + ''.join(f'<b>{e(n)}</b>' for n in nodes) + f'<p><strong>{big}</strong><span>{small}</span></p></div>'
    return hero.replace('<section class="p-hero"', '<section class="p-hero has-dial"', 1).replace('</div></div>\n</section>', f'</div>{dial}</div>\n</section>', 1)

def brief_card():
    """Fills in as the visitor types in the form beside it. Nothing leaves the page."""
    rows = ''.join(f'<li data-b="{k}"><span>{t}</span><b>{p}</b></li>' for k, t, p in [('name', 'From', 'Your name'), ('company', 'Company', 'Your company'), ('interest', 'Topic', 'What you need'), ('message', 'Message', 'A line or two is enough')])
    return f'<div class="brief" data-brief aria-hidden="true"><p class="brief-h"><span>Your brief</span><i><u></u><u></u><u></u><u></u></i></p><ul>{rows}</ul></div>'

def contact_next():
    st = [('Within one business day', 'We reply', 'A partner answers within one business day.'), ('A 30-minute call', 'We scope', 'A 30-minute call to agree the outcome and the team.'), ('Within days', 'We start', 'Your pod is mobilised and working within days.')]
    li = ''.join(f'<li class="tl-step rv d-{n+1}"><span class="node" aria-hidden="true"></span><span class="mono">{a}</span><h3>{b}</h3><p>{c}</p></li>' for n, (a, b, c) in enumerate(st))
    return f'<section class="sec s-cream"><div class="wrap"><div class="head-stack"><p class="label rv">Next steps</p><h2 class="h2 rv d-1">What happens next.</h2></div><ol class="tl three">{li}</ol></div></section>'
