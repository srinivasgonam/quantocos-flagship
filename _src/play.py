# Sixth feature set: one working demo for each page that had none. Executed in build.py's namespace after studio.py.
# Ideas studied: React Bits (Agent Gate, Variable Proximity, Stepper, Counter), Watermelon UI (card swipe, shuffle pinned item, knob slider,
# inline toast), 21st.dev (Animated Beam, Glyph Mound), Kokonut UI (card flip), getlayers.ai and MotionSites (exploded layers). Code written for this site.

def _try(label, title, lede, inner, note, surface='s-cream same', sid='try'):
    return f'''<section class="sec {surface} lab" id="{sid}" aria-labelledby="{sid}-h"><div class="wrap">{fx_head(label, title, lede, sid + "-h")}
    <div class="lab-b rv">{inner}<p class="footnote">{note}</p></div></div></section>'''

_seg = lambda attr, items, name, on=0: f'<div class="lab-seg" role="group" aria-label="{name}">' + ''.join(f'<button type="button" data-{attr}="{e(v)}" aria-pressed="{"true" if i == on else "false"}">{e(t)}</button>' for i, (v, t) in enumerate(items)) + '</div>'


def biz_play(slug):
    return {'qrl': _play_qrl, 'pixerio': _play_pixerio, 'cecl': _play_cecl}[slug]()

def _play_qrl():
    names = ['Circle', 'Square', 'Triangle', 'Star', 'Heart', 'Tick']
    return _try('Try it', 'Draw something.<br>We’ll guess it.', 'Sketch one of six shapes with a mouse or finger. The matcher tells you how sure it is, and says so when it is not.',
        f'''<div class="sk" data-sketch><div class="sk-p"><canvas width="720" height="540" aria-label="Drawing area"></canvas><p class="sk-h" aria-hidden="true">Draw here</p><button type="button" class="btn btn-ghost" data-sk-clear>Clear</button></div>
        <div class="sk-s"><p class="bb3-v" role="status" data-sk-say>Waiting for a line.</p><ul>{"".join(f"<li data-s={chr(34)}{n}{chr(34)}><button type={chr(34)}button{chr(34)} aria-label={chr(34)}Draw a {n.lower()} for me{chr(34)}>{n}</button><i></i><b>0%</b></li>" for n in names)}</ul><p class="sk-t">Tap a name and it will be drawn for you.</p></div></div>''',
        'A small shape matcher that runs in your browser, not one of our research models. Your drawing is never sent anywhere.')

def _play_pixerio():
    return _try('Try it', 'One message,<br>every format.', 'Type a line, then switch format. The layout is redrawn for each one, not just cropped.',
        f'''<div class="fm" data-formats><div class="fm-c"><div class="fm-i"><label for="fm-t">Your line</label><input id="fm-t" type="text" maxlength="46" value="Fresh every morning." autocomplete="off"></div>
        {_seg("f", [("1/1", "Post"), ("9/16", "Story"), ("16/9", "Screen"), ("4/1", "Banner")], "Format")}{_seg("m", [("night", "Night"), ("day", "Day"), ("bold", "Bold")], "Mood")}</div>
        <div class="fm-s"><div class="fm-a" data-m="night">{img("studio", "", sizes="600px")}<p>Fresh every morning.</p><span>Your brand</span></div></div></div>''', 'A layout sketch to show the idea. Finished work is designed by people.')

TASKS = [('Draft ten subject lines for a newsletter', 'ai', 'Cheap to try and quick to check.'), ('Approve the final price on a contract', 'person', 'It binds the company, so it needs a named owner.'),
         ('Tag 5,000 product photos by colour', 'ai', 'Repetitive work, with a sample checked by a person.'), ('Tell a customer their claim is refused', 'person', 'They may ask why, and they deserve a real answer.'),
         ('Summarise a two-hour meeting', 'ai', 'Someone who was there should still read it.'), ('Choose who gets the job', 'person', 'It changes someone’s life. AI can organise the notes.')]
def _play_cecl():
    li = ''.join(f'<li data-a="{a}" data-w="{e(w)}"><span>{i+1} of {len(TASKS)}</span><p>{e(t)}</p></li>' for i, (t, a, w) in enumerate(TASKS))
    return _try('Two-minute exercise', 'Hand it over,<br>or keep it?', 'Six everyday tasks. Swipe each card, or use the buttons: AI can draft it, or a person must decide it.',
        f'''<div class="cq" data-swipe><ul class="cq-d">{li}</ul><div class="cq-s"><p class="bb3-v" data-cq-v>What would you do?</p><p role="status" data-cq-w>There is a short reason after each answer.</p>
        <div class="cq-b"><button type="button" class="btn btn-ghost" data-pick="ai">AI drafts it</button><button type="button" class="btn btn-gold" data-pick="person">A person decides</button></div><ol aria-hidden="true">{"<li></li>" * len(TASKS)}</ol></div></div>''', 'A sample exercise with our own view of the answers, not an assessment.')


ROUTES = [('Launch a campaign', [('pulsar', 'plans the channels, budget and calendar.'), ('qore', 'finds the approved claims and brand rules.'), ('april', 'runs the drafting agents and waits for sign-off.'), ('gc3-portal', 'collects your comments and releases the files.')]),
          ('Answer a hard question', [('gc3-portal', 'receives the question from your team.'), ('qore', 'searches your sources and cites each one.'), ('april', 'asks a named expert to approve the answer.')]),
          ('Bring in a partner', [('artus', 'invites, verifies and activates the partner.'), ('qore', 'shares only what they are allowed to see.'), ('pulsar', 'adds them to the shared campaign plan.'), ('artus', 'tracks commitments against delivery.')])]
_POS = {'pulsar': (17, 20), 'qore': (50, 12), 'april': (83, 20), 'artus': (17, 62), 'gc3-portal': (83, 62), 'apara': (50, 87)}
def map_block():
    P = {p['slug']: p for p in PRODUCTS}
    nodes = ''.join(f'<li class="mp-{s}" data-n="{s}" data-x="{x}" data-y="{y}"><a href="/products/{s}/"><i aria-hidden="true">{ICONS[P[s]["icon"]]}</i><span class="nm">{e(P[s]["name"])}</span></a></li>' for s, (x, y) in _POS.items())
    ol = ''.join(f'<ol data-r="{i}"{"" if i == 0 else " hidden"} aria-label="{e(t)}">' + ''.join(f'<li data-n="{s}"><b>{e(P[s]["name"])}</b> {e(x)}</li>' for s, x in st) + '</ol>' for i, (t, st) in enumerate(ROUTES))
    return _try('How they connect', 'Six platforms,<br>one conversation.', 'Pick a job and follow it from platform to platform. APARA runs underneath every step.',
        f'<div class="mp" data-map><div>{_seg("go", [(str(i), t) for i, (t, _) in enumerate(ROUTES)], "Job")}{ol}</div><ul class="mp-m">{nodes}</ul></div>', 'Planned behaviour for early access in 2027.', 's-cream', 'connected')

LAYERS = [('Where people work', ['pulsar', 'artus', 'gc3-portal']), ('What thinks and remembers', ['april', 'qore']), ('What everything runs on', ['apara'])]
def layer_block(slug):
    P = {p['slug']: p for p in PRODUCTS}
    pl = ''
    for i, (t, ss) in enumerate(LAYERS):
        pl += f'<li class="ly-{i}{" me" if slug in ss else ""}"><p>{t}</p><div>' + ''.join((f'<b aria-current="true">{e(P[s]["name"])}</b>' if s == slug else f'<a href="/products/{s}/">{e(P[s]["name"])}</a>') for s in ss) + '</div></li>'
    lay = next(i for i, (_, ss) in enumerate(LAYERS) if slug in ss)
    say = ['It is one of the places people open every day. The layers below do the remembering and the running.', 'It sits in the middle: tools above ask it for help, and the cloud layer below keeps it running.', 'It is the ground floor. Every other platform is built on it, so each one inherits the same rules.'][lay]
    return f'''<section class="sec s-cream same ly" id="stack" aria-labelledby="stack-h"><div class="wrap ly-g"><div class="rv"><p class="label">The stack</p><h2 class="h2" id="stack-h">Where {e(P[slug]["name"])} sits.</h2><p class="lede">{say}</p></div>
      <div class="ly-b" data-layers><ul>{pl}</ul></div></div></section>'''


ENJOY = [('Drawing interfaces', '0'), ('Writing code', '1 2'), ('Talking to clients', '3'), ('Teaching people', '4'), ('Testing ideas', '0 2'), ('Planning a month', '3'), ('Working with AI models', '2 1'), ('Explaining things simply', '4 3 0')]
def role_finder():
    t = ''.join(f'<button type="button" data-en="{r}" aria-pressed="false">{e(n)}</button>' for n, r in ENJOY)
    li = ''.join(f'<li data-i="{i}"><a href="#connect" data-role="{e(r)}"><b>{e(r)}</b><span>{e(tm)} · {e(l)}</span><i></i></a></li>' for i, (r, tm, l) in enumerate(ROLES))
    return _try('Role finder', 'Start with what<br>you enjoy.', 'Choose as many as you like. The closest roles move to the top.', f'<div class="rf" data-roles><div class="rf-t" role="group" aria-label="What you enjoy">{t}</div><div><p role="status" data-rf-say>Nothing chosen yet, so roles are in no special order.</p><ul>{li}</ul></div></div>', 'A quick guide. If none of these fit, introduce yourself anyway.')

def press_kit():
    short = 'Quantocos Holdings India Pvt Ltd is a group of four capability businesses under one standard, headquartered in Hyderabad.'
    long = short + ' The group is made up of ' + ', '.join(b['full'] for b in BUSINESSES[:-1]) + ' and ' + BUSINESSES[-1]['full'] + '. ' + ' '.join(b['full'] + ': ' + b['desc'][0].lower() + b['desc'][1:] for b in BUSINESSES)
    sw = ''.join(f'<li><button type="button" class="pk-{n.lower()}" data-hex="{h}"><b>{n}</b><span>{h}</span></button></li>' for n, h in [('Void', '#080B12'), ('Cream', '#FAF8F2'), ('Teal', '#2DD4BF'), ('Green', '#86EFAC'), ('Gold', '#F2D582'), ('Orange', '#FB923C'), ('Coral', '#F87171')])
    logos = ''.join(f'<li class="{c}"><img src="/assets/img/{f}" alt="{t}" width="{w}" height="{h}" loading="lazy"><a href="/assets/img/{f}" download>Download <span class="sr-only">{t}</span>PNG</a></li>' for c, f, t, w, h in [('on-d', 'wordmark-white.png', 'Quantocos wordmark for dark backgrounds', 520, 103), ('on-l', 'wordmark-dark.png', 'Quantocos wordmark for light backgrounds', 520, 103), ('on-d q', 'q-mark-512.png', 'Quantocos Q mark', 512, 512)])
    return _try('Press kit', 'Everything you need<br>to write about us.', 'Copy the description, take a logo, or tap a colour to copy its code.',
        f'''<div class="pk" data-press><div class="pk-t">{_seg("len", [("s", "Short"), ("l", "Long")], "Description length")}<p data-v="s">{e(short)}</p><p data-v="l" hidden>{e(long)}</p><button type="button" class="btn btn-gold" data-pk-copy>Copy text</button></div>
        <ul class="pk-l">{logos}</ul><ul class="pk-c">{sw}</ul><p class="sr-only" role="status" data-pk-say></p></div>''', 'Please keep the logo in these colours and leave clear space around it.', sid='press-kit')

def flash_block():
    t, x, _ = GLOSSARY[6]
    return _try('Practise', 'Learn them<br>in two minutes.', 'Read the term, say what it means, then turn the card over.',
        f'''<div class="fc" data-cards><button type="button" class="fc-c" aria-live="polite"><span class="fc-f"><small>Term</small><b>{e(t)}</b></span><span class="fc-k"><small>Meaning</small><em>{e(x)}</em></span></button>
        <div class="fc-s"><p class="bb3-v" data-fc-n>{len(GLOSSARY)} cards left</p><i class="fc-p"></i><div class="cq-b"><button type="button" class="btn btn-ghost" data-fc="again">Show it again later</button><button type="button" class="btn btn-gold" data-fc="ok">I knew it</button></div></div></div>''', 'Every definition comes from the list above.', sid='practise')

ASKS = [('Read the brand guidelines', 'Already in scope, so it goes ahead and is logged.', '0', '', ''), ('Draft three versions of the page', 'Inside the brief, so it goes ahead and is logged.', '0', '', ''),
        ('Share a draft with an outside reviewer', 'This leaves the pod, so it needs a yes.', '1', 'Shared with one reviewer.', 'Kept inside the pod.'), ('Publish the page', 'This is public, so it needs a yes.', '1', 'Published, with your name on the approval.', 'Saved as a draft. Nothing went live.')]
def gate_play():
    li = ''.join(f'<li data-g="{g}" data-y="{e(y)}" data-n="{e(n)}"><b>{e(t)}</b><span>{e(w)}</span></li>' for t, w, g, y, n in ASKS)
    return _try('Try it', 'The agent asks.<br>You decide.', 'Watch an agent work through a small job. Routine steps go ahead. Sensitive ones stop and wait for you.',
        f'''<div class="ag" data-agent><ol>{li}</ol><div class="ag-l"><div class="ag-h"><b>Activity log</b><button type="button" class="link-arrow" data-ag-again hidden>Run it again</button></div><ul role="log" aria-live="polite"></ul></div></div>''', 'An illustration of the approval rule, not a recording of a live system.', sid='agent')

OPTS = ['Freelancer', 'Agency', 'In-house hire', 'GC³ pod']
NEEDS = [('It is one small job', '3 1 0 1'), ('We need several skills every month', '0 2 1 3'), ('We need a known monthly cost', '1 1 3 3'), ('Someone must be in the business every day', '0 1 3 2'), ('We are buying media at scale', '0 3 1 0'), ('It has to start soon', '3 2 0 2')]
def fit_block():
    q = ''.join(f'<div class="cw-q"><label for="cw-{i}">{e(t)}</label><input id="cw-{i}" type="range" min="0" max="3" value="0" step="1" data-w="{w}" aria-valuetext="Not important"><output for="cw-{i}">Not important</output></div>' for i, (t, w) in enumerate(NEEDS))
    li = ''.join(f'<li data-i="{i}"><b>{e(o)}</b><i></i><span>0%</span></li>' for i, o in enumerate(OPTS))
    return _try('Which one fits', 'Say what matters.<br>See what suits.', 'Move the sliders that apply to you. The answer is often not a pod, and that is fine.', f'<div class="cw" data-fit><div>{q}</div><div class="cw-r"><p class="bb3-v" role="status" data-cw-v>Move a slider.</p><ul>{li}</ul></div></div>', 'Scores are our own judgement of typical cases, not survey data.', sid='fit')

def reading_block():
    li = ''.join(f'<li data-m="{re.match(r"[0-9]+", str(a["read"]))[0]}"><a href="/insights/{a["slug"]}/">{square(a["img"])}<b>{e(a["title"])}</b><span>{re.match(r"[0-9]+", str(a["read"]))[0]} min</span></a></li>' for a in ARTICLES)
    tot = sum(int(re.match(r'[0-9]+', str(a['read']))[0]) for a in ARTICLES)
    lo = min(int(re.match(r'[0-9]+', str(a['read']))[0]) for a in ARTICLES)
    return _try('Reading list', 'How long<br>have you got?', 'Set the time and we will fill it.', f'<div class="rp" data-reading><div class="rp-c"><p class="bb3-v"><output for="rp-r" data-rp-m>{tot}</output> minutes</p><label class="sr-only" for="rp-r">Minutes you have</label><input id="rp-r" type="range" min="{lo}" max="{tot}" value="{tot}"><p role="status" data-rp-say></p></div><ul>{li}</ul></div>', 'Reading times are estimates.', sid='reading')
