# Fourth feature set, site-wide: "up next" band and lit footer on every page, light ribbons, approval flows, departures boards,
# gravity picker, bent reel, dot-to-photo images, particle 404, quote copier. Executed in build.py's namespace after scenes.py.
# Ideas studied: getlayers.ai (Departure Board, Curve Reel, Physics Drop, Light Veils, Dither Reveal, Particle Type, Cards Cascade),
# Kokonut UI (Particle Button, Marker Text), Watermelon UI (Bento 01 workflow), 21st.dev (Physics Tags, Arc Gallery, Wordmark Reveal Footer).

# ---------------------------------------------------------------- up next, on every page
def _next_map():
    I = [('/industries/', 'Industries', 'ind-manufacturing')] + [(f'/industries/{x["slug"]}/', x['name'], x['img']) for x in INDUSTRIES]
    C = [('/capabilities/', 'Capabilities', 'studio')] + [(f'/capabilities/{x["slug"]}/', x['name'], x['img']) for x in CAPABILITIES]
    S = [('/solutions/', 'Solutions', 'ai-workforce')] + [(f'/solutions/{x["slug"]}/', x['name'], x['img']) for x in SOLUTIONS]
    P = [('/products/', 'Products', 'data-dark')] + [(f'/products/{x["slug"]}/', f'{x["name"]}, {x["kind"].lower() if x["kind"] != "Ecosystem OS" else "ecosystem OS"}', im) for x, im in zip(PRODUCTS, ('data-dark', 'team-boardroom', 'ai-workforce', 'studio', 'academy', 'delivery'))]
    N = [('/insights/', 'Insights', 'team-boardroom')] + [(f'/insights/{x["slug"]}/', x['title'], x['img']) for x in ARTICLES]
    L = [('/insights/blog/', 'Blog', 'studio'), ('/insights/research/', 'Research', 'lab'), ('/insights/case-studies/', 'Case studies', 'delivery'), ('/insights/events/', 'Events', 'academy')]
    O = [('/company/', 'Company', 'team-boardroom'), ('/company/about/', 'About the group', 'delivery'), ('/company/careers/', 'Careers', 'studio'), ('/company/partners/', 'Partners', 'team-boardroom'), ('/company/newsroom/', 'Newsroom', 'vision-aerial')] + [(b['url'], b['full'], b['img']) for b in BUSINESSES[1:]]
    G = [('/gc3/', 'GC³ pods', 'delivery'), ('/gc3/how-it-works/', 'How GC³ works', 'team-boardroom'), ('/gc3/pilot/', 'The Pilot Sprint', 'studio'), ('/gc3/calculator/', 'Pod calculator', 'data-dark'), ('/gc3/compare/', 'Compare your options', 'ai-workforce'),
         ('/gc3/statement/', 'A sample statement', 'data-dark'), ('/trust/', 'Trust', 'vision-aerial'), ('/faq/', 'Questions', 'team-boardroom'), ('/glossary/', 'Glossary', 'academy'), ('/book/', 'Book a call', 'delivery'), ('/contact/', 'Contact', 'team-boardroom')]
    ring = G + I + C + S + P + N + L + O
    m = {a[0]: b for a, b in zip(ring, ring[1:] + ring[:1])}
    law = [('/privacy/', 'Privacy', 'data-dark'), ('/terms/', 'Terms', 'data-dark'), ('/cookies/', 'Cookies', 'data-dark'), ('/accessibility/', 'Accessibility', 'academy'), ('/trust/', 'Trust', 'vision-aerial')]
    m.update({a[0]: b for a, b in zip(law, law[1:])}); m['/'] = G[0]
    return m
NEXT = {}

def up_next(path):
    if not NEXT: NEXT.update(_next_map())
    if path == '/404/': return ''
    u, t, im = NEXT[path]   # a page missing from the ring should stop the build
    size = ' long' if len(t) > 34 else ''
    return f'<nav class="un" aria-label="Up next"><a href="{u}"><span class="un-m">{img(im, "", sizes="100vw")}</span><span class="wrap"><span class="un-l">Up next</span><span class="un-t{size}">{e(t)}</span><span class="un-a" aria-hidden="true">{ARROW}</span></span></a></nav>'


# ---------------------------------------------------------------- approval flows: trigger, AI, person, platform, result
FLOWS = {
 'ai-augmented-workforce': ['A brief arrives', 'Copilot drafts a first version', 'Team lead reviews the draft', 'Final copy is filed in the workspace', 'The team moves to the next brief'],
 'computer-vision': ['A camera sees a missing guard', 'Model flags the frame', 'Safety lead confirms the alert', 'The line supervisor is notified', 'The event is searchable later'],
 'data-foundations': ['Two reports disagree', 'Agent traces both to the source', 'Data owner picks the right rule', 'The definition updates everywhere', 'Every dashboard shows one number'],
 'global-capability-centers': ['You add a request', 'Copilot scopes it in credits', 'You approve the scope', 'The pod builds in your tools', 'Work ships with a record'],
 'intelligent-automation': ['An invoice lands by email', 'Agent reads and matches it', 'Finance checks the exception', 'Payment is scheduled', 'The ledger closes itself'],
 'customer-experience': ['A customer asks for a change', 'Assistant drafts the answer', 'An agent approves the reply', 'The order is updated', 'The customer hears back once'],
 'manufacturing': ['A part leaves the press', 'Vision model spots a hairline mark', 'Quality lead confirms the reject', 'The batch is held', 'The next shift sees why'],
 'healthcare': ['A referral arrives as a scan', 'Agent extracts the key fields', 'A clinician checks them', 'The record is updated', 'The patient gets a date'],
 'financial-services': ['An application is submitted', 'Agent checks the documents', 'An analyst reviews the flag', 'The account is opened', 'The audit trail is complete'],
 'retail': ['A new range is loaded', 'Copilot writes the product copy', 'Brand lead approves the tone', 'Pages go live by market', 'Stores and site match'],
 'logistics': ['A truck reaches the gate', 'Camera reads plate and load', 'Yard lead confirms the bay', 'The dock schedule updates', 'The driver is routed'],
 'energy': ['A sensor drifts from normal', 'Model ranks the likely cause', 'Engineer agrees the repair', 'A crew is assigned', 'The asset history is updated'],
 'apara': ['A team pushes a release', 'Policy check reads the change', 'Security lead approves it', 'It deploys to two regions', 'Logs and cost appear together'],
 'artus': ['A partner is invited', 'Documents are checked', 'Vendor lead approves access', 'A shared workspace opens', 'Commitments are tracked'],
 'april': ['A task is assigned', 'Two agents split the work', 'A named reviewer signs off', 'The result reaches your tools', 'Every step is on record'],
 'pulsar': ['A campaign is planned', 'Studio drafts the assets', 'Brand lead approves them', 'Channels are scheduled', 'Results feed the next plan'],
 'qore': ['Someone asks a question', 'Qore finds and cites the source', 'The document owner checks it', 'The answer is saved', 'The next person finds it'],
 'gc3-portal': ['You write a brief', 'It is priced in credits', 'You approve at G1', 'The pod starts the sprint', 'Files land in the library'],
}
WK_KIND = [('Trigger', 'pulse'), ('AI', 'agents'), ('Person', 'people'), ('Platform', 'grid'), ('Result', 'spark')]

def flow_block(slug, surface='s-cream', title='See one request<br>move through.'):
    li = ''.join(f'<li><span class="wk-i">{ICONS[ic]}</span><span class="wk-k">{k}</span><b>{e(t)}</b></li>' for (k, ic), t in zip(WK_KIND, FLOWS[slug]))
    return f'''<section class="sec {surface} wk" id="flow" aria-labelledby="wk-h"><div class="wrap">{fx_head("Try the flow", title, "It stops at the person every time. You are the reviewer: approve it, or send it back.", "wk-h")}
    <div class="wk-b rv" data-flow><div class="wk-line" aria-hidden="true"><i></i></div><ol>{li}</ol>
      <div class="wk-f"><p role="status" data-wk-say>Illustrative flow, five steps.</p><div class="wk-c"><button type="button" class="btn btn-ghost" data-wk-back hidden>Send back</button><button type="button" class="btn btn-gold" data-wk-ok hidden>Approve</button><button type="button" class="btn btn-gold" data-wk-run>Run the flow</button></div></div></div></div></section>'''


# ---------------------------------------------------------------- departures board (careers, newsroom)
def board_rows(rows, cols, filt=None, kind='roles'):
    chips = ''
    if filt is not None:
        opts = ['All'] + [x for x in dict.fromkeys(r[filt] for r in rows)]
        chips = '<div class="dp-f" role="group" aria-label="Filter by team">' + ''.join(f'<button type="button" aria-pressed="{"true" if n == 0 else "false"}" data-dp="{e(o)}">{e(o)}</button>' for n, o in enumerate(opts)) + '</div>'
    head = ''.join(f'<span>{c}</span>' for c, _ in cols)
    li = ''.join(f'<li data-team="{e(r[filt]) if filt is not None else ""}"><a href="#connect" data-ask="{e(r[0] if kind == "roles" else r[1])}">' + ''.join(f'<span class="dp-t" data-n="{n}">{e(x)}</span>' for x, (_, n) in zip(r, cols)) + '</a></li>' for r in rows)
    return f'<div class="dp dp-{kind} rv" data-board-dep>{chips}<div class="dp-h" aria-hidden="true">{head}</div><ul>{li}</ul><p class="sr-only" role="status" data-say></p></div>'


# ---------------------------------------------------------------- gravity picker
def gravity_block(surface='s-cream'):
    tags = ''.join(f'<button type="button" class="gv-t" aria-pressed="false" data-d="{c["slug"]}">{e(t)}</button>' for t, c in [(c['items'][k], c) for k in range(4) for c in CAPABILITIES])
    return f'''<section class="sec {surface} gv" id="pick" aria-labelledby="gv-h"><div class="wrap">{fx_head("Pick what you need", "Grab the work.<br>We’ll name the pod.", "Tap the skills your team is missing. Throw them around if you like.", "gv-h")}
    <div class="gv-b rv" data-gravity><div class="gv-s">{tags}</div>
      <div class="gv-f"><p role="status" data-gv-say>Nothing picked yet.</p><div class="gv-c"><button type="button" class="btn btn-ghost" data-gv-shake>Shake</button><a class="btn btn-gold" href="/book/" data-gv-go>Talk about this {ARROW}</a></div></div></div></div></section>'''


# ---------------------------------------------------------------- bent reel
def reel_block(items, label, title, lede, surface='s-cream', sid='reel'):
    li = ''.join(f'<li><a href="{u}" draggable="false">{img(im, "", sizes="360px")}<span><b>{e(t)}</b><small>{e(d)}</small></span></a></li>' for u, t, d, im in items)
    return f'''<section class="sec {surface} rr" id="{sid}" aria-labelledby="{sid}-h"><div class="wrap">{fx_head(label, title, lede, sid + "-h")}</div>
    <div class="rr-v" data-reel><ul>{li}</ul></div><div class="wrap rr-n" hidden><button type="button" class="circle-btn" data-rr="-1" aria-label="Previous">{ARROW}</button><p aria-live="polite" data-rr-now></p><button type="button" class="circle-btn" data-rr="1" aria-label="Next">{ARROW}</button></div></section>'''


# ---------------------------------------------------------------- 404
def nf_block():
    links = ''.join(f'<li><a href="{u}">{t} {ARROW}</a></li>' for u, t in (('/gc3/', 'GC³ pods'), ('/solutions/', 'Solutions'), ('/insights/', 'Insights'), ('/contact/', 'Contact')))
    return f'''<section class="nf s-void" data-nf><canvas aria-hidden="true"></canvas><div class="wrap"><p class="label">404</p><h1 class="display">Off the map.</h1><p class="lede">The page you are looking for has moved or never existed.</p><div class="hero-actions"><a class="btn btn-gold" href="/">Back to home {ARROW}</a></div><ul class="nf-l">{links}</ul></div></section>'''
