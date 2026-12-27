# Second feature set: brief builder, sample statement, glossary with inline terms, homepage section rail.
# Executed inside build.py's namespace after features.py, so it shares its helpers and data.
# Patterns studied on 21st.dev: prompt box with suggestions, tick-rail table of contents, line-item invoice.

# ---------------------------------------------------------------- brief builder
BRIEFS = [('Launch a product', 'We launch a new product in March and need a landing page, an explainer video and 24 social posts.'),
          ('Grow search traffic', 'Search traffic is flat. We want an SEO audit, keyword research and 6 articles a month.'),
          ('Reposition the brand', 'We are repositioning. Start with competitor research, then messaging and brand strategy.'),
          ('Automate a process', 'Automate how invoices are approved between email and our finance system.')]

def brief_block():
    flat = [(n, c, t, p) for t, p, xs in CATALOGUE for n, c in xs]
    data = ''.join(f'<li data-cr="{num(c)}" data-track="{t}" data-scoped="{0 if p else 1}">{e(n)}</li>' for n, c, t, p in flat)
    chips = ''.join(f'<button type="button" data-fill="{e(x)}">{t}</button>' for t, x in BRIEFS)
    return f'''<section class="sec s-void bb dots dots-br" id="brief" aria-labelledby="bb-h">
  <div class="wrap">
    {fx_head("Brief builder", "Describe the work.<br>See what it takes.", "Write it the way you would tell a colleague. We match your words to the published catalogue and total the credits.", "bb-h")}
    <div class="bb-grid" data-brief>
      <form class="bb-box edge lit rv" action="/book/">
        <label for="bb-t">What do you need done?</label>
        <textarea id="bb-t" rows="5" maxlength="600" placeholder="For example: a landing page, 4 SEO articles and a short explainer video" aria-describedby="bb-p"></textarea>
        <div class="bb-row"><p id="bb-p">Matched in your browser. Nothing is sent.</p><button class="btn btn-gold" type="submit">Build my brief {ARROW}</button></div>
        <div class="bb-chips" role="group" aria-label="Example briefs">{chips}</div>
        <noscript><p class="footnote">The brief builder needs JavaScript. You can still book a call and describe the work there.</p></noscript>
      </form>
      <div class="bb-out rv d-1">
        <div class="bb-empty"><p class="h3">Your brief appears here.</p><p>Deliverables, credits and the closest pod, ready to edit.</p></div>
        <div class="bb-res" hidden>
          <p class="bb-total"><b class="odo" data-odo="bb">0</b><span>credits<small data-bb-money></small></span></p>
          <ul class="bb-list"></ul>
          <p class="bb-fit"></p>
          <div class="bb-act"><a class="btn btn-gold" href="/book/" data-bb-book>Book with this brief {ARROW}</a><a class="btn btn-ghost" href="/gc3/calculator/" data-bb-edit>Edit quantities</a></div>
        </div>
        <p class="footnote">{DISCLAIMER}</p>
        <p class="sr-only" role="status" data-say></p>
      </div>
      <ul hidden data-catalogue>{data}</ul>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- sample statement
_CR = {n: c for _, _, xs in CATALOGUE for n, c in xs}
ST_POOL = 240
ST_LINES = [(1, 'Keyword research and cluster map', 1), (1, 'Technical SEO audit', 1), (2, 'SEO article', 4), (2, 'Landing page design, copy and build', 1),
            (3, 'On-page optimization', 8), (3, 'SEO article', 4), (4, 'Landing page design, copy and build', 2), (4, 'Monthly social pack (12 posts)', 2), (4, 'SEO article', 4)]

def statement_block():
    rows = ''
    left = ST_POOL
    for w, n, q in ST_LINES:
        c = _CR[n] * q
        left -= c
        rows += f'<tr data-week="{w}" data-cr="{num(c)}"><td data-l="Week">{w}</td><th scope="row">{e(n)}{f" × {q}" if q > 1 else ""}</th><td data-l="Gate"><span class="st-g">G5</span></td><td data-l="Credits">{num(c)}</td><td data-l="Value">{money(c)}</td><td data-l="Balance">{num(left)}</td></tr>'
    drawn = ST_POOL - left
    wk = ''.join(f'<button type="button" data-w="{w}" aria-pressed="{"true" if w == 4 else "false"}">Week {w}</button>' for w in range(1, 5))
    return f'''<section class="sec s-void stm dots dots-tr" id="statement" aria-labelledby="st-h">
  <div class="wrap">{fx_head("Example month", "Every credit<br>has a line.", "A Digital pod with a 240-credit pool. Step through the weeks to watch the balance move.", "st-h")}
    <div class="st-bar"><div class="seg" role="group" aria-label="Show the statement as of">{wk}</div><button type="button" class="link-arrow" data-print>Print or save as PDF</button></div>
    <article class="st-doc edge lit rv" data-statement data-pool="{ST_POOL}" aria-label="Sample monthly statement">
      <header><div><p class="st-t">Monthly statement</p><p>GC³ Digital pod · <span data-st-week>Week 4, month closed</span></p></div><p class="st-x">Sample. Not a real client.</p></header>
      <dl class="st-sum"><div><dt>Opening pool</dt><dd>{ST_POOL}</dd></div><div><dt>Drawn</dt><dd data-st="drawn">{num(drawn)}</dd></div><div><dt>Remaining</dt><dd data-st="left">{num(left)}</dd></div><div><dt>Value delivered</dt><dd data-st="value">{money(drawn)}</dd></div></dl>
      <div class="st-prog" aria-hidden="true"><i></i></div>
      <table><caption class="sr-only">Deliverables released in the sample month, with credits drawn and the balance after each</caption>
        <thead><tr><th scope="col">Week</th><th scope="col">Deliverable</th><th scope="col">Gate</th><th scope="col">Credits</th><th scope="col">Value</th><th scope="col">Balance</th></tr></thead><tbody>{rows}</tbody></table>
      <footer><p>One credit is ${CREDIT}. How a remaining balance is treated is stated in your engagement letter.</p></footer>
      <p class="sr-only" role="status" data-say></p>
    </article>
  </div>
</section>'''


# ---------------------------------------------------------------- glossary
GLOSSARY = [
    ('AI assurance note', 'A document in the contract pack that records the AI tools in scope and the points where a person reviews the work.', '/trust/'),
    ('Approval gate', 'A decision point with an owner, a question and a record. Every deliverable passes five.', '/gc3/how-it-works/#gates'),
    ('Brief', 'The written scope for a deliverable: outcome, audience, constraints and deadline. It is approved at G1.', None),
    ('Capability center', 'Several pods built around one client’s operating model, tools and standards.', '/gc3/'),
    ('Catalogue', 'The published list of deliverables and the credits each one draws.', '/gc3/calculator/#estimate'),
    ('Contract pack', 'The documents available before you sign: NDA, IP assignment, data processing agreement and AI assurance note.', '/trust/'),
    ('Credit', '$25 of published catalogue work, at the same rate in every pod. A credit is not an hour.', '/gc3/calculator/'),
    ('Credit pool', 'The number of credits in a pod each month: 120, 240 or 360 for the published pods.', '/gc3/calculator/'),
    ('Deliverable', 'A finished piece of work with a scope, a credit estimate and an approver.', None),
    ('Discovery call', 'A 30 to 45 minute working session on one real brief, followed by a written summary.', '/book/'),
    ('Engagement letter', 'The agreement that governs client work. It prevails where documents differ.', '/trust/'),
    ('G1: Brief approval', 'Scope, deliverables and a credit estimate are agreed in writing.', '/gc3/how-it-works/#gates'),
    ('G2: Direction selection', 'You choose the route before production starts.', '/gc3/how-it-works/#gates'),
    ('G3: Internal QA', 'The pod checks the work before you are asked to review it.', '/gc3/how-it-works/#gates'),
    ('G4: Client review', 'Your review window. Comments are logged and resolved.', '/gc3/how-it-works/#gates'),
    ('G5: Go-live', 'Files, sources and handover notes are released.', '/gc3/how-it-works/#gates'),
    ('GC³', 'Global Cloud Capability Center: delivery pods on a monthly subscription, run from Hyderabad.', '/gc3/'),
    ('Monthly statement', 'The written record of what was delivered, what was drawn and what remains.', '/gc3/statement/'),
    ('Pilot Sprint', 'A 14-day engagement with 60 credits for $1,500, run through the same five gates.', '/gc3/pilot/'),
    ('Pod', 'A dedicated, multi-skilled team with one manager, working inside your tools and standards.', '/gc3/'),
    ('Pod manager', 'Your one contact. They own the brief, the estimate and the month.', None),
    ('Rebalance point', 'The billing boundary, where scope and credits are adjusted for the next month.', '/gc3/how-it-works/#month'),
    ('Scoped track', 'Work priced in writing per client, such as Interactive and Automation, because systems and volume differ.', '/gc3/calculator/'),
    ('Weekly review', 'A short working session on what moved and what is blocked.', '/gc3/how-it-works/#month'),
]
slugt = lambda t: 't-' + re.sub(r'[^a-z0-9]+', '-', t.lower().replace('³', '3')).strip('-')
_DEF = {t: x for t, x, _ in GLOSSARY}
_INLINE = [('Pod manager', r'pod manager'), ('Credit pool', r'credit pool'), ('Credit', r'credits?'), ('Approval gate', r'(?:approval )?gates?'), ('Pod', r'pods?')]

def define_terms(path, body):
    """Inside GC³, trust and home intro paragraphs, the first use of a term links to its glossary entry."""
    if not (path == '/' or path.startswith(('/gc3/', '/trust/'))):
        return body
    seen = set()
    def para(m):
        spots = []
        for t, rx in _INLINE:
            h = None if t in seen else re.search(rf'\b{rx}\b', m[2], re.I)
            if h and not any(h.start() < b and a < h.end() for a, b, _ in spots):
                spots.append((h.start(), h.end(), t)); seen.add(t)
        s = m[2]
        for a, b, t in sorted(spots, reverse=True):
            s = f'{s[:a]}<a class="tm" href="/glossary/#{slugt(t)}" data-def="{e(_DEF[t])}">{s[a:b]}</a>{s[b:]}'
        return m[1] + s + '</p>'
    return re.sub(r'(<p class="lede[^"]*">)([^<]+)</p>', para, body)


RAIL = [('main', 'Top'), ('pod-live', 'Inside a pod'), ('group', 'The group'), ('one-team', 'One team'), ('pods-carousel', 'Pods'), ('caps-h', 'Capabilities'),
        ('calculator', 'Calculator'), ('brief', 'Brief builder'), ('ind-h', 'Industries'), ('ins-h', 'Insights'), ('reach', 'Time zones'), ('faq-h', 'Questions'), ('contact', 'Contact'), ('gates', 'Approval gates')]

def section_rail():
    return '<nav class="srail" aria-label="Sections on this page" data-srail><ol>' + ''.join(f'<li><a href="#{i}"><span>{t}</span></a></li>' for i, t in RAIL) + '</ol></nav>'


def build_extras():
    H, G = ('/', 'Home'), ('/gc3/', 'GC³')
    cr = [H, G, ('/gc3/statement/', 'Sample statement')]
    read = [('01', 'Lines come from the catalogue', 'Each deliverable draws the credits published for it, so you can check the arithmetic yourself.'),
            ('02', 'Released work only', 'A line appears when a deliverable passes G5. Work in progress is covered in the weekly review.'),
            ('03', 'The balance runs down the page', 'The last column shows what was left after each release, so a shortfall is visible early.')]
    page('/gc3/statement/', 'Sample monthly statement', 'See what a GC³ client receives each month: every deliverable, the credits it drew and the balance that remains.',
         hero_x(cr, 'Sample statement', 'See the paperwork<br>before the work.', 'Each month closes with a written statement: what was delivered, what was drawn and what remains.', 'data-dark', '', ('#statement', 'Read the sample'), ('/gc3/calculator/', 'Open the calculator'))
         + statement_block() + list_rows(read, 's-cream', 'How to read it', 'Three things<br>to look for.')
         + cta_x('See your own month<br>on one page.', 'Bring a real brief and we will draft the first month with you.'), crumbs=cr, image='data-dark')

    cr = [H, ('/glossary/', 'Glossary')]
    items = ''
    last = ''
    for t, x, href in GLOSSARY:
        k = t[0].upper()
        items += f'<div class="gl-i" id="{slugt(t)}" data-k="{k}"><span class="gl-k" aria-hidden="true">{k if k != last else ""}</span><dt>{e(t)}</dt><dd><p>{e(x)}</p>{f"<a class={chr(34)}link-arrow{chr(34)} href={chr(34)}{href}{chr(34)} aria-label={chr(34)}See {e(t)} in context{chr(34)}>See it in context {ARROW}</a>" if href else ""}</dd></div>'
        last = k
    page('/glossary/', 'Glossary', 'Plain definitions of the words Quantocos uses: credits, pods, gates, the pilot and the monthly statement.',
         p_hero(cr, 'Glossary', 'Plain words for<br>how we work.', 'The terms you will meet in a brief, a statement or an engagement letter.', 'vision-aerial', '', actions=False)
         + f'''<section class="sec s-cream gl" data-glossary aria-label="Terms"><div class="wrap"><div class="fq-bar"><div class="fq-s">{SEARCH_I}<label class="sr-only" for="gl-q">Search terms</label><input id="gl-q" type="search" placeholder="Try “credit” or “gate”" autocomplete="off"></div><p class="fq-c" role="status"></p></div>
         <dl class="gl-l">{items}</dl><div class="fq-none" hidden><p class="h3">No term matches that.</p><p class="muted">Ask us what it means and you will get a written reply.</p><a class="btn btn-gold" href="/contact/">Ask a question {ARROW}</a></div></div></section>'''
         + flash_block()
         + cta_x('Rather talk<br>it through?', 'Bring one real brief to a discovery call and leave with a written scope.'), crumbs=cr, image='vision-aerial',
         extra_ld=[{'@type': 'DefinedTermSet', 'name': 'Quantocos glossary', 'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': t, 'description': x} for t, x, _ in GLOSSARY]}])
