import re
"""Static site generator for quantocos.com (group flagship).

Run:  python _src/build.py
Out:  public/  (clean URLs: every page is folder/index.html)

All copy lives in DATA below so it can later move to locale JSON for a git-based CMS.
Anything marked DUMMY is placeholder data requested for the design pass and must be
replaced with verified facts before launch (see REPORT.md).
"""
import json, os, html, datetime, shutil, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'public')
BASE = 'https://quantocos.com'
RELAY = 'https://relay.quantocos.example/lead'   # PLACEHOLDER relay (Cloudflare Worker)
EMAIL = 'hello@quantocos.example'                # PLACEHOLDER
TODAY = datetime.date(2026, 12, 26).isoformat()
e = html.escape

def late(js):
    """The turning Earth and the gold dust start once the page has loaded (live copy only; site.js itself stays as it is)."""
    wait = ("(function (go) { var on = function () { setTimeout(function () { window.requestIdleCallback ? requestIdleCallback(go, { timeout: 2000 }) : go(); }, %d); };"
            " if (d.readyState === 'complete') on(); else window.addEventListener('load', on); })(function () {")
    for start, end, ms in (("if (media) (function () {", ".observe(media);\n  })();", 900), ("if (globe) (function () {", "globe.decode().then(start).catch(function () {});\n  })();", 500)):
        assert js.count(start) == 1 and js.count(end) == 1, start
        js = js.replace(start, start.split('(function')[0] + wait % ms).replace(end, end[:-4] + ');')
    a = "Math.min(window.devicePixelRatio || 1, 1.5)"
    assert js.count(a) == 1
    return js.replace(a, "(window.innerWidth <= 820 ? 1 : Math.min(window.devicePixelRatio || 1, 1.5))")


def shrink():
    """One small stylesheet and small scripts for the live pages; the readable sources stay in assets/css and assets/js."""
    os.makedirs(os.path.join(OUT, 'assets', 'min'), exist_ok=True)
    rd = lambda p: open(os.path.join(OUT, 'assets', *p.split('/')), encoding='utf-8').read()
    def wr(p, s):
        with open(os.path.join(OUT, 'assets', 'min', p), 'w', encoding='utf-8', newline='') as f:
            f.write(s)
    css = '\n'.join(rd(f'css/{n}.css') for n in ('site', 'features', 'showcase', 'inner', 'extras', 'scenes', 'motion', 'studio', 'frames')).replace('wordmark-solo-xl.png', 'wordmark-solo-xl.webp')
    tight = lambda c: re.sub(r' ?([{};]) ?', r'\1', re.sub(r'\s+', ' ', re.sub(r'/\*.*?\*/', '', c, flags=re.S))).replace(';}', '}').strip()
    wr('app.css', tight(css))
    wr('play.css', tight(rd('css/play.css')))   # only on pages that have one of its demos
    for n in ('boot', 'site', 'features', 'showcase', 'inner', 'extras', 'scenes', 'motion', 'studio', 'play'):
        js = rd(f'js/{n}.js')
        if n == 'site':
            js = late(js)
        js = re.sub(r'^[ \t]*/\*.*?\*/[ \t]*$', '', js, flags=re.S | re.M)   # whole-line comments only
        wr(f'{n}.js', '\n'.join(l.strip() for l in js.split('\n') if l.strip()))


_PLAY = re.compile(r'data-(?:sketch|formats|swipe|map|layers|roles|press|cards|agent|fit|reading)\b')
def play_css(body):
    return f'\n<link rel="stylesheet" href="{asset("/assets/min/play.css")}">' if _PLAY.search(body) else ''
def play_js(body):
    return f'\n<script src="{asset("/assets/min/play.js")}" defer></script>' if _PLAY.search(body) else ''
# the page behind a link is fetched when the pointer rests on it or a finger touches it, so it opens at once
PREFETCH = '{"prefetch":[{"where":{"selector_matches":"a[href^=\\"/\\"]:not([download])"},"eagerness":"moderate"}]}'

def asset(path):
    """URL with a content hash, so browsers fetch css/js again when a file changes (_headers caches /assets for a year)."""
    with open(os.path.join(OUT, path.lstrip('/')), 'rb') as f:
        return path + '?v=' + hashlib.sha256(f.read()).hexdigest()[:10]


# ---------------------------------------------------------------- icons
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARROW_UR = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
CHEV = '<svg viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5"/></svg>'
PLUS = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M8 2v12M2 8h12"/></svg>'
CHECK = '<svg viewBox="0 0 16 16" fill="none" stroke="#86EFAC" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m3 8.5 3 3 7-7"/></svg>'
SPEC_DEFS = ('<svg width="0" height="0" class="sr-only" aria-hidden="true" focusable="false"><defs>'
             '<linearGradient id="spec" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#2DD4BF"/><stop offset=".25" stop-color="#86EFAC"/><stop offset=".5" stop-color="#F2D582"/>'
             '<stop offset=".75" stop-color="#FB923C"/><stop offset="1" stop-color="#F87171"/></linearGradient></defs></svg>')

def ico(paths):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="url(#spec)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'

ICONS = {
    'cloud': ico('<path d="M7 18h10a4 4 0 0 0 .6-7.95A6 6 0 0 0 6.1 9.2 4.5 4.5 0 0 0 7 18Z"/><path d="M9 14h6"/>'),
    'grid': ico('<rect x="3.5" y="3.5" width="7" height="7" rx="2"/><rect x="13.5" y="3.5" width="7" height="7" rx="2"/><rect x="3.5" y="13.5" width="7" height="7" rx="2"/><circle cx="17" cy="17" r="3.5"/>'),
    'agents': ico('<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="18" r="2.2"/><circle cx="19" cy="18" r="2.2"/><path d="M12 7.2v4.3M12 11.5 6.5 16.2M12 11.5l5.5 4.7"/>'),
    'pulse': ico('<path d="M3 12h4l2.5-6 4 12 2.5-6H21"/>'),
    'knowledge': ico('<path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5v-15Z"/><path d="M4 20.5A2.5 2.5 0 0 1 6.5 18H20v3H6.5"/><path d="M9 8h7M9 11.5h5"/>'),
    'portal': ico('<rect x="3" y="4" width="18" height="14" rx="3"/><path d="M3 8.5h18M8 21h8M12 18v3"/>'),
    'eye': ico('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="3"/>'),
    'people': ico('<circle cx="9" cy="8" r="3"/><path d="M3.5 19a5.5 5.5 0 0 1 11 0"/><path d="M16 5.5a3 3 0 0 1 0 5.6M17.5 14.2A5.5 5.5 0 0 1 20.5 19"/>'),
    'data': ico('<ellipse cx="12" cy="6" rx="7.5" ry="2.8"/><path d="M4.5 6v6c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8V6M4.5 12v6c0 1.5 3.4 2.8 7.5 2.8s7.5-1.3 7.5-2.8v-6"/>'),
    'globe': ico('<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.6 5.2 3.6 8.5S14.4 18.1 12 20.5C9.6 18.1 8.4 15.3 8.4 12S9.6 5.9 12 3.5Z"/>'),
    'bolt': ico('<path d="M13 3 5 13.5h6L10 21l8-10.5h-6L13 3Z"/>'),
    'spark': ico('<path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5 18 18M18 6l-2.5 2.5M8.5 15.5 6 18"/>'),
    'pen': ico('<path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10L4 20Z"/><path d="m13.5 7.5 3 3"/>'),
    'code': ico('<path d="m8 7-5 5 5 5M16 7l5 5-5 5M13.5 4l-3 16"/>'),
    'chip': ico('<rect x="6" y="6" width="12" height="12" rx="2.5"/><path d="M9 2.5v3.5M15 2.5v3.5M9 18v3.5M15 18v3.5M2.5 9H6M2.5 15H6M18 9h3.5M18 15h3.5"/>'),
    'compass': ico('<circle cx="12" cy="12" r="8.5"/><path d="m15.5 8.5-2 5-5 2 2-5 5-2Z"/>'),
    'book': ico('<path d="M12 6.5C10 5 7.5 4.5 4 4.5v13c3.5 0 6 .5 8 2 2-1.5 4.5-2 8-2v-13c-3.5 0-6 .5-8 2Z"/><path d="M12 6.5v13"/>'),
    'flask': ico('<path d="M9.5 3h5M10 3v6L4.8 18a2 2 0 0 0 1.7 3h11a2 2 0 0 0 1.7-3L14 9V3"/><path d="M7.5 15h9"/>'),
    'news': ico('<rect x="3.5" y="4.5" width="17" height="15" rx="2.5"/><path d="M7.5 9h9M7.5 12.5h9M7.5 16h5"/>'),
    'calendar': ico('<rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'),
    'case': ico('<rect x="3.5" y="7" width="17" height="12.5" rx="2.5"/><path d="M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7M3.5 12.5h17"/>'),
    'handshake': ico('<path d="m11 7 2.5-2 4 1.5L21 10l-4.5 4.5M3 10l3.5-3.5L11 7l-3 3a1.6 1.6 0 0 0 2.3 2.3L13 10l4 4-3.5 3.5a1.6 1.6 0 0 1-2.2 0L3 10Z"/>'),
    'flag': ico('<path d="M5 21V4M5 4h11l-2 4 2 4H5"/>'),
}

# ---------------------------------------------------------------- data
INDUSTRIES = [
    dict(slug='manufacturing', name='Manufacturing', short='Manufacturing', desc='Vision-led quality, connected plants and frontline teams that see more.', img='ind-manufacturing'),
    dict(slug='healthcare', name='Healthcare & life sciences', short='Healthcare', desc='Clinical data, imaging workflows and calmer patient journeys.', img='ind-healthcare'),
    dict(slug='financial-services', name='Banking & financial services', short='Financial services', desc='Onboarding, risk and operations rebuilt around trusted data.', img='ind-finance'),
    dict(slug='retail', name='Retail & consumer', short='Retail', desc='Content at speed, commerce that converts, stores that sense.', img='ind-retail'),
    dict(slug='logistics', name='Transport & logistics', short='Logistics', desc='Yard, fleet and warehouse visibility from camera to dashboard.', img='ind-logistics'),
    dict(slug='energy', name='Energy & utilities', short='Energy', desc='Asset monitoring and field crews with intelligence in hand.', img='ind-energy'),
]

CAPABILITIES = [
    dict(slug='creative', name='Creative', icon='pen', img='studio',
         desc='Brand systems, campaigns and content made by a studio that ships every week.',
         items=['Brand systems', 'Campaign & content', 'Motion & 3D', 'Product design']),
    dict(slug='development', name='Development', icon='code', img='lab',
         desc='Web platforms, apps and integrations engineered to last past launch.',
         items=['Web platforms', 'Mobile apps', 'Commerce', 'Integrations & APIs']),
    dict(slug='technology', name='Technology', icon='chip', img='vision-aerial',
         desc='Cloud, data and AI that make your people faster rather than smaller.',
         items=['Cloud engineering', 'Data & analytics', 'AI & automation', 'Computer vision']),
    dict(slug='strategy', name='Strategy', icon='compass', img='team-boardroom',
         desc='Clear decisions on where to build, where to buy and where to rent.',
         items=['Digital strategy', 'Operating models', 'Capability center setup', 'Go-to-market']),
]

SOLUTIONS = [
    dict(slug='ai-augmented-workforce', name='AI-augmented workforce', icon='people', img='ai-workforce', desc='Teams paired with copilots and agents, with people in charge.'),
    dict(slug='computer-vision', name='Computer vision', icon='eye', img='vision-aerial', desc='Cameras that count, inspect and alert in real time.'),
    dict(slug='data-foundations', name='Data foundations', icon='data', img='data-dark', desc='One trusted layer for reporting, AI and decisions.'),
    dict(slug='global-capability-centers', name='Global capability centers', icon='globe', img='delivery', desc='Your own offshore team, built and run by us.'),
    dict(slug='intelligent-automation', name='Intelligent automation', icon='bolt', img='ind-logistics', desc='Repetitive work moved to systems; judgement stays human.'),
    dict(slug='customer-experience', name='Customer experience', icon='spark', img='ind-retail', desc='Journeys that feel personal at enterprise scale.'),
]

PRODUCTS = [
    dict(slug='apara', name='APARA', kind='Cloud platform', icon='cloud', desc='The cloud layer every Quantocos platform runs on: secure, observable, sovereign-ready.'),
    dict(slug='artus', name='Artus', kind='Ecosystem OS', icon='grid', desc='One operating system for partners, vendors and internal teams.'),
    dict(slug='april', name='April', kind='Agent orchestration', icon='agents', desc='Coordinate AI agents with approvals, memory and audit trails.'),
    dict(slug='pulsar', name='Pulsar', kind='Marketing & sales', icon='pulse', desc='Campaigns, content and pipeline in one feedback loop.'),
    dict(slug='qore', name='Qore', kind='Knowledge', icon='knowledge', desc='Company knowledge that answers, cites and stays current.'),
    dict(slug='gc3-portal', name='GC³ Portal', kind='Client delivery', icon='portal', desc='Briefs, sprints, approvals and assets for every GC³ pod.'),
]

BUSINESSES = [
    dict(slug='gc3', name='GC³', full='Global Cloud Capability Center', tag='Capability', img='delivery', url='/gc3/',
         desc='Dedicated creative, digital and strategy pods that work as your own team, from Hyderabad to the world.'),
    dict(slug='pixerio', name='Pixerio', full='Pixerio Studio', tag='Studio', img='studio', url='/company/pixerio/',
         desc='Brand, content and motion studio for companies that publish every day.'),
    dict(slug='qrl', name='QRL', full='QRL Research Labs', tag='Research', img='lab', url='/company/qrl/',
         desc='Applied research in AI, vision and agents that feeds every product we build.'),
    dict(slug='cecl', name='CECL', full='CECL Academy', tag='Academy', img='academy', url='/company/cecl/',
         desc='Practical programmes that make teams fluent in AI-era work.'),
]

ARTICLES = [  # DUMMY editorial
    dict(slug='computer-vision-pilot-to-plant-floor', title='Computer vision moves from pilot to plant floor', cat='Perspective', date='2026-12-08', read='7 min', img='vision-aerial',
         desc='What changes when camera intelligence becomes part of daily operations, not a lab demo.'),
    dict(slug='own-the-standards-rent-the-rest', title='Own the standards, rent the rest: an operating rule for AI-era firms', cat='Strategy', date='2026-11-24', read='6 min', img='team-boardroom',
         desc='Why the companies moving fastest are the ones most selective about what they build.'),
    dict(slug='augmented-not-replaced', title='Augmented, not replaced: designing work for people and agents', cat='Workforce', date='2026-11-10', read='8 min', img='ai-workforce',
         desc='A practical model for splitting judgement and repetition between people and AI.'),
    dict(slug='capability-centers-second-wave', title='The second wave of global capability centers', cat='Research', date='2026-10-28', read='9 min', img='delivery',
         desc='From cost arbitrage to capability: how GCCs are being redesigned.'),
    dict(slug='content-at-the-speed-of-commerce', title='Content at the speed of commerce', cat='Creative', date='2026-10-14', read='5 min', img='studio',
         desc='How studios are re-tooling to ship thousands of on-brand assets a month.'),
]

INSIGHT_SECTIONS = [
    dict(slug='blog', name='Perspectives', icon='news', desc='Points of view from our leaders and labs.'),
    dict(slug='case-studies', name='Case studies', icon='case', desc='How clients put capability to work.'),
    dict(slug='research', name='Research', icon='flask', desc='Papers and notes from QRL Research Labs.'),
    dict(slug='events', name='Events', icon='calendar', desc='Briefings, roundtables and workshops.'),
]

COMPANY = [
    dict(slug='about', name='About Quantocos', icon='flag', desc='Who we are and how the group works.'),
    dict(slug='careers', name='Careers', icon='people', desc='Build what is next with us.'),
    dict(slug='partners', name='Partners', icon='handshake', desc='Alliances and technology partners.'),
    dict(slug='newsroom', name='Newsroom', icon='news', desc='Announcements and media resources.'),
]

FAQ = [
    ('What is Quantocos?', 'Quantocos Holdings India Pvt Ltd is a Hyderabad-based group that builds capability for enterprises: dedicated delivery pods (GC³), a creative studio (Pixerio), an applied research lab (QRL) and an academy (CECL), backed by its own platforms.'),
    ('What is GC³?', 'GC³, the Global Cloud Capability Center, gives you a dedicated pod of creative, digital or strategy specialists that works as an extension of your team on a monthly subscription.'),
    ('How do you use AI in delivery?', 'Every pod works with AI copilots and agents for research, production and QA. People set direction, review every output and own the result.'),
    ('Which industries do you work with?', 'Manufacturing, healthcare, financial services, retail, logistics and energy, plus growth-stage companies that need enterprise-grade delivery.'),
    ('How quickly can we start?', 'Most engagements start with a short discovery call, followed by a scoped pod proposal. Pods are typically mobilised within days of sign-off.'),
]

GC3_PODS = [
    dict(name='Creative', price='$3,000', note='/mo', desc='Design and content for teams that publish weekly.',
         items=['Brand and campaign design', 'Social and performance creative', 'Presentation and sales assets', '120 credits a month at $25 each']),
    dict(name='Digital', price='$6,000', note='/mo', desc='Build and run websites, apps and integrations.', feat=True,
         items=['Web and landing page builds', 'CMS and commerce operations', 'Automation and integrations', '240 credits a month at $25 each']),
    dict(name='Strategy', price='$9,000', note='/mo', desc='Senior thinking that turns into shipped work.',
         items=['Digital and GTM strategy', 'Operating model and roadmaps', 'Research and insight', '360 credits a month at $25 each']),
    dict(name='Custom', price='Scoped', note='', desc='Multi-pod centers built around your operating model.',
         items=['Dedicated multi-discipline team', 'Your tools, your standards', 'Governance and reporting', 'Named delivery lead']),
]

NAV = [
    ('industries', 'Industries'), ('capabilities', 'Capabilities'), ('solutions', 'Solutions'),
    ('products', 'Products'), ('insights', 'Insights'), ('company', 'Company'),
]

def img(name, alt, cls='', sizes='100vw', w=None, h=None, eager=False, sm=True):
    """Responsive WebP <img>. Alt is required (empty string for decorative)."""
    dims = IMG_DIMS.get(name, (1280, 720))
    # a hair under full width, so a 412px phone takes the 720px file and not the full one
    sizes = sizes.replace('px) 100vw', 'px) 95vw')
    if sizes == '100vw':
        sizes = '(max-width:820px) 95vw, 100vw'
    srcset = f'/assets/img/{name}-sm.webp 720w, /assets/img/{name}.webp {dims[0]}w' if sm else ''
    attrs = [f'src="/assets/img/{name}.webp"']
    if srcset:
        attrs.append(f'srcset="{srcset}" sizes="{sizes}"')
    attrs.append(f'width="{dims[0]}" height="{dims[1]}"')
    attrs.append(f'alt="{e(alt)}"')
    if cls:
        attrs.append(f'class="{cls}"')
    attrs.append('loading="eager" fetchpriority="high"' if eager else 'loading="lazy"')
    attrs.append('decoding="async"')
    return '<img ' + ' '.join(attrs) + '>'

IMG_DIMS = {}
def load_dims():
    try:
        from PIL import Image
        d = os.path.join(OUT, 'assets', 'img')
        for f in os.listdir(d):
            if f.endswith('.webp') and not f.endswith('-sm.webp'):
                IMG_DIMS[f[:-5]] = Image.open(os.path.join(d, f)).size
    except Exception as ex:  # pragma: no cover
        print('dims fallback', ex)

# ---------------------------------------------------------------- chrome
GLOBE_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/></svg>'
TICK_I = '<svg class="tick" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
REGIONS = ['Global', 'Americas', 'Europe', 'Middle East & Africa', 'Asia Pacific', 'India', 'Greater China', 'Japan']
LANGS = [('English', 'en', False), ('日本語', 'ja', False), ('简体中文', 'zh-Hans', False), ('Deutsch', 'de', False),
         ('Français', 'fr', False), ('Español', 'es', False), ('Português', 'pt', False), ('العربية', 'ar', True), ('हिन्दी', 'hi', False)]

def locale_menu(extra=''):
    regions = ''
    for name in REGIONS:
        if name == 'Global':
            regions += '<li class="on"><a href="/" hreflang="en-US" aria-current="true"><span>Global</span><i class="lp-dot" aria-hidden="true"></i></a></li>'
        else:
            regions += f'<li><span>{e(name)}</span></li>'
    langs = ''
    for name, code, rtl in LANGS:
        attrs = f' lang="{code}"' + (' dir="rtl"' if rtl else '')
        if name == 'English':
            langs += f'<li class="on"><a href="/" hreflang="{code}" aria-current="true"><span{attrs}>{e(name)}</span><i class="lp-dot" aria-hidden="true"></i></a></li>'
        else:
            langs += f'<li><span><span{attrs}>{e(name)}</span></span></li>'
    return f'''<details class="locale-menu {extra}"><summary aria-label="Region and language: Global, English">{GLOBE_I}<span class="rg">Global</span><span class="sep" aria-hidden="true"></span><span>EN</span>{CHEV}</summary>
  <div class="locale-panel">
    <div class="lp-head"><p class="lp-title">Region and language</p><p class="lp-tag">Quantocos group editions</p></div>
    <div class="lp-cols">
      <div class="lp-col"><p class="lp-label">Region</p><ul>{regions}</ul></div>
      <div class="lp-col"><p class="lp-label">Language</p><ul>{langs}</ul></div>
    </div>
    <p class="lp-fine">Global · English. The group&rsquo;s English edition is served everywhere today; regional and translated editions are in preparation.</p>
  </div></details>'''

COOKIE = '''<div class="cookie" id="cookie" role="dialog" aria-modal="false" aria-labelledby="ck-h" aria-describedby="ck-d" hidden>
  <div class="wrap cookie-in">
    <div class="cookie-copy">
      <h2 id="ck-h">Your privacy</h2>
      <p id="ck-d">We use essential cookies to run this site. With your consent we would also use privacy-friendly analytics to improve it. You can change this at any time. <a href="/cookies/">Cookie notice</a></p>
    </div>
    <div class="ck-opts" hidden>
      <label class="opt"><input type="checkbox" checked disabled><span><b>Essential</b>Security, load balancing and your cookie choice. Always on.</span></label>
      <label class="opt"><input type="checkbox" id="ck-analytics"><span><b>Analytics</b>Anonymous usage statistics. Off unless you switch it on.</span></label>
    </div>
    <div class="row"><button class="btn btn-ghost" type="button" data-ck="reject">Reject all</button><button class="btn btn-ghost" type="button" data-ck="custom">Customise</button><button class="btn btn-ghost" type="button" data-ck="accept">Accept all</button><button class="btn btn-gold" type="button" data-ck="save" hidden>Save choices</button></div>
  </div>
</div>'''

def mega_link(href, title, desc, icon=None, thumb=None):
    lead = ''
    if thumb:
        lead = f'<img class="thumb" src="/assets/img/{thumb}-xs.webp" width="128" height="128" alt="" decoding="async">'
    elif icon:
        lead = f'<span class="ico">{ICONS[icon]}</span>'
    return f'<li><a class="mega-link" href="{href}">{lead}<span><span class="t">{e(title)}</span><span class="d">{e(desc)}</span></span></a></li>'

def mega_intro(title, text, href, cta):
    return (f'<div class="mega-intro"><p class="label">{e(title)}</p><p class="h3">{e(text)}</p>'
            f'<a class="link-arrow" href="{href}">{e(cta)} {ARROW}</a></div>')

def mega_feature(href, image, label, title):
    return (f'<a class="mega-feature" href="{href}">{img(image, "", sizes="320px")}'
            f'<span class="cap"><span class="chip">{e(label)}</span><span class="t">{e(title)}</span></span></a>')

def mega_panels():
    p = {}
    p['industries'] = (mega_intro('Industries', 'Built for the sectors that run the world.', '/industries/', 'All industries')
        + '<ul class="mega-cols">' + ''.join(mega_link(f'/industries/{i["slug"]}/', i['name'], i['desc'], thumb=i['img']) for i in INDUSTRIES) + '</ul>'
        + mega_feature('/insights/computer-vision-pilot-to-plant-floor/', 'vision-aerial', 'Perspective', 'Computer vision moves from pilot to plant floor'))
    caps = ''.join(
        f'<div class="mega-group"><h3>{c["name"]}</h3><ul>'
        + mega_link(f'/capabilities/{c["slug"]}/', c['name'], c['desc'], icon=c['icon'])
        + '</ul></div>' for c in CAPABILITIES)
    p['capabilities'] = (mega_intro('Capabilities', 'Creative, development, technology and strategy under one roof.', '/capabilities/', 'All capabilities')
        + f'<div class="mega-cols">{caps}<div class="mega-group"><h3>GC³ pods</h3><ul>' + ''.join(mega_link(h, t, d, icon=i) for h, t, d, i in GC3_LINKS[:3]) + '</ul></div><div class="mega-group"><h3>Decide</h3><ul>' + ''.join(mega_link(h, t, d, icon=i) for h, t, d, i in GC3_LINKS[3:]) + '</ul></div></div>'
        + mega_feature('/gc3/', 'delivery', 'GC³', 'Get any capability as a dedicated pod'))
    p['solutions'] = (mega_intro('Solutions', 'Outcomes we assemble from people, platforms and AI.', '/solutions/', 'All solutions')
        + '<ul class="mega-cols">' + ''.join(mega_link(f'/solutions/{s["slug"]}/', s['name'], s['desc'], icon=s['icon']) for s in SOLUTIONS) + '</ul>'
        + mega_feature('/solutions/ai-augmented-workforce/', 'ai-workforce', 'Featured', 'People lead. AI multiplies.'))
    p['products'] = (mega_intro('Products', 'The platforms underneath everything we deliver.', '/products/', 'All products')
        + '<ul class="mega-cols">' + ''.join(mega_link(f'/products/{x["slug"]}/', x['name'], x['kind'] + ' — ' + x['desc'].split(':')[0].split('.')[0], icon=x['icon']) for x in PRODUCTS) + '</ul>'
        + mega_feature('/products/apara/', 'data-dark', 'Early access 2027', 'APARA: the cloud under the group'))
    p['insights'] = (mega_intro('Insights', 'Perspectives, research and stories from the work.', '/insights/', 'All insights')
        + '<ul class="mega-cols">' + ''.join(mega_link(f'/insights/{s["slug"]}/', s['name'], s['desc'], icon=s['icon']) for s in INSIGHT_SECTIONS) + '</ul>'
        + mega_feature(f'/insights/{ARTICLES[2]["slug"]}/', ARTICLES[2]['img'], 'Latest', ARTICLES[2]['title']))
    group = ''.join(mega_link(b['url'], b['full'], b['desc'], thumb=b['img']) for b in BUSINESSES)
    comp = ''.join(mega_link(f'/company/{c["slug"]}/', c['name'], c['desc'], icon=c['icon']) for c in COMPANY)
    p['company'] = (mega_intro('Company', 'One group. Four businesses. Shared standards.', '/company/', 'About the group')
        + f'<div class="mega-cols"><div class="mega-group"><h3>The group</h3><ul>{group}</ul></div><div class="mega-group"><h3>Company</h3><ul>{comp}</ul></div></div>'
        + mega_feature('/contact/', 'team-boardroom', 'Contact', 'Talk to a partner about your next capability'))
    return p

def header():
    panels = mega_panels()
    lis = ''.join(
        f'<li class="nav-item" data-mega><button class="nav-trigger" type="button" aria-expanded="false" aria-controls="mega-{k}">{v} {CHEV}</button>'
        f'<div class="mega" id="mega-{k}" hidden><div class="mega-panel">{panels[k]}</div></div></li>' for k, v in NAV)
    drawer_sections = {
        'industries': [(f'/industries/{i["slug"]}/', i['name']) for i in INDUSTRIES],
        'capabilities': [(f'/capabilities/{c["slug"]}/', c['name']) for c in CAPABILITIES],
        'solutions': [(f'/solutions/{s["slug"]}/', s['name']) for s in SOLUTIONS],
        'products': [(f'/products/{x["slug"]}/', f'{x["name"]} — {x["kind"]}') for x in PRODUCTS],
        'insights': [(f'/insights/{s["slug"]}/', s['name']) for s in INSIGHT_SECTIONS],
        'company': [(b['url'], b['full']) for b in BUSINESSES] + [(f'/company/{c["slug"]}/', c['name']) for c in COMPANY],
    }
    drawer = ''.join(
        f'<details><summary>{v} {PLUS}</summary><ul><li><a href="/{k}/">Overview</a></li>'
        + ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t in drawer_sections[k]) + '</ul></details>' for k, v in NAV)
    drawer += f'<details><summary>GC³ pods {PLUS}</summary><ul>' + ''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t, _, _ in GC3_LINKS) + '<li><a href="/faq/">Questions</a></li><li><a href="/book/">Book a call</a></li></ul></details>'
    return f'''<a class="skip" href="#main">Skip to content</a>
{SPEC_DEFS}
<header class="site-header">
  <div class="bar">
    <a class="brand" href="/" aria-label="Quantocos home"><img src="/assets/img/wordmark-white.webp" width="520" height="103" alt="Quantocos"></a>
    <nav class="nav" aria-label="Primary"><ul>{lis}</ul></nav>
    <div class="header-cta">
      {SEARCH_BTN}
      {locale_menu()}
      <a class="portal" href="https://gc3.quantocos.com/" rel="noopener">Client portal</a>
      <a class="btn btn-gold btn-sm" href="/contact/">Talk to us {ARROW}</a>
      <button class="burger" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Open menu"><span></span></button>
    </div>
  </div>
</header>
<div class="mega-scrim" aria-hidden="true"></div>
<div class="drawer" id="drawer" aria-hidden="true" inert>
  <button class="drawer-search" type="button" data-search-open aria-haspopup="dialog">{SEARCH_I}<span>Search the site</span></button>
  <nav aria-label="Mobile">{drawer}</nav>
  <div class="drawer-cta"><a class="btn btn-gold" href="/contact/">Talk to us {ARROW}</a><a class="btn btn-ghost" href="https://gc3.quantocos.com/">Client portal</a>{locale_menu("locale-up")}</div>
</div>'''

def footer():
    cols = [
        ('Industries', [(f'/industries/{i["slug"]}/', i['short']) for i in INDUSTRIES]),
        ('Capabilities', [(f'/capabilities/{c["slug"]}/', c['name']) for c in CAPABILITIES]),
        ('GC³ pods', [('/gc3/', 'Pods & pricing'), ('/gc3/how-it-works/', 'How it works'), ('/gc3/calculator/', 'Calculator'), ('/gc3/pilot/', 'Pilot Sprint'), ('/gc3/compare/', 'Compare'), ('/gc3/statement/', 'Sample statement'), ('/book/', 'Book a call')]),
        ('Solutions', [(f'/solutions/{s["slug"]}/', s['name']) for s in SOLUTIONS]),
        ('Products', [(f'/products/{x["slug"]}/', x['name']) for x in PRODUCTS]),
        ('Company', [('/company/about/', 'About'), ('/company/', 'The group'), ('/insights/', 'Insights'), ('/company/careers/', 'Careers'), ('/company/partners/', 'Partners'), ('/trust/', 'Trust'), ('/faq/', 'Questions'), ('/glossary/', 'Glossary'), ('/contact/', 'Contact')]),
    ]
    colhtml = ''.join(f'<div class="f-col"><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{h}">{e(n)}</a></li>' for h, n in ls) + '</ul></div>' for t, ls in cols)
    return f'''<footer class="footer s-void dots dots-b" aria-labelledby="f-title">
  <h2 id="f-title" class="sr-only">Site footer</h2>
  <div class="wrap">
    <div class="f-top">
      <div class="f-brand">
        <img src="/assets/img/q-mark-96.webp" width="48" height="48" alt="" loading="lazy">
        <p>Quantocos Holdings India Pvt Ltd. A group of capability businesses, headquartered in Hyderabad and built for the world.</p>
        <p class="mono soft">Hyderabad · India</p>
        <a class="link-arrow" href="mailto:{EMAIL}">{EMAIL} {ARROW}</a>
        <div class="f-connect">
          <p class="f-connect-label">Connect with:</p>
          <div class="f-social">
            <a href="https://www.linkedin.com/company/quantocos/" rel="noopener" aria-label="Quantocos on LinkedIn"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5A2.5 2.5 0 1 1 5 8.5a2.5 2.5 0 0 1-.02-5ZM3 9h4v12H3V9Zm7 0h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05 4.03 0 4.78 2.65 4.78 6.1V21h-4v-5.6c0-1.34-.02-3.06-1.86-3.06-1.87 0-2.15 1.46-2.15 2.96V21h-4V9Z"/></svg></a>
            <a href="https://x.com/quantocos" rel="noopener" aria-label="Quantocos on X"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.7 3h3.3l-7.2 8.2L22 21h-6.6l-5.2-6.8L4.3 21H1l7.7-8.8L1.6 3h6.8l4.7 6.2L17.7 3Zm-1.2 16h1.8L7.6 4.9H5.7L16.5 19Z"/></svg></a>
          </div>
        </div>
      </div>
      <div class="f-menu six">{colhtml}</div>
    </div>
    <div class="f-mark"><img src="/assets/img/wordmark-solo-xl.webp" width="2400" height="405" alt="Quantocos" loading="lazy"></div>
    <div class="f-bot">
      <p>© 2026 Quantocos Holdings India Pvt Ltd. All rights reserved.</p>
      <ul><li><a href="/privacy/">Privacy</a></li><li><a href="/terms/">Terms</a></li><li><a href="/cookies/">Cookies</a></li><li><a href="/accessibility/">Accessibility</a></li><li><button class="cookie-open" type="button" data-ck-open>Cookie settings</button></li><li>{locale_menu("locale-up")}</li></ul>
    </div>
  </div>
</footer>'''

def org_ld():
    return {
        '@type': 'Organization', '@id': f'{BASE}/#org', 'name': 'Quantocos', 'legalName': 'Quantocos Holdings India Pvt Ltd',
        'url': f'{BASE}/', 'logo': f'{BASE}/assets/img/q-mark-512.png', 'slogan': 'Explore Possibilities.', 'email': EMAIL,
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Hyderabad', 'addressRegion': 'Telangana', 'addressCountry': 'IN'},
        'subOrganization': [{'@type': 'Organization', 'name': b['full'], 'url': BASE + b['url']} for b in BUSINESSES],
        'knowsAbout': ['Global capability centers', 'Computer vision', 'AI-augmented workforce', 'Cloud platforms', 'Brand and creative', 'Digital strategy'],
    }

def page(path, title, desc, body, crumbs=None, extra_ld=None, image='hero-ops'):
    """Write public/<path>/index.html."""
    url = BASE + path
    body = define_terms(path, body) + up_next(path)
    graph = [
        org_ld(),
        {'@type': 'WebSite', '@id': f'{BASE}/#site', 'url': f'{BASE}/', 'name': 'Quantocos', 'publisher': {'@id': f'{BASE}/#org'}, 'inLanguage': 'en-US'},
        {'@type': 'WebPage', '@id': url + '#page', 'url': url, 'name': title, 'description': desc, 'isPartOf': {'@id': f'{BASE}/#site'},
         'about': {'@id': f'{BASE}/#org'}, 'inLanguage': 'en-US', 'dateModified': TODAY,
         'primaryImageOfPage': f'{BASE}/assets/img/{image}.webp'},
    ]
    if crumbs:
        graph.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': BASE + h} for i, (h, n) in enumerate(crumbs)]})
    if extra_ld:
        graph.extend(extra_ld)
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    full_title = title if path == '/' else f'{title} | Quantocos'
    head = body.lstrip()[:220]
    body_cls = ' class="top-cream"' if ('s-cream' in '>'.join(head.split('>')[:2])) else ''
    doc = f'''<!DOCTYPE html>
<html lang="en-US" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en-US" href="{url}">
<link rel="alternate" hreflang="x-default" href="{url}">
<meta name="theme-color" content="#080B12">
<meta name="color-scheme" content="dark light">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Quantocos">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/assets/img/{image}.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="/assets/img/apple-touch-icon.png">
<link rel="preload" href="/assets/fonts/urbanist-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/noto-sans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('/assets/min/app.css')}">{play_css(body)}
<script src="{asset('/assets/min/boot.js')}"></script>
<script src="{asset('/assets/min/site.js')}" defer></script>
<script src="{asset('/assets/min/features.js')}" defer></script>
<script src="{asset('/assets/min/showcase.js')}" defer></script>
<script src="{asset('/assets/min/inner.js')}" defer></script>
<script src="{asset('/assets/min/extras.js')}" defer></script>
<script src="{asset('/assets/min/scenes.js')}" defer></script>
<script src="{asset('/assets/min/motion.js')}" defer></script>
<script src="{asset('/assets/min/studio.js')}" defer></script>{play_js(body)}
<script type="speculationrules">{PREFETCH}</script>
<script type="application/ld+json">{ld}</script>
</head>
<body{body_cls}>
{header()}
<main id="main">
{body}
</main>
{footer()}
{palette()}
{COOKIE}
</body>
</html>
'''
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(doc)
    SITEMAP.append(path)
    SEARCH.append((path, title, desc))

SITEMAP = []
SEARCH = []

def crumbs_html(crumbs):
    return '<nav aria-label="Breadcrumb"><ol class="crumbs">' + ''.join(
        f'<li><a href="{h}">{e(n)}</a></li>' if i < len(crumbs) - 1 else f'<li aria-current="page">{e(n)}</li>'
        for i, (h, n) in enumerate(crumbs)) + '</ol></nav>'

def faq_ld(items):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

def faq_block(items, surface='s-cream', title='Questions, answered.', label='FAQ'):
    det = ''.join(f'<details><summary>{e(q)}<span class="pm">{PLUS}</span></summary><p class="a">{e(a)}</p></details>' for q, a in items)
    return f'''<section class="sec faq {surface}" aria-labelledby="faq-h">
  <div class="wrap grid">
    <div class="rv"><p class="label">{label}</p><h2 id="faq-h" class="h2" >{title}</h2></div>
    <div class="faq-list rv d-1">{det}</div>
  </div>
</section>'''

def contact_block(heading_a='Let’s build', heading_b='what’s next.'):
    return f'''<section class="sec contact s-void dots dots-tr" id="contact" aria-labelledby="contact-h">
  <div class="wrap">
    <h2 id="contact-h" class="giant rv">{heading_a}<br><span class="dim">{heading_b}</span></h2>
    <div class="contact-grid">
      <div class="rv d-1">
        <div class="tabs" role="tablist" aria-label="Who is getting in touch">
          <button class="tab" role="tab" id="tab-c" aria-selected="true" aria-controls="tp-c" type="button">Clients</button>
          <button class="tab" role="tab" id="tab-p" aria-selected="false" aria-controls="tp-p" tabindex="-1" type="button">Partners</button>
          <button class="tab" role="tab" id="tab-t" aria-selected="false" aria-controls="tp-t" tabindex="-1" type="button">Talent</button>
        </div>
        <div class="tabpanels">
          <div class="tabpanel" role="tabpanel" id="tp-c" aria-labelledby="tab-c">
            <h3>Tell us the capability you need. We will shape the team.</h3>
            <p>A partner replies within one business day with next steps and a proposed pod.</p>
            <div class="row"><a class="btn btn-gold" href="/gc3/">See GC³ pods {ARROW}</a><span class="mail">{EMAIL}</span></div>
          </div>
          <div class="tabpanel" role="tabpanel" id="tp-p" aria-labelledby="tab-p" hidden>
            <h3>Build with the group.</h3>
            <p>Technology alliances, referral partners and studios that want to scale with shared standards.</p>
            <div class="row"><a class="btn btn-gold" href="/company/partners/">Partner with us {ARROW}</a><span class="mail">partners@quantocos.example</span></div>
          </div>
          <div class="tabpanel" role="tabpanel" id="tp-t" aria-labelledby="tab-t" hidden>
            <h3>Do the best work of your career, with AI on your side.</h3>
            <p>Designers, engineers, strategists and researchers, in Hyderabad and remote.</p>
            <div class="row"><a class="btn btn-gold" href="/company/careers/">View open roles {ARROW}</a><span class="mail">careers@quantocos.example</span></div>
          </div>
        </div>
      </div>
      <form class="form rv d-2" action="{RELAY}" method="post" data-relay novalidate>
        <p class="form-title">Schedule a free consultation</p>
        <div class="two">
          <div class="field"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name" required placeholder="Your name"></div>
          <div class="field"><label for="f-email">Company email</label><input id="f-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div>
        </div>
        <div class="field"><label for="f-co">Company / Organization</label><input id="f-co" name="company" autocomplete="organization" placeholder="Company"></div>
        <div class="field"><label for="f-int">How can we help you?</label><select id="f-int" name="interest"><option value="" selected disabled>Select option</option><option>GC³ capability pod</option><option>Global capability center setup</option><option>Creative studio &amp; branding</option><option>Web &amp; mobile development</option><option>Commerce &amp; digital platforms</option><option>AI &amp; computer vision</option><option>Data foundations &amp; analytics</option><option>Cloud &amp; infrastructure</option><option>Integrations &amp; APIs</option><option>Customer experience</option><option>Technology strategy &amp; consulting</option><option>Workforce &amp; capability training</option><option>Platform licensing</option><option>Something else</option></select></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="To better assist you, please describe how we can help…"></textarea></div>
        <div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
        <div class="submit-row"><button class="btn btn-gold" type="submit">Send {ARROW}</button><p class="fine">By sending, you agree to our <a href="/privacy/">privacy notice</a>.</p></div>
        <p class="form-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>'''


STAR = '<svg class="mq-star" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path fill="currentColor" d="M10.6 2h2.8l-.5 7.2 6.1-3.9 1.4 2.4-6.5 3.3 6.5 3.3-1.4 2.4-6.1-3.9.5 7.2h-2.8l.5-7.2-6.1 3.9-1.4-2.4 6.5-3.3-6.5-3.3 1.4-2.4 6.1 3.9z"/></svg>'

def marquee():
    words = [t for c in CAPABILITIES for t in c['items']]
    seq = ''.join(f'<span class="mq-item">{e(w)}</span>{STAR}' for w in words)
    return f'''<section class="marquee" aria-label="Capabilities">
  <p class="sr-only">Capabilities: {e(", ".join(words))}.</p>
  <div class="mq-track" aria-hidden="true"><div class="mq-run">{seq}</div><div class="mq-run">{seq}</div></div>
</section>'''

# ---------------------------------------------------------------- home
def home():
    b = BUSINESSES
    hero_foot = ''.join(
        f'<a href="{x["url"]}"><span class="n">0{i+1}</span><span><span class="t">{e(x["name"])}</span><br><span class="d">{e(x["full"] if x["name"]!="GC³" else "Capability Center")}</span></span>{ARROW}</a>'
        for i, x in enumerate(b))
    ind_rows = ''.join(
        f'<a class="ind-row{" active" if i==0 else ""}" href="/industries/{x["slug"]}/" data-name="{e(x["short"])}">'
        f'<span class="n">0{i+1}</span><img class="thumb" src="/assets/img/{x["img"]}-xs.webp" width="128" height="128" alt="" loading="lazy" decoding="async">'
        f'<span><span class="t">{e(x["name"])}</span><span class="d">{e(x["desc"])}</span></span>'
        f'<span class="circle-btn">{ARROW}</span></a>' for i, x in enumerate(INDUSTRIES))
    ind_imgs = ''.join(img(x['img'], f'{x["short"]} professional at work', 'on' if i == 0 else '', sizes='(max-width:820px) 0px, 40vw') for i, x in enumerate(INDUSTRIES))
    ind_chips = ''.join(f'<span class="chip{" on" if i == 0 else ""}"><span class="dot"></span><span>{e(x["short"])}</span></span>' for i, x in enumerate(INDUSTRIES))
    acc = ''.join(f'''<article class="acc-panel{" active" if i==0 else ""}">
        {img(c["img"], "", sizes="(max-width:820px) 100vw, 60vw")}<div class="veil"></div>
        <button class="acc-btn" type="button" aria-expanded="{"true" if i==0 else "false"}" aria-controls="acc-{c["slug"]}"><span class="num">0{i+1}</span><span class="vt">{c["name"]}</span><span class="num">+</span></button>
        <div class="acc-body" id="acc-{c["slug"]}">
          <p class="label">0{i+1} — Capability</p>
          <h3 class="h2">{c["name"]}</h3>
          <div class="row"><p>{e(c["desc"])}</p><a class="btn btn-ghost btn-sm" href="/capabilities/{c["slug"]}/">Explore {c["name"].lower()} {ARROW}</a></div>
          <ul>{"".join(f"<li>{e(t)}</li>" for t in c["items"])}</ul>
        </div>
      </article>''' for i, c in enumerate(CAPABILITIES))
    plat_small = ''.join(f'''<a class="pt pt-s edge rv d-{(i%3)+1}" href="/products/{x["slug"]}/">
        <div class="pt-head"><span class="pt-ico">{ICONS[x["icon"]]}</span><span class="chip">{e(x["kind"])}</span></div>
        <h3>{e(x["name"])}</h3><p>{e(x["desc"])}</p></a>''' for i, x in enumerate(PRODUCTS[1:5]))
    portal = PRODUCTS[5]
    toc = ''.join(f'''<li><a href="/insights/{a["slug"]}/"><span class="n">0{i+1}</span>
        <span><span class="t">{e(a["title"])}</span><span class="m">{a["cat"]} · {a["read"]}</span></span>{ARROW}</a></li>''' for i, a in enumerate(ARTICLES[1:5]))
    lead = ARTICLES[0]

    body = f'''
<div class="hx" data-hx><div class="hx-stage">
<section class="hero" aria-labelledby="hero-h">
  <div class="hero-media" aria-hidden="true">
    <img class="hero-earth" src="/assets/img/earth-hero-md.webp" srcset="/assets/img/earth-hero-sm.webp 960w, /assets/img/earth-hero-md.webp 1600w, /assets/img/earth-hero.webp 2560w" sizes="100vw" width="2560" height="1435" alt="" loading="eager" fetchpriority="high" decoding="async">
  </div>
  <div class="hero-shade" aria-hidden="true"></div>
  <p class="hero-coord" aria-hidden="true">HYD <b>17.38°N 78.48°E</b><br>QUANTUM → COSMOS</p>
  <div class="hero-body wrap">
    <div class="hero-copy">
      <p class="label">Quantocos Holdings · Hyderabad → Global</p>
      <h1 id="hero-h" class="display"><span class="ln"><span>Human talent.</span></span><span class="ln"><span>Machine scale.</span></span></h1>
      <p class="lede">A group of capability businesses — delivery pods, a studio, a research lab and an academy — built so enterprises can run with people and AI side by side.</p>
      <div class="hero-actions"><a class="btn btn-gold" href="/gc3/">Build your capability center {ARROW}</a><a class="btn btn-ghost" href="#group">Explore the group</a></div>
    </div>
    <nav class="hero-foot glass edge-top" aria-label="Group businesses">{hero_foot}</nav>
  </div>
</section>
{aperture_block()}
<i class="hx-frame" aria-hidden="true"></i><button class="hx-cue" type="button"><span class="dot"></span>Open the pod view</button>
</div></div>

{marquee()}

<section class="sec rule s-cream dots dots-br" aria-labelledby="rule-h">
  <div class="wrap grid">
    <aside class="rv">
      <p class="label">Operating rule</p>
      <p>The principle every Quantocos business runs on, from the first brief to the hundredth release.</p>
    </aside>
    <div>
      <h2 id="rule-h" class="rule-text rv">Own the standards <span class="pill">{square("team-boardroom")}</span> Own the adapters <span class="pill wide">{square("data-dark")}</span> Own the experience <span class="pill">{square("studio")}</span> <span class="dim">Rent everything else that can be safely rented.</span></h2>
      <div class="rule-notes">
        <div class="note rv d-1"><span class="mono">01 · Standards</span><p>Quality bars, security and brand rules are ours, and never outsourced.</p></div>
        <div class="note rv d-2"><span class="mono">02 · Adapters</span><p>We own the connections between your systems, so tools can change without rework.</p></div>
        <div class="note rv d-3"><span class="mono">03 · Experience</span><p>What your customers and teams touch is designed, built and measured by us.</p></div>
      </div>
    </div>
  </div>
</section>

{stack_block()}

{scatter_block()}

{carousel_block()}

<section class="sec aug s-cream" aria-labelledby="aug-h">
  <div class="wrap">
    <div class="grid">
      <div>
        <p class="label rv">Augmented workforce</p>
        <h2 id="aug-h" class="h2 rv d-1" >People lead.<br>AI multiplies.</h2>
        <p class="lede rv d-2" >Every Quantocos team works with copilots, agents and vision systems. People set direction and own the outcome; machines take the repetition.</p>
        <ol class="aug-list rv d-3">
          <li><span class="mono">01</span><div><h3>See more</h3><p>Computer vision turns cameras into counts, checks and alerts.</p></div></li>
          <li><span class="mono">02</span><div><h3>Decide faster</h3><p>Agents prepare the research; specialists make the call.</p></div></li>
          <li><span class="mono">03</span><div><h3>Ship more</h3><p>Production scales without adding layers of management.</p></div></li>
        </ol>
      </div>
      <figure class="vision rv d-1" aria-label="Engineer on a factory floor with computer-vision annotations">
        {img("ai-workforce", "Engineer reviewing a tablet on a modern factory floor beside a robotic arm", sizes="(max-width:820px) 100vw, 54vw")}
        <div class="cv-box" id="cv-eng" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="tag">OPERATOR · 0.98</span></div>
        <div class="cv-box soft" id="cv-arm" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="tag">ROBOT ARM · 0.96</span></div>
        <div class="cv-box soft" id="cv-tab" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="tag">TABLET</span></div>
        <figcaption class="telemetry glass edge-top" aria-hidden="true">
          <div class="row"><span class="mono">Pod Delta · Live</span><span class="chip"><span class="dot"></span>On track</span></div>
          <div class="row"><span>Inspection coverage</span><b>86%</b></div><div class="bar"><i class="w86"></i></div>
          <div class="row"><span>Tasks automated</span><b>58%</b></div><div class="bar"><i class="w58"></i></div>
        </figcaption>
      </figure>
    </div>
    <dl class="stats">
      <div class="stat rv"><dt class="sr-only">Delivery</dt><dd class="v">24/7</dd><dd><p>Follow-the-sun delivery from Hyderabad.</p></dd></div>
      <div class="stat rv d-1"><dt class="sr-only">Pod types</dt><dd class="v">6</dd><dd><p>Pod types: three with published prices, three scoped.</p></dd></div>
      <div class="stat rv d-2"><dt class="sr-only">Mobilisation</dt><dd class="v">72<small>h</small></dd><dd><p>Typical time to mobilise a pod after sign-off.</p></dd></div>
      <div class="stat rv d-3"><dt class="sr-only">Platforms</dt><dd class="v">6</dd><dd><p>Group platforms underneath the delivery.</p></dd></div>
    </dl>
  </div>
</section>

{bento_block()}

<section class="sec caps s-cream" aria-labelledby="caps-h">
  <div class="wrap">
    <div class="head-split">
      <div class="rv"><p class="label">Capabilities</p><h2 id="caps-h" class="h2" >Four disciplines.<br>One team.</h2></div>
      <p class="lede rv d-1">Creative, development, technology and strategy, staffed together so nothing is lost between hand-offs.</p>
    </div>
    <div class="acc rv" data-acc>{acc}</div>
  </div>
</section>

<section class="sec platforms s-void dots dots-bl" aria-labelledby="plat-h">
  <div class="wrap">
    <div class="head-stack">
      <p class="label rv">Products</p>
      <h2 id="plat-h" class="h2 rv d-1" >The platforms under<br>everything we deliver.</h2>
    </div>
    <div class="p-bento">
      <a class="pt pt-apara edge rv" href="/products/apara/">
        {img("data-dark", "", sizes="(max-width:1024px) 100vw, 50vw")}<div class="veil"></div>
        <div class="pt-head"><span class="pt-ico">{ICONS["cloud"]}</span><span class="chip"><span class="dot"></span>Early access · 2027</span></div>
        <p class="mono soft">{PRODUCTS[0]["kind"]}</p>
        <h3>{PRODUCTS[0]["name"]}</h3>
        <p>{e(PRODUCTS[0]["desc"])}</p>
      </a>
      {plat_small}
      <a class="pt pt-w edge rv" href="/products/{portal["slug"]}/">
        <span class="pt-ico">{ICONS[portal["icon"]]}</span><h3>{e(portal["name"])}</h3><p>{e(portal["desc"])}</p><span class="chip">{e(portal["kind"])}</span><span class="link-arrow">Explore the portal {ARROW}</span>
      </a>
    </div>
  </div>
</section>

{calc_block()}

{brief_block()}

{gravity_block()}

{zoom_block()}

<section class="sec insights s-cream" aria-labelledby="ins-h">
  <div class="wrap">
    <div class="head-split">
      <div class="rv"><p class="label">Insights</p><h2 id="ins-h" class="h2" >Thinking from<br>the work.</h2></div>
      <a class="link-arrow rv d-1" href="/insights/">All insights {ARROW}</a>
    </div>
    <div class="mag">
      <a class="story edge rv" href="/insights/{lead["slug"]}/">
        {img(lead["img"], "Aerial view of a logistics yard at dusk", sizes="(max-width:820px) 100vw, 55vw")}
        <div class="cv-box soft" id="cv-yard" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="tag">TRUCK · 0.97</span></div>
        <div class="veil"></div>
        <div class="body"><div class="meta"><span class="chip">{lead["cat"]}</span><span class="chip">{lead["read"]}</span></div>
          <h3>{e(lead["title"])}</h3><p class="muted">{e(lead["desc"])}</p></div>
      </a>
      <ol class="toc rv d-1">{toc}</ol>
    </div>
  </div>
</section>

{reach_block()}

{faq_block(FAQ)}

{contact_block()}

{gates_block()}

{section_rail()}

'''
    page('/', 'Quantocos — Human talent. Machine scale.',
         'Quantocos Holdings is a Hyderabad-based group of capability businesses: GC³ delivery pods, Pixerio studio, QRL Research Labs and CECL Academy, built for enterprises running people and AI side by side.',
         body, extra_ld=[faq_ld(FAQ)], image='earth-hero')

# ---------------------------------------------------------------- inner templates
def p_hero(crumbs, label, title, lede, image, alt, actions=True):
    act = f'<div class="hero-actions"><a class="btn btn-gold" href="/contact/">Talk to us {ARROW}</a><a class="btn btn-ghost" href="/gc3/">See GC³ pods</a></div>' if actions else ''
    return f'''<section class="p-hero" aria-labelledby="ph">
  {img(image, alt, sizes="100vw", eager=True)}<div class="shade" aria-hidden="true"></div>
  <div class="wrap"><div class="copy">{crumbs_html(crumbs)}<p class="label">{e(label)}</p><h1 id="ph" class="h1">{title}</h1><p class="lede">{e(lede)}</p>{act}</div></div>
</section>'''

def cards(items, surface='s-cream', title='', label='', lede=''):
    head = f'<div class="head-split"><div class="rv"><p class="label">{e(label)}</p><h2 class="h2">{title}</h2></div><p class="lede rv d-1">{e(lede)}</p></div>' if title else ''
    cs = ''
    for i, it in enumerate(items):
        if it.get('img'):
            cs += f'''<a class="card img edge rv d-{(i%3)+1}" href="{it["href"]}">{img(it["img"], "", sizes="(max-width:768px) 100vw, 33vw")}<div class="veil"></div>
              <div class="in"><span class="chip">{e(it.get("tag","0"+str(i+1)))}</span><h3>{e(it["name"])}</h3><p>{e(it["desc"])}</p></div></a>'''
        else:
            icon = f'<span class="pt-ico">{ICONS[it["icon"]]}</span>' if it.get('icon') else f'<span class="n">0{i+1}</span>'
            link = f'<span class="link-arrow">Learn more {ARROW}</span>' if it.get('href') else ''
            tagopen = f'<a class="card edge rv d-{(i%3)+1}" href="{it["href"]}">' if it.get('href') else f'<div class="card rv d-{(i%3)+1}">'
            tagclose = '</a>' if it.get('href') else '</div>'
            cs += f'{tagopen}{icon}<h3>{e(it["name"])}</h3><p>{e(it["desc"])}</p>{link}{tagclose}'
    return f'<section class="sec {surface}"><div class="wrap">{head}<div class="cards">{cs}</div></div></section>'

def split(surface, label, title, text, image, alt, flip=False, link=None):
    media = f'<div class="media rv">{img(image, alt, sizes="(max-width:820px) 100vw, 50vw")}</div>'
    lk = f'<a class="link-arrow" href="{link[0]}">{e(link[1])} {ARROW}</a>' if link else ''
    copy = f'<div class="rv d-1"><p class="label">{e(label)}</p><h2 class="h2" style-none>{title}</h2><p class="lede">{e(text)}</p>{lk}</div>'.replace(' style-none', '')
    inner = copy + media if flip else media + copy
    return f'<section class="sec {surface}"><div class="wrap split">{inner}</div></section>'

def steps_block(surface='s-cream', title='How we engage.'):
    st = [('Discover', 'A focused call to understand the outcome, the constraints and the team you have.'),
          ('Shape', 'We propose the pod or programme, the standards it follows and how success is measured.'),
          ('Mobilise', 'Your team is assembled, onboarded to your tools and working within days.'),
          ('Scale', 'Add pods, disciplines or platforms as the work proves itself.')]
    s = ''.join(f'<div class="step rv d-{i%4+1}"><span class="mono">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(st))
    return f'<section class="sec {surface}"><div class="wrap"><div class="head-stack"><p class="label rv">Engagement</p><h2 class="h2 rv d-1">{title}</h2></div><div class="steps">{s}</div></div></section>'

def cta_band(surface='s-void'):
    return f'''<section class="sec {surface} same dots dots-bl"><div class="wrap"><div class="cta-band glass edge-top rv">
  <div><p class="label">Next step</p><h2 class="h2">Start with one pod.<br>Grow into a center.</h2></div>
  <div class="hero-actions"><a class="btn btn-gold" href="/contact/">Talk to us {ARROW}</a><a class="btn btn-ghost" href="/gc3/">Pods &amp; pricing</a></div>
</div></div></section>'''

def detail(section_path, section_name, item, label, image, bullets, related, alt):
    crumbs = [('/', 'Home'), (f'/{section_path}/', section_name), (f'/{section_path}/{item["slug"]}/', item['name'])]
    pts = [dict(name=t, desc=d, icon=None) for t, d in bullets]
    rel = [dict(name=r['name'], desc=r['desc'], href=r['href'], icon=r.get('icon'), img=r.get('img')) for r in related]
    body = (p_hero(crumbs, label, e(item['name']), item['desc'], image, alt)
            + cards(pts, 's-cream', 'What we bring.', 'Approach', 'Focused, measurable and designed to keep your people in control.')
            + split('s-void', 'In practice', 'Built with your team, not around it.',
                    'Every engagement is staffed with specialists who learn your standards first, then use AI to move faster inside them.',
                    'team-boardroom', 'Leadership team in discussion around a boardroom table', flip=True, link=('/contact/', 'Talk to a partner'))
            + steps_block('s-cream')
            + cards(rel, 's-void', 'Related.', 'Explore', 'More from across the group.')
            + cta_band())
    page(f'/{section_path}/{item["slug"]}/', item['name'], item['desc'], body, crumbs=crumbs, image=image)

def generic_bullets(name):
    return [(f'{name} strategy', 'A clear view of where value is, sized and sequenced.'),
            ('Design & build', 'Specialist teams that ship working software and content.'),
            ('Run & improve', 'Ongoing operation with measured, visible progress.')]

def section_index(path, name, label, title, lede, image, alt, items, extra=''):
    crumbs = [('/', 'Home'), (f'/{path}/', name)]
    body = (p_hero(crumbs, label, title, lede, image, alt)
            + cards(items, 's-cream', f'Explore {name.lower()}.', name, lede)
            + extra + cta_band())
    page(f'/{path}/', name, lede, body, crumbs=crumbs, image=image)

# ---------------------------------------------------------------- section templates
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'inner.py'), encoding='utf-8').read(), 'inner.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sections.py'), encoding='utf-8').read(), 'sections.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'features.py'), encoding='utf-8').read(), 'features.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'extras.py'), encoding='utf-8').read(), 'extras.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes.py'), encoding='utf-8').read(), 'scenes.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'motion.py'), encoding='utf-8').read(), 'motion.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'studio.py'), encoding='utf-8').read(), 'studio.py', 'exec'))
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'play.py'), encoding='utf-8').read(), 'play.py', 'exec'))

# ---------------------------------------------------------------- build
def build():
    shrink()
    load_dims()
    home()

    build_sections()  # six distinct section templates — see _src/sections.py

    # GC³
    gc3_faq = [
        ('What is a GC³ pod?', 'A dedicated, multi-skilled team that works inside your tools and standards, on a monthly subscription.'),
        ('Can we change pods later?', 'Yes. Pods can be upgraded, combined or paused at the end of any monthly cycle.'),
        ('What is a credit?', FAQ_FLAT['What is a credit?']),
        ('Where is the team based?', 'Pods are led from Hyderabad, India, with overlap hours agreed for your time zone.'),
        ('How do we manage the work?', 'Through the GC³ Portal: briefs, sprints, approvals and assets in one place.'),
    ]
    pods = ''.join(f'''<div class="pod{" feat edge lit" if p.get("feat") else ""} rv d-{i%4+1}">
        <div><p class="label bare">{"Most chosen" if p.get("feat") else "Pod"}</p><h3>{p["name"]}</h3></div>
        <p class="price">{p["price"]}<small>{p["note"]}</small></p><p class="muted">{e(p["desc"])}</p>
        <ul>{"".join(f"<li>{CHECK}<span>{e(t)}</span></li>" for t in p["items"])}</ul>
        <a class="btn {"btn-gold" if p["name"]!="Custom" else "btn-ghost"}" href="/book/">{"Start this pod" if p["name"]!="Custom" else "Scope a center"} {ARROW}</a></div>''' for i, p in enumerate(GC3_PODS))
    crumbs = [('/', 'Home'), ('/gc3/', 'GC³')]
    body = (with_dial(p_hero(crumbs, 'GC³ · Global Cloud Capability Center', 'Your own capability<br>center, by the month.',
                   'Dedicated creative, digital and strategy pods that work as an extension of your team.', 'delivery', 'Delivery team working at dusk'), 'gc3')
            + subnav([('pods', 'Pods'), ('calculator', 'Calculator'), ('gates', 'Gates'), ('month', 'Rhythm'), ('compare', 'Compare'), ('pilot', 'Pilot')], '/book/', 'Book a call')
            + f'<section class="sec s-void" id="pods"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Pods &amp; pricing</p><h2 class="h2">Pick a pod.<br>Scale when ready.</h2></div><p class="lede rv d-1">Monthly subscriptions in USD. No long lock-ins; change pods at the end of any cycle.</p></div><div class="pods">{pods}</div></div></section>'
            + bento_block() + calc_block() + gates_block() + month_block() + compare_block() + pilot_block()
            + faq_block(gc3_faq, 's-void', 'GC³, explained.')
            + steps_block('s-cream') + cta_x('Start with one pod.<br>Grow into a center.', 'Bring one real brief. We map it to a pod and return a written scope.'))
    offers = [{'@type': 'Offer', 'name': f'GC³ {p["name"]} pod', 'price': p['price'].replace('$', '').replace(',', ''), 'priceCurrency': 'USD'} for p in GC3_PODS if p['price'].startswith('$')]
    page('/gc3/', 'GC³ — Global Cloud Capability Center', 'Dedicated creative, digital and strategy pods from $3,000 per month. Built and run from Hyderabad for teams worldwide.',
         body, crumbs=crumbs, image='delivery',
         extra_ld=[faq_ld(gc3_faq), {'@type': 'Service', 'name': 'GC³ Global Cloud Capability Center', 'provider': {'@id': f'{BASE}/#org'}, 'offers': offers}])

    build_features()
    build_extras()

    # Contact
    crumbs = [('/', 'Home'), ('/contact/', 'Contact')]
    page('/contact/', 'Contact', 'Talk to Quantocos about delivery pods, creative, AI and computer vision, or partnership and careers.',
         p_hero(crumbs, 'Contact', 'Talk to a partner.', 'Tell us what you are building. We reply within one business day.', 'team-boardroom', 'Leadership team in a boardroom', actions=False)
         + contact_block('Start a', 'conversation.').replace('</div>\n      </div>\n      <form', '</div>' + brief_card() + '\n      </div>\n      <form', 1) + contact_next(), crumbs=crumbs, image='team-boardroom')

    # Legal
    for slug, name in [('privacy', 'Privacy notice'), ('terms', 'Terms of use'), ('cookies', 'Cookie notice'), ('accessibility', 'Accessibility')]:
        crumbs = [('/', 'Home'), (f'/{slug}/', name)]
        body = f'''<section class="sec s-cream"><div class="wrap"><div class="head-stack" ><br><br>{crumbs_html(crumbs)}<h1 class="h1">{name}</h1>
          <p class="lede">[PLACEHOLDER] Legal text to be supplied and reviewed by counsel before launch. This site sets no tracking cookies.</p></div></div></section>'''
        page(f'/{slug}/', name, f'{name} for quantocos.com.', body, crumbs=crumbs)

    # 404
    nf = nf_block()
    page('/404/', 'Page not found', 'This page could not be found.', nf)
    shutil.copy(os.path.join(OUT, '404', 'index.html'), os.path.join(OUT, '404.html')); shutil.rmtree(os.path.join(OUT, '404'))
    SITEMAP.remove('/404/')

    write_meta()
    write_search()
    print(f'built {len(SITEMAP)} pages')

def write_meta():
    urls = ''.join(f'<url><loc>{BASE}{p}</loc><lastmod>{TODAY}</lastmod>'
                   f'<xhtml:link rel="alternate" hreflang="en-US" href="{BASE}{p}"/><xhtml:link rel="alternate" hreflang="x-default" href="{BASE}{p}"/></url>\n' for p in SITEMAP)
    w = lambda name, txt: open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(txt)
    w('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
    w('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
    os.makedirs(os.path.join(OUT, '.well-known'), exist_ok=True)
    w('.well-known/security.txt', f'Contact: mailto:security@quantocos.example\nExpires: 2027-12-31T00:00:00.000Z\nPreferred-Languages: en\nCanonical: {BASE}/.well-known/security.txt\n')
    llms = [f'# Quantocos\n\n> Quantocos Holdings India Pvt Ltd is a Hyderabad-based group of capability businesses for enterprises that run people and AI side by side. Operating rule: own the standards, own the adapters, own the experience; rent everything else that can be safely rented.\n',
            '## The group\n' + ''.join(f'- [{b["full"]}]({BASE}{b["url"]}): {b["desc"]}\n' for b in BUSINESSES),
            '\n## GC³ pods (monthly, USD)\n' + ''.join(f'- {p["name"]}: {p["price"]}{p["note"]} — {p["desc"]}\n' for p in GC3_PODS),
            f'\n## GC³ credits and pilot\n- One credit is $25 of published catalogue work. Pools: Creative 120, Digital 240, Strategy 360 credits a month.\n- [Pilot Sprint]({BASE}/gc3/pilot/): $1,500 for 60 credits over 14 days, credited against the first month if you subscribe within 14 days.\n- [Credit calculator]({BASE}/gc3/calculator/) · [How it works]({BASE}/gc3/how-it-works/) · [Compare]({BASE}/gc3/compare/) · [Trust]({BASE}/trust/) · [Questions]({BASE}/faq/) · [Book]({BASE}/book/)\n',
            '\n## Capabilities\n' + ''.join(f'- [{c["name"]}]({BASE}/capabilities/{c["slug"]}/): {c["desc"]}\n' for c in CAPABILITIES),
            '\n## Solutions\n' + ''.join(f'- [{s["name"]}]({BASE}/solutions/{s["slug"]}/): {s["desc"]}\n' for s in SOLUTIONS),
            '\n## Industries\n' + ''.join(f'- [{i["name"]}]({BASE}/industries/{i["slug"]}/): {i["desc"]}\n' for i in INDUSTRIES),
            '\n## Products (early access 2027)\n' + ''.join(f'- [{x["name"]}]({BASE}/products/{x["slug"]}/): {x["kind"]}. {x["desc"]}\n' for x in PRODUCTS),
            '\n## FAQ\n' + ''.join(f'- {q} {a}\n' for q, a in FAQ),
            f'\n## Contact\n- {BASE}/contact/\n- {EMAIL}\n']
    w('llms.txt', ''.join(llms))
    relay_origin = RELAY.split('/lead')[0]
    w('_headers', f'''/*
  Content-Security-Policy: default-src 'none'; script-src 'self' 'inline-speculation-rules'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self' {relay_origin}; form-action 'self' {relay_origin}; base-uri 'none'; frame-ancestors 'none'; manifest-src 'self'
  Strict-Transport-Security: max-age=63072000; includeSubDomains; preload
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), interest-cohort=()
  Cross-Origin-Opener-Policy: same-origin
  Speculation-Rules: "/speculation.json"
/speculation.json
  Content-Type: application/speculationrules+json
/assets/*
  Cache-Control: public, max-age=31536000, immutable
''')

if __name__ == '__main__':
    build()
