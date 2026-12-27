# Added features: credit calculator, estimator, approval gates, pod carousel, comparison, month rhythm,
# pilot, trust, searchable FAQ, booking flow, site search and mobile action bar.
# Executed inside build.py's namespace (like sections.py), so it shares its helpers and data.

CREDIT = 25
POOLS = [('Pilot Sprint', 60), ('Creative', 120), ('Digital', 240), ('Strategy', 360)]
DISCLAIMER = 'This is arithmetic, not a quote, and it does not include anything outside the published catalogue.'

CATALOGUE = [  # published catalogue: (track, priced?, [(deliverable, credits)])
    ('Creative', True, [('Social static post', 1.5), ('Carousel', 3.5), ('Monthly social pack (12 posts)', 17.25), ('Brand guidelines', 28.75),
                        ('Website or landing page copy', 3.5), ('Explainer video, 60 to 90 seconds', 28.75)]),
    ('Digital', True, [('On-page optimization', 2.25), ('SEO article', 5.75), ('Keyword research and cluster map', 7.25), ('Technical SEO audit', 11.5),
                       ('Landing page design, copy and build', 17.25)]),
    ('Strategy', True, [('Messaging framework', 11.5), ('Competitive landscape analysis', 14.5), ('Market research report', 23), ('Brand strategy and positioning', 28.75)]),
    ('Interactive', False, [('3D render set', 8.75), ('3D model', 17.25), ('Social AR filter', 17.25), ('WebAR experience', 43.25)]),
    ('Automation', False, [('Simple workflow', 3), ('Standard workflow', 8.75), ('Automation discovery and audit', 8.75), ('Complex workflow', 23)]),
]
COVERS = [('SEO articles', 5.75), ('Social packs of 12 posts', 17.25), ('Landing pages, built', 17.25), ('Market research reports', 23), ('Explainer videos', 28.75)]

TRACKS = [
    dict(name='Creative', price='$3,000', cr='120 credits a month', img='studio', desc='Brand, campaigns and everyday communications.', items=['Social packs', 'Brand guidelines', 'Explainer videos'], href='/book/'),
    dict(name='Digital', price='$6,000', cr='240 credits a month', img='ind-retail', desc='Search visibility, content and digital demand.', items=['Landing pages', 'SEO articles', 'Technical audits'], href='/book/'),
    dict(name='Strategy', price='$9,000', cr='360 credits a month', img='ind-finance', desc='Research, positioning and business decisions.', items=['Messaging', 'Market research', 'Positioning'], href='/book/'),
    dict(name='Interactive', price='Scoped', cr='Priced in writing', img='lab', desc='3D, augmented reality and immersive experiences.', items=['3D models', 'AR filters', 'WebAR'], href='/book/'),
    dict(name='Automation', price='Scoped', cr='Priced in writing', img='ind-manufacturing', desc='Agents and connected workflows with human review.', items=['Workflow audit', 'Integrations', 'Agents'], href='/book/'),
    dict(name='Custom center', price='Scoped', cr='Multi-pod', img='academy', desc='A multi-pod center built around your operating model.', items=['Your tools', 'Your standards', 'Named lead'], href='/book/'),
]

GATES = [
    dict(n='Brief approval', t='Scope, deliverables and a credit estimate are agreed in writing.', q='Are we solving the right problem?', who='You and the pod manager', out='An approved brief',
         rec=['Outcome and audience', 'Deliverables listed', 'Credit estimate', 'Named approver']),
    dict(n='Direction selection', t='You choose the route before production starts.', q='Which route do we take?', who='You', out='One selected direction',
         rec=['Routes presented', 'Trade-offs noted', 'Route selected', 'Estimate confirmed']),
    dict(n='Internal QA', t='The pod checks the work before you are asked to review it.', q='Does it meet the brief?', who='The pod', out='A recorded QA outcome',
         rec=['Checked against the brief', 'Second specialist review', 'Brand and accuracy', 'Outcome recorded']),
    dict(n='Client review', t='Your review window. Comments are logged and resolved.', q='Is it right for you?', who='You', out='Resolved comments',
         rec=['Review window open', 'Comments logged', 'Changes made', 'Approval given']),
    dict(n='Go-live', t='Files, sources and handover notes are released.', q='Is everything handed over?', who='You and the pod manager', out='Released files and sources',
         rec=['Final files', 'Source files', 'Handover notes', 'Credits reconciled']),
]

COMPARE_COLS = ['Freelancer', 'Agency retainer', 'In-house hire', 'GC³ pod']
COMPARE = [
    ('Who you brief', 'One person', 'An account team', 'A colleague', 'One named manager'),
    ('How scope is set', 'Per project, often informally', 'Statement of work', 'Job description and priorities', 'Written brief at G1'),
    ('How price works', 'Day or project rate', 'Retainer plus extras', 'Salary plus overhead', 'Credits at $25, published pods'),
    ('When work stalls', 'Capacity is one person deep', 'Depends on account priority', 'Depends on internal load', 'Escalates to the pod manager'),
    ('Where quality is checked', 'Usually by the client', 'Agency review, then client', 'Internal peer review', 'Internal QA at G3, then your G4'),
    ('Who owns the output', 'Varies by contract', 'Varies by contract', 'Employer', 'You, under the engagement letter'),
    ('Speed to start', 'Fast for one skill', 'Weeks to onboard', 'Hiring cycle', 'First brief in week one'),
    ('Best when', 'The task is narrow and short', 'The account is large enough to command priority', 'The capability is core and permanent', 'Demand recurs across tracks'),
]

SCATTER = [
    ('Vendors', 'Four or five suppliers, each with its own contact', 'One pod, one named manager'),
    ('Ownership', 'Whoever has time that week', 'The manager owns the month'),
    ('Standard', 'Each vendor applies its own', 'Five approval gates on every job'),
    ('Cost', 'Quotes, retainers and change orders', 'One monthly price and a credit pool'),
    ('Status', 'Spread across five inboxes', 'One workspace, one monthly review'),
]
MONTH = [
    ('brief', 'Week 1', 'Monday brief', 'The week’s work is confirmed against the approved scope.'),
    ('review', 'Weekly', 'Weekly review', 'A short working session on what moved and what is blocked.'),
    ('ledger', 'Ledger', 'Credit check', 'The running balance is shared before it becomes a problem.'),
    ('statement', 'Monthly', 'Monthly statement', 'What was delivered, what was drawn and what remains.'),
    ('rebalance', 'Boundary', 'Rebalance point', 'Scope and credits are adjusted at the billing boundary.'),
]
MONTH_CELLS = {0: ('brief', 'Brief'), 4: ('review', 'Review'), 9: ('review', 'Review'), 10: ('ledger', 'Credit check'), 14: ('review', 'Review'), 17: ('statement', 'Statement'), 18: ('rebalance', 'Rebalance'), 19: ('review', 'Review')}

FAQS = [
    ('Pricing', [
        ('What is a credit?', 'One credit is $25 of published catalogue work, at the same rate in every pod. A credit is not an hour: the credits for a deliverable are estimated in writing at G1, before production.'),
        ('Why are some pods priced and others scoped?', 'Creative, Digital and Strategy have repeatable monthly catalogues. Interactive, Automation and custom centers depend on systems, devices and volume, so they are quoted per client.'),
        ('Do unused credits roll over?', 'Rollover treatment is stated in the engagement letter for your plan. The monthly statement shows the balance either way.'),
        ('Are there setup or exit fees?', 'No. Pods run month to month, with written notice before the next billing date.'),
        ('What is not included?', 'Media spend, third-party licences and travel are billed at cost where the brief requires them, with your approval.'),
    ]),
    ('Pilot', [
        ('Is the pilot price credited?', 'Yes. Subscribe within 14 days of the pilot ending and the $1,500 is credited against your first month. Unused pilot credits are refunded.'),
        ('What happens when the 14 days end?', 'The pilot ends on its own unless you choose a pod. There is no lock-in and no obligation to continue.'),
    ]),
    ('Process', [
        ('How long does onboarding take?', 'The first brief is usually ready in the first week, and the first deliverable moves through the gates in the second. Exact timing depends on access and approvals.'),
        ('What is the G4 review window?', 'G4 is your review window, not a delivery promise. The window is agreed in the engagement letter and recorded at each deliverable.'),
        ('What if we miss a gate?', 'The work waits. A missed gate does not silently consume credits; the pod re-plans at the next review.'),
        ('Can the scope change mid-month?', 'Yes. A change to scope is priced in credits and approved before work begins. Nothing is added silently to an invoice.'),
    ]),
    ('Trust', [
        ('Who owns the work?', 'On full payment, copyright and intellectual property in the delivered work assign to you, and source files are handed over at G5.'),
        ('Is our material used to train AI models?', 'Client material is not used to train a public model. The AI assurance note in the contract pack records the tools in scope and the review points.'),
        ('Can we sign an NDA first?', 'Yes. A mutual NDA is available before the first call.'),
    ]),
    ('Booking', [
        ('Who attends from your side?', 'The manager who would own the pod if it proceeds, plus a specialist from the lead track. You do not need to prepare a deck.'),
        ('What if we are not ready to buy?', 'That is normal. You receive a short written summary after the call, and it is yours to keep.'),
    ]),
]
FAQ_FLAT = {q: a for _, xs in FAQS for q, a in xs}

SEARCH_I = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
MINUS = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M2 8h12"/></svg>'
money = lambda cr: f'${cr * CREDIT:,.2f}'.replace('.00', '')
num = lambda x: f'{x:g}'


def fx_head(label, title, lede='', hid=''):
    l = f'<p class="lede rv d-1">{e(lede)}</p>' if lede else ''
    return f'<div class="head-split"><div class="rv"><p class="label">{e(label)}</p><h2 class="h2"{f" id={chr(34)}{hid}{chr(34)}" if hid else ""}>{title}</h2></div>{l}</div>'


def hero_x(crumbs, label, title, lede, image, alt, a, b=None):
    act = f'<div class="hero-actions"><a class="btn btn-gold" href="{a[0]}">{e(a[1])} {ARROW}</a>' + (f'<a class="btn btn-ghost" href="{b[0]}">{e(b[1])}</a>' if b else '') + '</div>'
    lead = f'<p class="lede">{e(lede)}</p>'
    return p_hero(crumbs, label, title, lede, image, alt, actions=False).replace(lead, lead + act, 1)


# ---------------------------------------------------------------- vendors → one team
def scatter_block():
    nodes = ['Designer', 'Writer', 'Web shop', 'Freelancer', 'Agency', 'Tools']
    n = ''.join(f'<span class="sc-node sc-n{i+1}">{t}</span>' for i, t in enumerate(nodes))
    # tangled lines join the scattered positions; hub lines join the ring positions (both in a 100×100 space)
    tangle = ''.join(f'<path d="{p}"/>' for p in ['M16 20 72 14', 'M72 14 30 50', 'M30 50 84 46', 'M84 46 20 82', 'M20 82 70 80', 'M16 20 20 82', 'M72 14 70 80'])
    hub = ''.join(f'<path d="M50 50 {x} {y}"/>' for x, y in [(50, 14), (84, 32), (84, 68), (50, 86), (16, 68), (16, 32)])
    rows = ''.join(f'<tr><th scope="row">{a}</th><td class="was">{e(b)}</td><td class="now">{e(c)}</td></tr>' for a, b, c in SCATTER)
    return f'''<section class="sec s-cream scatter" id="one-team" aria-labelledby="sc-h">
  <div class="wrap">
    {fx_head("One accountable team", "Stop coordinating vendors.<br>Direct one team.", "A designer, a writer, a web shop and a freelancer each deliver something. The coordination between them is your job.", "sc-h")}
    <div class="sc-grid" data-scatter data-state="now">
      <div class="sc-stage rv" aria-hidden="true">
        <svg viewBox="0 0 100 100" preserveAspectRatio="none"><defs><linearGradient id="sc-g" gradientUnits="userSpaceOnUse" x1="10" y1="10" x2="90" y2="90"><stop stop-color="#2DD4BF"/><stop offset=".25" stop-color="#86EFAC"/><stop offset=".5" stop-color="#F2D582"/><stop offset=".75" stop-color="#FB923C"/><stop offset="1" stop-color="#F87171"/></linearGradient></defs>
          <g class="sc-tangle">{tangle}</g><g class="sc-hub">{hub}</g><g class="sc-beam">{hub}</g></svg>
        <span class="sc-core"><b>GC³</b><i>One manager</i></span>{n}
      </div>
      <div class="rv d-1">
        <div class="seg" role="group" aria-label="Compare how the work is organised">
          <button type="button" data-to="was" aria-pressed="false">Scattered today</button><button type="button" data-to="now" aria-pressed="true">With GC³</button>
        </div>
        <table class="sc-table"><caption class="sr-only">Working with scattered vendors compared with one GC³ pod</caption>
          <thead><tr><td></td><th scope="col" class="was">Scattered</th><th scope="col" class="now">With GC³</th></tr></thead><tbody>{rows}</tbody></table>
      </div>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- pod carousel
def carousel_block():
    cs = ''.join(f'''<li class="cf-card edge" data-i="{i}">
        {img(t["img"], "", sizes="(max-width:768px) 80vw, 380px")}<div class="veil"></div>
        <div class="cf-top"><span class="chip">0{i+1}</span><span class="chip">{t["cr"]}</span></div>
        <div class="cf-body"><h3>{t["name"]}</h3><p>{e(t["desc"])}</p><ul>{"".join(f"<li>{x}</li>" for x in t["items"])}</ul>
          <div class="cf-foot"><span class="cf-price">{t["price"]}{"<small>/mo</small>" if t["price"][0]=="$" else ""}</span><a class="btn btn-gold btn-sm" href="{t["href"]}" aria-label="Start with {t["name"]}">Start {ARROW}</a></div></div>
      </li>''' for i, t in enumerate(TRACKS))
    return f'''<section class="sec s-void carousel dots dots-bl" id="pods-carousel" aria-labelledby="cf-h">
  <div class="wrap">{fx_head("GC³ pods", "Pick the team that<br>matches this quarter.", "Three pods publish their price. Three are scoped in writing before work starts. Every pod runs on the same $25 credit.", "cf-h")}</div>
  <div class="cf rv" data-coverflow role="group" aria-roledescription="carousel" aria-label="GC³ pods">
    <ul class="cf-stage">{cs}</ul>
    <div class="cf-nav wrap"><button class="circle-btn cf-prev" type="button" aria-label="Previous pod">{ARROW}</button><p class="cf-count" aria-live="polite"><b>Creative</b> <span>1 of {len(TRACKS)}</span></p><button class="circle-btn cf-next" type="button" aria-label="Next pod">{ARROW}</button></div>
  </div>
</section>'''


# ---------------------------------------------------------------- calculator
def calc_block(more=True):
    pools = ''.join(f'<button type="button" class="pool" data-pool="{c}" aria-pressed="{"true" if c==120 else "false"}"><span>{n}</span><b>{c}</b></button>' for n, c in POOLS)
    ticks = ''.join(f'<i class="tk tk-{c}"></i>' for _, c in POOLS)
    cov = ''.join(f'<li data-unit="{u}"><span class="cv-n">{int(120//u)}</span><span class="cv-t">{e(n)}<small>{num(u)} credits each</small></span></li>' for n, u in COVERS)
    act = (f'<a class="btn btn-gold" href="/gc3/calculator/#estimate">Build a line-by-line estimate {ARROW}</a>' if more else f'<a class="btn btn-gold" href="#estimate">Add deliverables {ARROW}</a>')
    return f'''<section class="sec s-cream calc" id="calculator" aria-labelledby="calc-h">
  <div class="wrap">
    {fx_head("Credit calculator", "See the arithmetic<br>before you talk to anyone.", "One credit is $25 of published work, the same in every pod. Move the slider to size a month.", "calc-h")}
    <div class="calc-card edge lit rv" data-calc data-rate="{CREDIT}">
      <div class="calc-l">
        <div class="calc-top"><label class="label bare" for="cr">Credits per month</label><output class="odo" for="cr" data-odo="credits">120</output></div>
        <div class="range"><input id="cr" type="range" min="20" max="480" step="20" value="120">{ticks}</div>
        <div class="pools" role="group" aria-label="Published pools">{pools}</div>
        <div class="calc-sum"><p class="label bare">Monthly value</p><p class="calc-val"><span class="odo" data-odo="value">$3,000</span></p><p class="calc-fit">Matches the <b>Creative</b> pod.</p></div>
      </div>
      <div class="calc-r">
        <p class="label bare">That pool covers any one of</p>
        <ul class="covers">{cov}</ul>
        <p class="calc-note">Mix them freely inside the pool.</p>
      </div>
      <div class="calc-b"><p>{DISCLAIMER}</p>{act}</div>
      <p class="sr-only" role="status" data-say></p>
    </div>
  </div>
</section>'''


def estimator_block():
    tabs = panels = ''
    k = 0
    for ti, (t, priced, xs) in enumerate(CATALOGUE):
        on = ti == 0
        tabs += f'<button class="tab" role="tab" type="button" id="et-{ti}" aria-controls="ep-{ti}" aria-selected="{"true" if on else "false"}"{"" if on else " tabindex=-1"}>{t}<span class="tab-n" data-tabn="{ti}" hidden></span></button>'
        rows = ''
        for n, c in xs:
            rows += (f'<li class="est-row" data-item="{k}" data-cr="{num(c)}" data-name="{e(n)}" data-track="{ti}"><span class="est-n">{e(n)}<small>{num(c)} credits · {money(c)}</small></span>'
                     f'<span class="qty"><button type="button" data-d="-1" aria-label="Remove one {e(n)}" disabled>{MINUS}</button><output aria-label="{e(n)} quantity">0</output><button type="button" data-d="1" aria-label="Add one {e(n)}">{PLUS}</button></span></li>')
            k += 1
        note = '' if priced else '<p class="footnote">This track is scoped per client. Use these published values as a guide.</p>'
        panels += f'<div class="est-panel" role="tabpanel" id="ep-{ti}" aria-labelledby="et-{ti}"{"" if on else " hidden"}><ul>{rows}</ul>{note}</div>'
    return f'''<section class="sec s-void est dots dots-tr" id="estimate" aria-labelledby="est-h">
  <div class="wrap">
    {fx_head("Estimator", "Build the month<br>you actually need.", "Add deliverables from the published catalogue. The estimate follows you to the booking form.", "est-h")}
    <div class="est-grid" data-estimator>
      <div class="rv"><div class="tabs" role="tablist" aria-label="Catalogue tracks">{tabs}</div>{panels}</div>
      <aside class="est-sum glass edge edge-top rv d-1" aria-label="Your estimate">
        <p class="label bare">Your estimate</p>
        <p class="est-total"><span class="odo" data-odo="est">0</span><small>credits</small></p>
        <p class="est-money"><span data-est-money>$0</span> at $25 a credit</p>
        <div class="est-bar" aria-hidden="true"><i></i><span class="tk60"></span><span class="tk120"></span><span class="tk240"></span></div>
        <p class="est-fit">No deliverables added yet.</p>
        <ul class="est-list"></ul>
        <a class="btn btn-gold" href="/book/">Book with this estimate {ARROW}</a>
        <div class="est-tools"><button type="button" class="link-arrow" data-copy>Copy link</button><button type="button" class="link-arrow" data-reset>Clear</button></div>
        <p class="sr-only" role="status" data-say></p>
        <noscript><p class="footnote">The estimator needs JavaScript. The catalogue credits above still apply.</p></noscript>
      </aside>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- five gates
def gates_block(label='Approval gates', title='Nothing ships without<br>five decisions.', lede='A gate is a decision, not a status update. Each one has an owner, a question and a record.'):
    tabs = ''.join(f'<button class="gt" role="tab" type="button" id="gt-{i}" aria-controls="gp-{i}" aria-selected="{"true" if i==0 else "false"}"{"" if i==0 else " tabindex=-1"}><span class="gt-d">G{i+1}</span><span class="gt-t">{g["n"]}</span></button>' for i, g in enumerate(GATES))
    panels = ''.join(f'''<div class="gp" role="tabpanel" id="gp-{i}" aria-labelledby="gt-{i}"{"" if i==0 else " hidden"}>
        <div><h3 class="h3">{g["n"]}</h3><p class="lede">{e(g["t"])}</p>
          <dl class="gp-dl"><div><dt>The question</dt><dd>{e(g["q"])}</dd></div><div><dt>Who decides</dt><dd>{g["who"]}</dd></div><div><dt>What you keep</dt><dd>{g["out"]}</dd></div></dl></div>
        <figure class="rec glass edge-top"><figcaption><span>Gate record</span><span class="chip">G{i+1}</span></figcaption><ul>{"".join(f"<li>{CHECK}<span>{x}</span></li>" for x in g["rec"])}</ul><p class="footnote">Illustrative record</p></figure>
      </div>''' for i, g in enumerate(GATES))
    return f'''<section class="sec s-void gates" id="gates" aria-labelledby="gates-h">
  <div class="wrap">{fx_head(label, title, lede, "gates-h")}
    <div class="gates-w rv" data-gates data-at="0"><div class="gt-list" role="tablist" aria-label="Approval gates">{tabs}</div>{panels}</div>
  </div>
</section>'''


# ---------------------------------------------------------------- comparison
def compare_block(surface='s-void', title='Four ways to get<br>the work done.'):
    heads = ''.join(f'<th scope="col" class="c{i+1}">{c}</th>' for i, c in enumerate(COMPARE_COLS))
    rows = ''.join(f'<tr><th scope="row">{r[0]}</th>' + ''.join(f'<td class="c{i+1}">{e(x)}</td>' for i, x in enumerate(r[1:])) + '</tr>' for r in COMPARE)
    seg = ''.join(f'<button type="button" data-col="{i+1}" aria-pressed="{"true" if i==1 else "false"}">{c}</button>' for i, c in enumerate(COMPARE_COLS[:3]))
    return f'''<section class="sec {surface} cmpx" id="compare" aria-labelledby="cmp-h">
  <div class="wrap">{fx_head("Compare", title, "Each option is right for something. A pod earns its place when demand recurs and crosses disciplines.", "cmp-h")}
    <div class="cmpx-w rv" data-cmpx data-col="2">
      <div class="cmpx-pick"><p>Compare GC³ with</p><div class="seg" role="group" aria-label="Compare GC³ with">{seg}</div></div>
      <table><caption class="sr-only">Freelancer, agency retainer, in-house hire and GC³ pod compared</caption><thead><tr><td></td>{heads}</tr></thead><tbody>{rows}</tbody></table>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- month rhythm
def month_block(surface='s-cream'):
    cells = ''.join(f'<span class="cal-d{" ev" if i in MONTH_CELLS else ""}"{f" data-k={chr(34)}{MONTH_CELLS[i][0]}{chr(34)}" if i in MONTH_CELLS else ""}>{f"<b>{MONTH_CELLS[i][1]}</b>" if i in MONTH_CELLS else ""}</span>' for i in range(20))
    heads = ''.join(f'<span class="cal-h">{x}</span>' for x in ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'])
    items = ''.join(f'<li data-k="{k}"><span class="mono">{t}</span><div><h3>{n}</h3><p>{e(d)}</p></div></li>' for k, t, n, d in MONTH)
    return f'''<section class="sec {surface} month" id="month" aria-labelledby="month-h">
  <div class="wrap">{fx_head("What a month looks like", "A steady rhythm,<br>not a monthly scramble.", "Any change to scope is priced and approved in writing before work starts.", "month-h")}
    <div class="month-g" data-month>
      <figure class="cal-w rv"><div class="cal" aria-hidden="true">{heads}{cells}</div><figcaption class="footnote">Example four-week month. Days are agreed with your pod manager. <a class="tm" href="/gc3/statement/">See a sample statement</a></figcaption></figure>
      <ol class="aug-list rv d-1">{items}</ol>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- pilot
def pilot_block(link=True):
    pts = ['Subscribe within 14 days of it ending and the $1,500 comes off your first month', 'Unused pilot credits are refunded', 'It ends on its own, with no lock-in', 'Scope is agreed in writing before it starts']
    more = '<a class="btn btn-ghost" href="/gc3/pilot/">How the pilot works</a>' if link else '<a class="btn btn-ghost" href="/gc3/calculator/">Open the calculator</a>'
    days = ''.join('<i></i>' for _ in range(14))
    return f'''<section class="sec s-cream pilot" id="pilot" aria-labelledby="pilot-h">
  <div class="wrap"><div class="pilot-card edge lit rv">
    <canvas class="dotfield" data-dotfield aria-hidden="true"></canvas>
    <div class="pilot-l"><p class="label">Pilot Sprint</p><h2 class="h2" id="pilot-h">Two weeks.<br>One real brief.</h2><p class="lede">Test the pod on work you need anyway, with the same five gates as a full subscription.</p>
      <div class="hero-actions"><a class="btn btn-gold" href="/book/">Start the pilot {ARROW}</a>{more}</div></div>
    <div class="pilot-r"><p class="pilot-p">$1,500</p><p class="pilot-s">60 credits over 14 days</p><div class="days" aria-hidden="true">{days}</div>
      <ul class="checks">{"".join(f"<li>{CHECK}<span>{e(p)}</span></li>" for p in pts)}</ul></div>
  </div></div>
</section>'''


def cta_x(title, text, a=('/book/', 'Book a discovery call'), b=('/gc3/calculator/', 'Open the calculator'), surface='s-void'):
    return f'''<section class="sec {surface} ctax"><canvas class="paths" data-paths aria-hidden="true"></canvas><div class="wrap rv"><p class="label">Next step</p><h2 class="h2">{title}</h2><p class="lede">{e(text)}</p>
  <div class="hero-actions"><a class="btn btn-gold" href="{a[0]}">{e(a[1])} {ARROW}</a><a class="btn btn-ghost" href="{b[0]}">{e(b[1])}</a></div></div></section>'''


def list_rows(items, surface, label, title, lede='', sid=''):
    li = ''.join(f'<li class="lr rv"><span class="n">{t}</span><h3>{e(n)}</h3><p>{e(d)}</p></li>' for t, n, d in items)
    return f'<section class="sec {surface}"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="wrap">{fx_head(label, title, lede)}<ol class="lrs">{li}</ol></div></section>'


# ---------------------------------------------------------------- search palette + mobile bar
def palette():
    quick = [('/gc3/calculator/', 'Credit calculator', 'Size a month before you talk to anyone'), ('/gc3/', 'Pods and pricing', 'From $3,000 a month'),
             ('/gc3/pilot/', 'Pilot Sprint', '14 days, 60 credits, $1,500'), ('/book/', 'Book a discovery call', '30 to 45 minutes, one real brief'), ('/faq/', 'Questions and answers', 'Pricing, process and trust')]
    q = ''.join(f'<a class="ck-i" role="option" id="ckq-{i}" aria-selected="false" tabindex="-1" href="{h}"><span class="t">{t}</span><span class="d">{d}</span>{ARROW}</a>' for i, (h, t, d) in enumerate(quick))
    return f'''<dialog class="cmdk" id="cmdk" aria-label="Search the site"><div class="ck-box edge-top">
  <div class="ck-head">{SEARCH_I}<input type="search" id="ck-q" role="combobox" aria-expanded="true" aria-controls="ck-list" aria-autocomplete="list" aria-label="Search the site" placeholder="Search pages, pods and answers" autocomplete="off" spellcheck="false"><button type="button" class="ck-x" data-search-close>Close</button></div>
  <div class="ck-list" id="ck-list" role="listbox" aria-label="Results"><div role="group" aria-label="Start here"><p class="ck-g" aria-hidden="true">Start here</p>{q}</div></div>
  <p class="ck-foot" aria-hidden="true"><span><kbd>↑</kbd><kbd>↓</kbd> move</span><span><kbd>Enter</kbd> open</span><span><kbd>Esc</kbd> close</span></p><p class="sr-only" role="status" id="ck-say"></p>
</div></dialog>
<div class="mbar" data-mbar aria-label="Quick actions" role="group"><a class="btn btn-gold" href="/book/">Book a call {ARROW}</a><a class="btn btn-ghost" href="/gc3/calculator/">Calculator</a></div>'''

SEARCH_BTN = f'<button class="search-btn" type="button" data-search-open aria-haspopup="dialog" aria-label="Search the site">{SEARCH_I}<kbd aria-hidden="true">Ctrl K</kbd></button>'
GC3_LINKS = [('/gc3/', 'Pods and pricing', 'Three published pods, three scoped', 'case'), ('/gc3/how-it-works/', 'How it works', 'Stages, gates and the monthly rhythm', 'compass'),
             ('/gc3/calculator/', 'Credit calculator', 'Build an estimate from the catalogue', 'data'), ('/gc3/pilot/', 'Pilot Sprint', '14 days, 60 credits, $1,500', 'flag'),
             ('/gc3/compare/', 'Compare options', 'Freelancer, agency, hire or pod', 'handshake'), ('/trust/', 'Trust and quality', 'Checks, contracts and AI use', 'eye')]


def write_search():
    names = {'industries': 'Industries', 'capabilities': 'Capabilities', 'solutions': 'Solutions', 'products': 'Products', 'insights': 'Insights', 'company': 'Company', 'gc3': 'GC³'}
    out = [dict(t=t, d=d, u=p, g=names.get(p.strip('/').split('/')[0], 'Pages')) for p, t, d in SEARCH if p != '/404/']
    out += [dict(t=q, d=a, u=f'/faq/#{slugq(q)}', g='Answers') for q, a in FAQ_FLAT.items()]
    out += [dict(t=n, d=f'{num(c)} credits, {money(c)} · {t}', u='/gc3/calculator/#estimate', g='Deliverables') for t, _, xs in CATALOGUE for n, c in xs]
    with open(os.path.join(OUT, 'search.json'), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))

def slugq(q):
    return 'q-' + ''.join(c if c.isalnum() else '-' for c in q.lower()).strip('-').replace('--', '-')


# ---------------------------------------------------------------- pages
def build_features():
    H, G = ('/', 'Home'), ('/gc3/', 'GC³')
    pick = lambda *qs: [(q, FAQ_FLAT[q]) for q in qs]

    # calculator
    cr = [H, G, ('/gc3/calculator/', 'Credit calculator')]
    notes = [('01', 'Arithmetic, not a quote', DISCLAIMER), ('02', 'Estimated at G1', 'Credits are estimated in writing at Gate 1, before production begins.'),
             ('03', 'A credit is not an hour', 'Two deliverables that look alike can draw different amounts because the work behind them differs.'),
             ('04', 'Never charged as extras', 'Onboarding, brand ingestion, brief clarification, asset handover and the monthly pod review.')]
    page('/gc3/calculator/', 'Credit calculator', 'Size a GC³ pod before you talk to anyone. One credit is $25; add published deliverables and see the closest pool.',
         with_dial(hero_x(cr, 'Credit calculator', 'Know the number<br>before the call.', 'A published rate makes a credit pool easy to read. Size the pool, or build it from deliverables.', 'data-dark', '', ('#estimate', 'Build an estimate'), ('/gc3/', 'See pods and pricing')), 'calc')
         + calc_block(False) + estimator_block() + list_rows(notes, 's-cream', 'How to read it', 'What the number<br>does and does not say.')
         + cta_x('Turn the estimate<br>into a written scope.', 'Bring the list to a discovery call. The pod manager checks it against your brief.', b=('/gc3/pilot/', 'See the pilot')), crumbs=cr, image='data-dark')

    # how it works
    cr = [H, G, ('/gc3/how-it-works/', 'How it works')]
    stages = [('01', 'Discover', 'The outcome, audience, constraints and deadline are written into a brief.'), ('02', 'Direction', 'The pod presents a route; you select one at G2.'),
              ('03', 'Produce', 'Specialists build against the selected direction.'), ('04', 'Review', 'Internal QA at G3, then your review at G4.'), ('05', 'Release', 'G5 releases the files, sources and handover notes.')]
    on = [('Kickoff', 'A working session to confirm the outcome, approver and calendar.'), ('Access and brand', 'Brand material, systems access and review paths are set up.'),
          ('First brief', 'One real deliverable is scoped and approved at G1.'), ('First gate', 'The first piece moves from G2 to G3 within the agreed window.')]
    onb = ''.join(f'<div class="step rv d-{i+1}"><span class="mono">0{i+1}</span><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(on))
    fq = pick('How long does onboarding take?', 'What is the G4 review window?', 'What if we miss a gate?', 'Can the scope change mid-month?')
    page('/gc3/how-it-works/', 'How GC³ works', 'How a GC³ month runs: five stages, five approval gates, a weekly review and a written monthly statement.',
         with_dial(hero_x(cr, 'How it works', 'Stages run the month.<br>Gates approve the work.', 'Every engagement moves through the same five stages and the same five gates, whatever the track.', 'delivery', 'Delivery team at work in the evening', ('/book/', 'Book a discovery call'), ('#gates', 'See the gates')), 'how')
         + numeral_steps(stages, 'Five stages', 'From brief to release,<br>in order.', 'The sequence is fixed. What changes per track is the work inside it.')
         + gates_block() + board_block() + month_block() + reach_block()
         + f'<section class="sec s-void"><div class="wrap">{fx_head("The first two weeks", "Onboarding is inside<br>the subscription.", "Brand ingestion, brief clarification and asset handover are not charged as extras.")}<div class="steps">{onb}</div></div></section>'
         + faq_block(fq, 's-cream', 'Questions about<br>the process.') + cta_x('Walk it with<br>a real brief.', 'We run the first cycle with you and show where each gate sits before you commit to a month.'),
         crumbs=cr, image='delivery', extra_ld=[faq_ld(fq)])

    # pilot
    cr = [H, G, ('/gc3/pilot/', 'Pilot Sprint')]
    when = [('01', 'A single campaign', 'You need one campaign rather than a monthly rhythm.'), ('02', 'A single small task', 'One asset or one page does not need a monthly pod.'),
            ('03', 'A first look', 'You want to judge the fit on real work before you subscribe.')]
    ex = [('Brand starter', [('Brand guidelines', 28.75), ('Landing page design, copy and build', 17.25), ('Carousel ×4', 14)]),
          ('Search starter', [('Technical SEO audit', 11.5), ('Keyword research and cluster map', 7.25), ('SEO article ×7', 40.25)]),
          ('Positioning', [('Competitive landscape analysis', 14.5), ('Messaging framework', 11.5), ('Brand strategy and positioning', 28.75)])]
    exh = ''.join(f'<div class="ledger rv d-{i+1}"><h3>{n}</h3><ul>' + ''.join(f'<li><span>{e(a)}</span><b>{num(c)}</b></li>' for a, c in xs) + f'</ul><p><span>Drawn from 60</span><b>{num(sum(c for _, c in xs))}</b></p></div>' for i, (n, xs) in enumerate(ex))
    fq = pick('Is the pilot price credited?', 'What happens when the 14 days end?')
    page('/gc3/pilot/', 'Pilot Sprint', 'A real 14-day GC³ engagement with 60 credits for $1,500, credited against your first month if you subscribe within 14 days.',
         with_dial(hero_x(cr, 'Pilot Sprint', 'Start with<br>one real brief.', 'Fourteen days, 60 credits, $1,500. Sized so both sides can judge the fit.', 'earth-blue', '', ('/book/', 'Start the pilot'), ('#pilot', 'Read the terms')), 'pilot')
         + pilot_block(False) + pass_block()
         + f'<section class="sec s-void dots dots-br"><div class="wrap">{fx_head("What 60 credits covers", "Three ways to<br>spend a sprint.", "Illustrative arithmetic from published values. Your pilot is scoped in writing at G1.")}<div class="ledgers">{exh}</div></div></section>'
         + list_rows(when, 's-cream', 'When it fits', 'The smaller commitment that<br>still answers the question.')
         + gates_block('How the 14 days run', 'The same gates as<br>a full subscription.', 'A pilot is not a trial version of the model. The brief is approved at G1 and the work moves through every gate.')
         + faq_block(fq, 's-cream', 'Pilot questions.') + cta_x('Give the pod<br>something real.', 'Tell us the outcome and the deadline. No credit is drawn before the scope is approved.'),
         crumbs=cr, image='team-boardroom', extra_ld=[faq_ld(fq), {'@type': 'Offer', 'name': 'GC³ Pilot Sprint', 'price': '1500', 'priceCurrency': 'USD', 'url': BASE + '/gc3/pilot/'}])

    # compare
    cr = [H, G, ('/gc3/compare/', 'Compare options')]
    nots = [('01', 'An agency retainer', 'You buy a credit pool against a brief, not a block of unspecified hours.'), ('02', 'A freelancer marketplace', 'Specialists are assembled into one pod with one manager, not matched per task.'),
            ('03', 'An open-ended queue', 'Scope is written at Gate 1 and reported against each month.'), ('04', 'A substitute for licensed advice', 'Legal, tax and regulated counsel stay with qualified professionals.')]
    page('/gc3/compare/', 'Compare GC³ with other options', 'Freelancer, agency retainer, in-house hire or GC³ pod: how scope, price, quality and ownership differ.',
         with_dial(hero_x(cr, 'Compare', 'Pod, agency,<br>hire or freelancer?', 'An even-handed look at four ways to get recurring work done, including when a pod is the wrong choice.', 'vision-aerial', '', ('#compare', 'See the comparison'), ('/gc3/calculator/', 'Open the calculator')), 'compare')
         + scatter_block() + compare_block() + list_rows(nots, 's-cream', 'Clear edges', 'What a pod is not.', 'The model is easier to trust when its limits are explicit.')
         + fit_block()
         + cta_x('Not sure which<br>one you need?', 'Bring the brief. If a freelancer or a hire suits it better, we will say so.'), crumbs=cr, image='hero-ops')

    # trust
    cr = [H, ('/trust/', 'Trust and quality')]
    checks = [('01', 'Brief standard', 'Every brief is written to the same structure before it is approved at G1.'), ('02', 'Specialist review', 'Work is checked by a second specialist in the track, not only the maker.'),
              ('03', 'Internal QA', 'Gate G3 is the pod’s own quality check, before you are asked to look.'), ('04', 'Record', 'The QA outcome and review comments are recorded with the deliverable.')]
    pack = [('Ownership', 'IP assignment', 'On full payment, copyright and IP in the delivered work assign to you. Source files are handed over at G5.'), ('Confidentiality', 'Mutual NDA', 'Available before the first call.'),
            ('Data', 'Data processing agreement', 'Signed before any client data is shared.'), ('AI', 'AI assurance note', 'Records the tools in scope and the review points. Client material is not used to train a public model.'),
            ('Procurement', 'Security questionnaire', 'Answered on request, before a commercial conversation.'), ('Governance', 'Engagement letter', 'Governs client work and prevails where documents differ.')]
    pk = ''.join(f'<div class="card rv d-{i%3+1}"><span class="chip">{a}</span><h3>{b}</h3><p>{e(c)}</p></div>' for i, (a, b, c) in enumerate(pack))
    lim = ['Media buying stays with you or your agency', 'Ranking and performance outcomes are not promised', 'Legal, medical, financial and tax advice needs licensed professionals', 'Delivery timing is agreed in the brief, not fixed in advance', 'We do not claim certifications we do not hold']
    ai = ['Agents carry repeatable steps inside a documented workflow', 'They do not approve work or replace the pod manager', 'Sensitive steps keep a human approval point', 'Access to your material is scoped, logged and reviewed at each release']
    ul = lambda xs: '<ul class="checks">' + ''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in xs) + '</ul>'
    fq = pick('Who owns the work?', 'Is our material used to train AI models?', 'Can we sign an NDA first?')
    page('/trust/', 'Trust and quality', 'How quality is held inside a GC³ pod: four checks, five gates, a written contract pack and plain limits.',
         hero_x(cr, 'Trust and quality', 'Quality is a process,<br>not a claim.', 'Every deliverable passes the same checks and the same gates, and every commitment is written down.', 'lab', 'Researcher working beside a glass board', ('/book/', 'Request the contract pack'), ('#checks', 'See the checks'))
         + list_rows(checks, 's-cream', 'How quality is held', 'Four checks, owned<br>inside the pod.', '', 'checks')
         + f'<section class="sec s-void dots dots-tr"><div class="wrap">{fx_head("Contract pack", "Committed in writing,<br>before you sign.", "Procurement documents are available on request.")}<div class="cards">{pk}</div></div></section>'
         + f'<section class="sec s-cream"><div class="wrap duo"><div class="rv"><p class="label">AI use</p><h2 class="h2">Agents assist.<br>People approve.</h2>{ul(ai)}</div><div class="rv d-1"><p class="label">Honest limits</p><h2 class="h2">What we leave<br>to others.</h2>{ul(lim)}</div></div></section>'
         + gate_play()
         + faq_block(fq, 's-void', 'Trust questions.') + cta_x('Need details for<br>procurement?', 'Ask for the NDA, security questionnaire and AI assurance note before any commercial conversation.', b=('/faq/', 'Read all questions'), surface='s-void same'),
         crumbs=cr, image='lab', extra_ld=[faq_ld(fq)])

    # faq
    cr = [H, ('/faq/', 'Questions')]
    groups = [('The group', FAQ)] + FAQS
    chips = '<button type="button" data-cat="all" aria-pressed="true">All</button>' + ''.join(f'<button type="button" data-cat="{i}" aria-pressed="false">{g}</button>' for i, (g, _) in enumerate(groups))
    body = ''.join(f'<section class="fq-g" data-cat="{i}" aria-labelledby="fg-{i}"><h2 class="h3" id="fg-{i}">{g}</h2><div class="faq-list">' + ''.join(f'<details id="{slugq(q)}"><summary>{e(q)}<span class="pm">{PLUS}</span></summary><p class="a">{e(a)}</p></details>' for q, a in xs) + '</div></section>' for i, (g, xs) in enumerate(groups))
    page('/faq/', 'Questions and answers', 'Short answers about Quantocos, GC³ pods, credits, the pilot, approval gates and trust.',
         p_hero(cr, 'Questions', 'Short answers,<br>in writing.', 'Search by keyword or pick a topic.', 'earth-blue', '', actions=False)
         + f'''<section class="sec s-cream fq faq" data-faq><div class="wrap"><div class="fq-bar"><div class="fq-s">{SEARCH_I}<label class="sr-only" for="fq-q">Search questions</label><input id="fq-q" type="search" placeholder="Try “credits” or “NDA”" autocomplete="off"></div><div class="seg wrapx" role="group" aria-label="Topics">{chips}</div></div>
         <p class="fq-c" role="status"></p>{body}<div class="fq-none" hidden><p class="h3">No answer matches that.</p><p class="muted">Ask us directly and you will get a written reply.</p><a class="btn btn-gold" href="/contact/">Ask a question {ARROW}</a></div></div></section>'''
         + cta_x('Still have<br>a question?', 'Bring it to a discovery call and leave with a written answer.'), crumbs=cr, image='earth-blue', extra_ld=[faq_ld([x for _, xs in groups for x in xs])])

    # book
    cr = [H, ('/book/', 'Book a call')]
    goals = [('A monthly pod', 'Recurring creative, digital or strategy work'), ('A Pilot Sprint', '14 days, 60 credits, $1,500'), ('A capability center', 'Several pods around your operating model'), ('Not sure yet', 'We will help you work it out')]
    gr = ''.join(f'<label class="opt"><input type="radio" name="goal" value="{a}"{" required" if i==0 else ""}><span><b>{a}</b><small>{e(b)}</small></span></label>' for i, (a, b) in enumerate(goals))
    nxt = [('01', 'Reply', 'We send two or three session times and ask any missing questions.'), ('02', 'Session', 'A 30 to 45 minute working session on your brief.'), ('03', 'Written view', 'You receive a suggested scope and a credit estimate.'), ('04', 'Your decision', 'If it fits, work starts with Gate 1. If not, you keep the summary.')]
    fq = pick('Who attends from your side?', 'What if we are not ready to buy?', 'Can we sign an NDA first?')
    zones = ''.join(f'<option>{z}</option>' for z in ['India (IST)', 'Gulf (GST)', 'UK and Ireland', 'Central Europe', 'US Eastern', 'US Central', 'US Pacific', 'Singapore', 'Australia (Sydney)', 'Other'])
    form = f'''<form class="form book" action="{RELAY}" method="post" data-relay data-steps novalidate aria-labelledby="book-h">
      <ol class="bk-prog" aria-hidden="true"><li class="on">Goal</li><li>Timing</li><li>You</li></ol>
      <fieldset data-step><legend id="book-h" class="form-title">What do you need?</legend><div class="opts">{gr}</div>
        <div class="field"><label for="b-out">The outcome you are accountable for</label><textarea id="b-out" name="message" required placeholder="For example: launch the new product page set before the March event"></textarea></div>
        <div class="bk-est" data-bk-est hidden><p><b></b><span></span></p><button type="button" class="link-arrow">Remove</button><input type="hidden" name="estimate"></div></fieldset>
      <fieldset data-step><legend class="form-title">When works for you?</legend>
        <div class="field"><label for="b-date">When does it have to be live? <span class="opt-l">Optional</span></label><input id="b-date" name="deadline" type="date"></div>
        <div class="two"><div class="field"><label for="b-tz">Your time zone</label><select id="b-tz" name="timezone" required><option value="" selected disabled>Select option</option>{zones}</select></div>
        <div class="field"><label for="b-win">Best time for a call</label><select id="b-win" name="window"><option>Any time</option><option>Morning</option><option>Midday</option><option>Late afternoon</option></select></div></div></fieldset>
      <fieldset data-step><legend class="form-title">Who should we reply to?</legend>
        <div class="two"><div class="field"><label for="b-name">Name</label><input id="b-name" name="name" autocomplete="name" required></div><div class="field"><label for="b-email">Company email</label><input id="b-email" name="email" type="email" autocomplete="email" required></div></div>
        <div class="field"><label for="b-co">Company <span class="opt-l">Optional</span></label><input id="b-co" name="company" autocomplete="organization"></div>
        <label class="ckb"><input type="checkbox" name="nda" value="yes"><span>Send a mutual NDA before the call</span></label></fieldset>
      <div class="hp" aria-hidden="true"><label for="b-web">Website</label><input id="b-web" name="website" tabindex="-1" autocomplete="off"></div>
      <div class="submit-row"><button class="btn btn-ghost" type="button" data-back hidden>Back</button><button class="btn btn-gold" type="button" data-next hidden>Continue {ARROW}</button><button class="btn btn-gold" type="submit">Request a call {ARROW}</button></div>
      <p class="fine">By sending, you agree to our <a href="/privacy/">privacy notice</a>.</p><p class="form-status" role="status" aria-live="polite"></p></form>'''
    bring = ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in ['The outcome you are accountable for', 'The date it has to be true, and why', 'The constraints: brand, systems, approvers, budget'])
    page('/book/', 'Book a discovery call', 'A 30 to 45 minute working session. Bring one outcome, one deadline and the constraints, and leave with a written scope.',
         f'''<section class="s-void bk dots dots-bl" aria-labelledby="ph"><div class="wrap bk-g"><div class="bk-copy">{crumbs_html(cr)}<p class="label">Discovery call</p><h1 id="ph" class="h1">Bring one real<br>brief to the call.</h1><p class="lede">30 to 45 minutes, with a written follow-up and no obligation. Three things make it useful:</p><ul class="checks">{bring}</ul></div>{form}</div></section>'''
         + list_rows(nxt, 's-cream', 'What happens next', 'Four steps, and the<br>summary is yours.') + faq_block(fq, 's-void', 'Before you book.'), crumbs=cr, image='team-boardroom', extra_ld=[faq_ld(fq)])


# ================================================================ SHOWCASE LAYER
# Scroll-driven sections. Techniques from 21st.dev (Aperture Scroll Hero, Scroll Stacking Cards), Kokonut UI
# (Background Paths, MIT) and the reference site (Pod dashboard, Magic Bento, Sector Zoom, Gate Staircase),
# rebuilt on the base's own type, colours and photos. Each one reads as a normal section without JS.
DASH_GATES = [('G1', 'Brief approval', 'done', 'Approved'), ('G2', 'Direction', 'done', 'Approved'), ('G3', 'Internal QA', 'now', 'In QA'),
              ('G4', 'Client review', '', 'Queued'), ('G5', 'Go-live', '', 'Queued')]


def pod_dash():
    rows = ''.join(f'<li class="{s}"><i>{CHECK if s == "done" else ""}</i><b>{c}</b><span>{n}</span><em>{t}</em></li>' for c, n, s, t in DASH_GATES)
    return f'''<figure class="dash glass edge-top" aria-label="Example pod dashboard"><figcaption><span><span class="dot"></span>Digital pod</span><span class="chip">Example</span></figcaption>
      <div class="dash-m"><span class="dash-a" aria-hidden="true">PM</span><p><b>Your pod manager</b><small>One contact for every request</small></p></div>
      <div class="dash-c"><p><span>Credits left this month</span><b>213.5 / 240</b></p><div class="dash-bar" aria-hidden="true"><i></i></div></div>
      <ol>{rows}</ol></figure>'''


def aperture_block():
    return f'''<section class="hx-win" id="pod-live" aria-labelledby="hx-h">
    <div class="hx-photo" aria-hidden="true">{img("delivery", "", sizes="100vw", eager=True)}</div><div class="hx-veil" aria-hidden="true"></div>
    <div class="hx-in wrap"><div class="hx-copy"><p class="label">Inside a GC³ pod</p><h2 id="hx-h" class="display">One manager.<br>Every step visible.</h2>
      <p class="lede">Brief on Monday, review on Friday. Credits, approvals and status sit in one place, so you never chase an update.</p>
      <div class="hero-actions"><a class="btn btn-gold" href="/gc3/how-it-works/">See how it works {ARROW}</a><a class="btn btn-ghost" href="/gc3/calculator/">Size a pod</a></div></div>
      {pod_dash()}</div>
  </section>'''


STACK_TAGS = [['Creative pods', 'Digital pods', 'Strategy pods'], ['Brand', 'Content', 'Motion'], ['Applied AI', 'Computer vision', 'Prototypes'], ['Workshops', 'Certification', 'Teams']]


def stack_block():
    cards = ''.join(f'''<li class="stk-card edge lit"><div class="stk-photo">{img(b["img"], "", sizes="(max-width:900px) 100vw, 56vw")}</div>
        <div class="stk-body"><div class="stk-top"><span class="stk-n" aria-hidden="true">0{i+1}</span><span class="chip">{e(b["tag"])}</span></div>
          <div><h3>{e(b["name"])}</h3><p class="stk-full">{e(b["full"])}</p><p class="stk-d">{e(b["desc"])}</p><a class="btn {"btn-gold" if i == 0 else "btn-ghost"}" href="{b["url"]}">Explore {e(b["name"])} {ARROW}</a></div></div><i class="stk-shade" aria-hidden="true"></i></li>''' for i, b in enumerate(BUSINESSES))
    return f'''<section class="stk s-void" id="group" aria-labelledby="group-h" data-stack><div class="stk-track"><div class="stk-stage"><div class="wrap stk-wrap">
    <div class="stk-head"><div><p class="label">The group</p><h2 id="group-h" class="h2">Four businesses. One standard.</h2></div><p class="stk-count" aria-hidden="true"><b>01</b> / 0{len(BUSINESSES)} <i><u></u></i></p></div>
    <ol class="stk-deck">{cards}</ol></div></div></div>
    <div class="wrap group-cta"><p class="muted">Quantocos Holdings India Pvt Ltd · Hyderabad, India</p><a class="link-arrow" href="/company/">How the group works {ARROW}</a></div></section>'''


def bento_block(surface='s-void'):
    tick = lambda xs: ''.join(f'<li>{CHECK}<span>{x}</span></li>' for x in xs)
    orbit = ''.join(f'<span class="o{i+1}">{ICONS[k]}</span>' for i, k in enumerate(['pen', 'code', 'compass', 'eye', 'agents']))
    steps = ''.join(f'<li class="{k}"><i></i><span>{n}</span><em>{"Agent" if k == "ag" else "Person"}</em></li>' for n, k in [('Read the brief', 'ag'), ('First drafts', 'ag'), ('Internal QA', 'hu'), ('Client review', 'hu'), ('Go-live', 'hu')])
    cur = '<svg viewBox="0 0 12 14"><path fill="currentColor" d="M1 1l10 6-4.5 1.2L4.6 13z"/></svg>'
    arts = [f'<div class="a-mgr"><span class="dash-a">PM</span><ul>{tick(["Monday brief", "Weekly review", "Monthly statement"])}</ul></div>',
            f'<div class="a-orb"><div class="a-ring">{orbit}</div><b>1 pod</b></div>',
            f'<div class="a-flow"><p><span>Workflow</span><span class="chip">Example</span></p><ol>{steps}</ol></div>',
            f'<div class="a-doc"><b>Landing page plan</b><i class="l1"></i><i class="l2"></i><i class="l3 sel"></i><i class="l4"></i><span class="cu cu-a">{cur}<b>Pod manager</b></span><span class="cu cu-b">{cur}<b>You</b></span></div>',
            '<div class="a-pool"><p><span>Credit pool</span><b>213.5 / 240</b></p><div class="dash-bar"><i></i></div><ul><li><span>Landing page</span><b>−17.25</b></li><li><span>SEO article</span><b>−5.75</b></li><li><span>Carousel</span><b>−3.5</b></li></ul></div>',
            '<div class="a-rep"><p><span>Monthly statement</span><span class="chip">Example</span></p><div class="a-bars"><i></i><i></i><i></i><i></i></div><p class="a-wk"><span>Week 1</span><span>2</span><span>3</span><span>4</span></p></div>']
    copy = [('One named manager', 'One person plans the month and answers for it.'), ('Specialists around the brief', 'The right people join each job.'),
            ('Agents draft. People decide.', 'Every sensitive step keeps a human approval.'), ('One shared workspace', 'Comment on the work itself, not in an inbox.'),
            ('A credit pool you can read', 'Each deliverable has a published value.'), ('A statement every month', 'What was delivered, drawn and left.')]
    cards = ''.join(f'<li class="mb-card mb-{i}"><div class="mb-art" aria-hidden="true">{a}</div><div class="mb-copy"><h3>{e(t)}</h3><p>{e(x)}</p></div></li>' for i, (a, (t, x)) in enumerate(zip(arts, copy)))
    return f'''<section class="sec {surface} mbx" aria-labelledby="mb-h"><div class="wrap">{fx_head("Operating model", "How a pod<br>runs your month.", "Six working parts behind one monthly price.", "mb-h")}<ul class="mb" data-mb>{cards}</ul></div></section>'''


def zoom_block(title='Where the work shows up.', more=True):
    link = f'<a class="link-arrow" href="/industries/">All industries {ARROW}</a>' if more else ''
    items = ''.join(f'''<li class="iz-item"><div class="iz-media">{img(x["img"], "", sizes="(max-width:900px) 100vw, 60vw")}</div>
        <div class="iz-cap"><span class="iz-n">0{i+1}</span><h3>{e(x["name"])}</h3><p>{e(x["desc"])}</p><a class="btn btn-ghost" href="/industries/{x["slug"]}/">Explore {e(x["short"].lower())} {ARROW}</a></div></li>''' for i, x in enumerate(INDUSTRIES))
    return f'''<section class="iz s-void" aria-labelledby="ind-h" data-zoom><div class="iz-stage"><div class="iz-head wrap"><div><p class="label">Industries</p><h2 id="ind-h" class="h2">{title}</h2></div>{link}</div>
    <ol class="iz-list">{items}</ol><i class="iz-bar" aria-hidden="true"></i></div></section>'''
