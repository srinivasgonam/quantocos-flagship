# Section templates — one distinct layout family per menu section.
# Loaded by build.py into its own namespace (exec), so it uses page(), img(), e(), ARROW, ICONS, etc. directly.
# All copy marked "illustrative" / dummy is placeholder content for the design pass (see REPORT.md).

XMARK = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="m4 4 8 8M12 4l-8 8"/></svg>'

def thumb(name, cls='thumb', alt=''):
    return f'<img class="{cls}" src="/assets/img/{name}-xs.webp" width="128" height="128" alt="{e(alt)}" loading="lazy" decoding="async">'

def related_rows(items, surface='s-void', title='Related.', label='Explore'):
    rows = ''.join(f'''<a class="rrow" href="{h}"><span class="n">0{i+1}</span><span class="t">{e(n)}</span><span class="d">{e(d)}</span><span class="circle-btn">{ARROW}</span></a>'''
                   for i, (h, n, d) in enumerate(items))
    return f'''<section class="sec {surface}"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">{e(label)}</p><h2 class="h2">{title}</h2></div></div>
      <div class="rrows rv d-1">{rows}</div></div></section>'''

def illustrative_kpis(kpis, surface='s-void', title='What good looks like.'):
    cells = ''.join(f'<div class="stat rv d-{i+1}"><dt class="sr-only">{e(l)}</dt><dd class="v">{e(v)}<small>{e(u)}</small></dd><dd><p>{e(l)}</p></dd></div>' for i, (v, u, l) in enumerate(kpis))
    return f'''<section class="sec {surface}"><div class="wrap"><div class="head-stack"><p class="label rv">Targets</p><h2 class="h2 rv d-1">{title}</h2></div>
      <dl class="stats three">{cells}</dl><p class="footnote rv">Illustrative targets used when scoping an engagement — not reported client results.</p></div></section>'''

# ============================================================== INDUSTRIES
IND_DETAIL = {
 'manufacturing': dict(
   pressures=[('Quality escapes', 'Defects found late cost the most and damage trust.'), ('Ageing expertise', 'Expert knowledge retires faster than it is written down.'), ('Disconnected plants', 'Every line runs on its own data and its own spreadsheet.')],
   uses=[('Visual inspection', 'Cameras check every part on the line and flag defects in real time.'), ('Digital work instructions', 'Step-by-step guidance on tablets, updated from engineering in minutes.'), ('Line performance view', 'One live view of output and downtime across plants and shifts.'), ('Maintenance copilots', 'Technicians ask manuals and service history questions in plain language.')],
   kpis=[('−30', '%', 'scrap through earlier detection'), ('2', '×', 'faster onboarding of new technicians'), ('1', ' view', 'across every plant and shift')]),
 'healthcare': dict(
   pressures=[('Clinician time', 'Documentation takes hours away from patients every day.'), ('Fragmented records', 'Data sits in systems that do not talk to each other.'), ('Rising expectations', 'Patients expect the ease they get from consumer apps.')],
   uses=[('Imaging workflow support', 'Prioritise and route scans so specialists see urgent cases first.'), ('Clinical documentation', 'Draft notes from structured inputs, always reviewed by a clinician.'), ('Patient journeys', 'Booking, reminders and follow-ups in one calm experience.'), ('Operations view', 'Beds, staff and theatres visible in one place.')],
   kpis=[('−25', '%', 'time spent on documentation'), ('24/7', '', 'patient self-service'), ('1', ' view', 'of daily hospital operations')]),
 'financial-services': dict(
   pressures=[('Onboarding friction', 'Customers abandon long, paper-heavy sign-ups.'), ('Regulatory load', 'Every change needs evidence, audit and sign-off.'), ('Legacy cores', 'New products wait on systems built decades ago.')],
   uses=[('Digital onboarding', 'Identity, documents and checks in one guided flow.'), ('Controls automation', 'Evidence collected and controls tested continuously.'), ('Service copilots', 'Agents answer complex questions with cited policy.'), ('Modern front ends', 'New journeys on existing cores, connected through adapters.')],
   kpis=[('−40', '%', 'onboarding drop-off'), ('100', '%', 'of controls with an evidence trail'), ('Weeks', '', 'not quarters, to launch a journey')]),
 'retail': dict(
   pressures=[('Content demand', 'Every product, market and channel needs fresh assets.'), ('Margin pressure', 'Costs rise while customers compare prices in seconds.'), ('Store blind spots', 'Shelves, queues and footfall are hard to see live.')],
   uses=[('Content at scale', 'On-brand product imagery and copy, produced weekly by a studio pod.'), ('Commerce operations', 'Catalogue, pricing and promotions run by a dedicated team.'), ('Store vision', 'Shelf gaps and queue lengths detected from existing cameras.'), ('Personal journeys', 'Offers and content matched to each customer.')],
   kpis=[('3', '×', 'asset output per month'), ('−20', '%', 'out-of-stock time'), ('1', ' engine', 'for content in every channel')]),
 'logistics': dict(
   pressures=[('Yard congestion', 'Trucks wait because nobody can see the yard.'), ('Labour shortages', 'Warehouses struggle to hire and keep people.'), ('Promise accuracy', 'Customers expect precise delivery windows.')],
   uses=[('Yard visibility', 'Cameras track trucks, docks and dwell time automatically.'), ('Warehouse copilots', 'Pickers and leads get guidance on their handhelds.'), ('Network control tower', 'Shipments, exceptions and ETAs in one live view.'), ('Document automation', 'Bills, manifests and customs papers drafted and checked.')],
   kpis=[('−35', '%', 'truck dwell time'), ('+15', '%', 'pick productivity'), ('Live', '', 'ETAs across the network')]),
 'energy': dict(
   pressures=[('Ageing assets', 'Infrastructure needs more inspection with fewer people.'), ('Field safety', 'Crews work in remote, high-risk conditions.'), ('Transition pace', 'New energy assets must connect to old systems fast.')],
   uses=[('Asset inspection', 'Drone and camera imagery analysed for faults and corrosion.'), ('Field crew copilots', 'Procedures and history on a tablet, even offline.'), ('Plant monitoring', 'Sensor data turned into early warnings.'), ('Customer experience', 'Clear billing, outage updates and self-service.')],
   kpis=[('−50', '%', 'manual inspection time'), ('0', '', 'paper procedures in the field'), ('Early', '', 'warnings instead of outages')]),
}

def ihero(crumbs, label, title, lede, image, alt, tag='SECTOR · LIVE'):
    return f'''<section class="ihero" aria-labelledby="ph">
  <div class="copy"><div class="inner">{crumbs_html(crumbs)}<p class="label">{e(label)}</p><h1 id="ph" class="h1">{title}</h1><p class="lede">{e(lede)}</p>
    <div class="hero-actions"><a class="btn btn-gold" href="/contact/">Talk to an industry lead {ARROW}</a><a class="btn btn-ghost" href="/gc3/">See GC³ pods</a></div></div></div>
  <div class="media">{img(image, alt, sizes="(max-width:820px) 100vw, 48vw", eager=True)}
    <div class="cv-box soft ibox" aria-hidden="true"><i></i><i></i><i></i><i></i><span class="tag">{e(tag)}</span></div></div>
</section>'''


def industries_index():
    crumbs = [('/', 'Home'), ('/industries/', 'Industries')]
    rows = ''.join(f'<a class="ind-row{" active" if n == 0 else ""}" href="/industries/{x["slug"]}/" data-name="{e(x["short"])}"><span class="n">0{n+1}</span>{thumb(x["img"])}<span><span class="t">{e(x["name"])}</span><span class="d">{e(x["desc"])}</span></span><span class="circle-btn">{ARROW}</span></a>' for n, x in enumerate(INDUSTRIES))
    imgs = ''.join(img(x['img'], f'{x["short"]} professional at work', 'on' if n == 0 else '', sizes='(max-width:820px) 0px, 40vw') for n, x in enumerate(INDUSTRIES))
    chips = ''.join(f'<span class="chip{" on" if n == 0 else ""}"><span class="dot"></span><span>{e(x["short"])}</span></span>' for n, x in enumerate(INDUSTRIES))
    body = (ihero(crumbs, 'Industries', 'Built for the sectors<br>that run the world.', 'Deep sector context, paired with capability that ships.', 'ind-manufacturing', 'Technician inspecting a robotic arm', 'SIX SECTORS · ONE STANDARD')
      + zoom_block('Choose your industry.', False)
      + related_rows([(f'/solutions/{s["slug"]}/', s['name'], s['desc']) for s in SOLUTIONS], 's-cream', 'Across every sector.', 'Cross-industry solutions')
      + cta_band())
    page('/industries/', 'Industries', 'Industries Quantocos serves: manufacturing, healthcare, financial services, retail, logistics and energy.', body, crumbs=crumbs, image='ind-manufacturing')

# ============================================================== CAPABILITIES
CAP_DETAIL = {
 'creative': dict(services=[('Brand systems', 'Identity, guidelines and design tokens that scale across teams.', 'studio'), ('Campaign & content', 'Always-on campaigns and social content, produced every week.', 'ind-retail'), ('Motion & 3D', 'Product films, motion systems and 3D visuals.', 'data-dark'), ('Product design', 'Research, interfaces and design systems for digital products.', 'team-boardroom')],
                  method=['Brief', 'Explore', 'Produce', 'Iterate'], deliverables=['Brand guidelines', 'Campaign toolkits', 'Social calendars', 'Product UI kits', 'Motion libraries', 'Sales decks']),
 'development': dict(services=[('Web platforms', 'Marketing sites and web apps built for speed, accessibility and search.', 'lab'), ('Mobile apps', 'Native-quality iOS and Android apps from one team.', 'ai-workforce'), ('Commerce', 'Headless storefronts and the operations behind them.', 'ind-retail'), ('Integrations & APIs', 'Adapters that connect your systems without lock-in.', 'data-dark')],
                     method=['Scope', 'Build', 'Test', 'Release'], deliverables=['Marketing sites', 'Web apps', 'iOS & Android apps', 'Headless commerce', 'API layers', 'CMS set-ups']),
 'technology': dict(services=[('Cloud engineering', 'Secure, observable platforms on the cloud you choose.', 'delivery'), ('Data & analytics', 'One trusted data layer for reporting and AI.', 'data-dark'), ('AI & automation', 'Copilots and agents with people in charge.', 'ai-workforce'), ('Computer vision', 'Cameras that count, inspect and alert in real time.', 'vision-aerial')],
                    method=['Assess', 'Architect', 'Implement', 'Operate'], deliverables=['Cloud landing zones', 'Data platforms', 'AI copilots', 'Vision pipelines', 'Runbooks', 'Cost reports']),
 'strategy': dict(services=[('Digital strategy', 'Where to play, how to win and what to build first.', 'team-boardroom'), ('Operating models', 'Teams, roles and rituals for AI-era work.', 'delivery'), ('Capability center set-up', 'Plan, staff and launch your own delivery center.', 'academy'), ('Go-to-market', 'Positioning, pricing and launch plans that land.', 'studio')],
                  method=['Diagnose', 'Design', 'Decide', 'Deliver'], deliverables=['Strategy decks', 'Roadmaps', 'Operating models', 'Business cases', 'GTM plans', 'Board papers']),
}

def chero(crumbs, label, title, lede, index_items, strip=''):
    idx = ''.join(f'<li><a href="{h}"><span class="n">0{n+1}</span><span class="t">{e(t)}</span>{ARROW}</a></li>' for n, (h, t) in enumerate(index_items))
    return f'''<section class="chero s-cream dots dots-tr" aria-labelledby="ph"><div class="wrap">
  <div class="copy">{crumbs_html(crumbs)}<p class="label">{e(label)}</p><h1 id="ph" class="h1">{title}</h1><p class="lede">{e(lede)}</p>
    <div class="hero-actions"><a class="btn btn-gold" href="/gc3/">Get a pod {ARROW}</a></div></div>
  <nav class="svc-index" aria-label="On this page"><p class="label bare">On this page</p><ol>{idx}</ol></nav>
</div>{photo_strip(strip)}</section>'''

def method_timeline(steps, surface='s-void', title='How the work moves.'):
    descs = ['Agree the outcome, the audience and what success looks like.', 'Test directions quickly, with real content and real constraints.',
             'Ship in short cycles, reviewed against your standards.', 'Measure, learn and improve every cycle.']
    st = ''.join(f'<li class="tl-step rv d-{n+1}"><span class="node" aria-hidden="true"></span><span class="mono">Step 0{n+1}</span><h3>{e(s)}</h3><p>{descs[n]}</p></li>' for n, s in enumerate(steps))
    return f'''<section class="sec {surface}"><div class="wrap"><div class="head-stack"><p class="label rv">Method</p><h2 class="h2 rv d-1">{title}</h2></div><ol class="tl">{st}</ol></div></section>'''

def pod_strip(surface='s-cream'):
    pods = ''.join(f'<a class="ps rv d-{n+1}" href="/gc3/"><span class="label bare">{e(p["name"])} pod</span><span class="price">{e(p["price"])}<small>{e(p["note"])}</small></span><span class="muted">{e(p["desc"])}</span></a>' for n, p in enumerate(GC3_PODS))
    return f'''<section class="sec {surface}"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Delivered through GC³</p><h2 class="h2">Get it as a pod.</h2></div>
      <a class="link-arrow rv d-1" href="/gc3/">Compare pods {ARROW}</a></div><div class="podstrip">{pods}</div></div></section>'''


def capabilities_index():
    crumbs = [('/', 'Home'), ('/capabilities/', 'Capabilities')]
    acc = ''.join(f'''<article class="acc-panel{" active" if n == 0 else ""}">{img(c["img"], "", sizes="(max-width:820px) 100vw, 60vw")}<div class="veil"></div>
        <button class="acc-btn" type="button" aria-expanded="{"true" if n == 0 else "false"}" aria-controls="cacc-{c["slug"]}"><span class="num">0{n+1}</span><span class="vt">{c["name"]}</span><span class="num">+</span></button>
        <div class="acc-body" id="cacc-{c["slug"]}"><p class="label">0{n+1} — Capability</p><h3 class="h2">{c["name"]}</h3>
          <div class="row"><p>{e(c["desc"])}</p><a class="btn btn-ghost btn-sm" href="/capabilities/{c["slug"]}/">Explore {c["name"].lower()} {ARROW}</a></div>
          <ul>{"".join(f"<li>{e(t)}</li>" for t in c["items"])}</ul></div></article>''' for n, c in enumerate(CAPABILITIES))
    body = (chero(crumbs, 'Capabilities', 'Four disciplines.<br>One team.', 'Creative, development, technology and strategy, staffed together so nothing is lost between hand-offs.',
                  [(f'/capabilities/{c["slug"]}/', c['name']) for c in CAPABILITIES])
      + f'<section class="sec s-cream same"><div class="wrap"><div class="acc rv" data-acc>{acc}</div></div></section>'
      + gravity_block('s-void')
      + method_timeline(['Discover', 'Shape', 'Mobilise', 'Scale'], 's-void same', 'One way of working.')
      + pod_strip()
      + cta_band('s-void'))
    page('/capabilities/', 'Capabilities', 'Creative, development, technology and strategy capabilities from Quantocos, delivered through GC³ pods.', body, crumbs=crumbs, image='studio')

# ============================================================== SOLUTIONS
SOL_DETAIL = {
 'ai-augmented-workforce': dict(before=['Experts buried in repetitive work', 'Knowledge locked in a few heads', 'Output capped by headcount'], after=['Copilots draft, people decide', 'Answers cited from your own knowledge', 'Output grows without new layers'],
    people='Specialists, reviewers, team leads', ai='Copilots, research and QA agents', platform='April · Qore'),
 'computer-vision': dict(before=['Cameras recorded, nobody watched', 'Checks done by sampling', 'Incidents found after the fact'], after=['Every frame counted and checked', 'Exceptions flagged in real time', 'A searchable record of operations'],
    people='Operators, safety and quality leads', ai='Detection, tracking and counting models', platform='APARA · GC³ Portal'),
 'data-foundations': dict(before=['Five versions of the same number', 'Reports built by hand each month', 'AI pilots stuck on bad data'], after=['One trusted layer for every metric', 'Reports that refresh themselves', 'Data ready for AI from day one'],
    people='Data owners, analysts, engineers', ai='Quality checks and lineage agents', platform='APARA · Qore'),
 'global-capability-centers': dict(before=['Vendors rotate, knowledge leaves', 'Every project restarts from zero', 'Costs rise with every change request'], after=['A dedicated team that stays', 'Your tools, standards and rituals', 'Predictable monthly cost'],
    people='Pod leads, creatives, engineers, strategists', ai='Production and QA copilots', platform='GC³ Portal · Artus'),
 'intelligent-automation': dict(before=['Copy, paste and re-key all day', 'Approvals lost in email', 'Exceptions handled by heroics'], after=['Routine steps run themselves', 'Approvals tracked end to end', 'People handle the exceptions'],
    people='Process owners and approvers', ai='Document, routing and agent workflows', platform='April · Artus'),
 'customer-experience': dict(before=['Every channel tells a different story', 'Personalisation by guesswork', 'Service queues that never shrink'], after=['One journey across channels', 'Content matched to each customer', 'Self-service that actually resolves'],
    people='CX, marketing and service teams', ai='Personalisation and service copilots', platform='Pulsar · Qore'),
}

def shero(crumbs, label, title, lede, icon, image='data-dark'):
    return f'''<section class="shero" aria-labelledby="ph">{img(image, "", sizes="100vw", eager=True)}<div class="shade" aria-hidden="true"></div>{shero_rings()}
  <div class="wrap"><div class="inner">{crumbs_html(crumbs)}<span class="sring edge lit" aria-hidden="true">{ICONS[icon]}</span><p class="label bare">{e(label)}</p>
    <h1 id="ph" class="h1">{title}</h1><p class="lede">{e(lede)}</p>
    <div class="hero-actions"><a class="btn btn-gold" href="/contact/">Plan this with us {ARROW}</a><a class="btn btn-ghost" href="#stack">How it works</a></div></div></div>
</section>'''


def solutions_index():
    crumbs = [('/', 'Home'), ('/solutions/', 'Solutions')]
    tiles = ''
    for n, s in enumerate(SOLUTIONS):
        big = n == 0
        media = f'{img(s["img"], "", "bg", sizes="(max-width:1024px) 100vw, 50vw")}<div class="veil"></div>' if big else ''
        tiles += f'''<a class="sb{" sb-big" if big else ""} edge rv d-{n%3+1}" href="/solutions/{s["slug"]}/">{media}
            <span class="sb-top"><span class="pt-ico">{ICONS[s["icon"]]}</span><span class="num">0{n+1}</span></span>
            <span class="sb-bot"><span class="sb-t">{e(s["name"])}</span><span class="sb-d">{e(s["desc"])}</span><span class="link-arrow">Explore {ARROW}</span></span></a>'''
    body = (shero(crumbs, 'Solutions', 'Outcomes, assembled<br>from people and AI.', 'Proven combinations of talent, platforms and AI that solve a specific problem.', 'spark')
      + f'<section class="sec s-cream"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Solutions</p><h2 class="h2">Pick the outcome.</h2></div></div><div class="sbento">{tiles}</div></div></section>'
      + layers_section('<div class="head-split"><div class="rv"><p class="label">How it works</p><h2 class="h2">Three layers,<br>every time.</h2></div></div>', "".join(f'<div class="layer rv d-{n+1}"><span class="lname">{a}</span><span class="lbody">{b}</span><span class="chip">{c}</span></div>' for n, (a, b, c) in enumerate([("People", "Specialists who own the outcome", "Lead"), ("AI", "Copilots and agents that take the repetition", "Multiply"), ("Platforms", "APARA, April, Qore and the GC³ Portal", "Run")])))
      + reel_block([(f'/industries/{x["slug"]}/', x['name'], x['desc'], x['img']) for x in INDUSTRIES], 'Where it runs', 'Six industries,<br>one method.', 'Swipe or drag through, and open the industry closest to yours.')
      + cta_band('s-cream'))
    page('/solutions/', 'Solutions', 'Quantocos solutions: AI-augmented workforce, computer vision, data foundations, capability centers, automation and customer experience.', body, crumbs=crumbs, image='ai-workforce')

# ============================================================== PRODUCTS
PROD_DETAIL = {
 'apara': dict(tagline='The sovereign-ready cloud layer under every Quantocos platform.', features=[('Multi-region deploys', 'Ship to the regions your customers and regulators need.'), ('Sovereign data zones', 'Keep data where the law says it lives.'), ('Built-in observability', 'Logs, traces and costs in one place.'), ('Policy as code', 'Security rules versioned and reviewed like software.'), ('Cost controls', 'Budgets and alerts before the bill arrives.'), ('One-click environments', 'Preview, staging and production in minutes.')]),
 'artus': dict(tagline='One operating system for partners, vendors and your own teams.', features=[('Partner onboarding', 'Invite, verify and activate partners in a day.'), ('Shared workspaces', 'Projects, files and decisions in one place.'), ('Contracts & SLAs', 'Commitments tracked against delivery.'), ('Access control', 'The right people see the right work.'), ('Activity feeds', 'Every change, visible and searchable.'), ('Ecosystem analytics', 'Know which partners create value.')]),
 'april': dict(tagline='Agents that work in teams, with people in charge.', features=[('Agent teams', 'Specialist agents that hand work to each other.'), ('Human approvals', 'Nothing ships without a named reviewer.'), ('Long-term memory', 'Context that carries across tasks.'), ('Tool adapters', 'Connect agents to the systems you run.'), ('Audit trails', 'Every step recorded and explainable.'), ('Evaluation suites', 'Quality measured before and after release.')]),
 'pulsar': dict(tagline='Campaigns, content and pipeline in one feedback loop.', features=[('Campaign planner', 'Plan channels, budgets and calendars together.'), ('Content studio', 'Brief, produce and approve on-brand assets.'), ('Lead scoring', 'Focus sales on the people ready to talk.'), ('Journey automation', 'Messages that follow behaviour, not schedules.'), ('Attribution', 'See which work actually moved pipeline.'), ('Sales handoff', 'Context passed cleanly to the CRM.')]),
 'qore': dict(tagline='Company knowledge that answers, cites and stays current.', features=[('Connected sources', 'Docs, wikis, tickets and drives in one index.'), ('Cited answers', 'Every answer links to where it came from.'), ('Permission-aware', 'People only see what they are allowed to.'), ('Fresh by default', 'Sources re-indexed as they change.'), ('Expert review', 'Owners approve the answers that matter.'), ('Knowledge gaps', 'See what people ask that nobody has written.')]),
 'gc3-portal': dict(tagline='Every brief, sprint and asset for your GC³ pods.', features=[('Briefs', 'Structured requests your pod can start on.'), ('Sprint boards', 'What is in progress, in review and done.'), ('Approvals', 'Comment and approve in one click.'), ('Asset library', 'Every file, versioned and searchable.'), ('Pod reporting', 'Throughput and turnaround each month.'), ('Billing', 'Invoices and plan changes in one place.')]),
}
ADAPTERS = ['AWS', 'Microsoft Azure', 'Google Cloud', 'Salesforce', 'HubSpot', 'SAP', 'Slack', 'Microsoft Teams', 'Snowflake', 'Databricks', 'Figma', 'Jira']

def app_mock(x, d):
    side = ''.join(f'<li{" class=\"on\"" if n == 0 else ""}>{e(t)}</li>' for n, (t, _) in enumerate(d['features'][:5]))
    bars = ''.join('<i></i>' for _ in range(12))
    rows = ''.join(f'<li><span>{e(t)}</span><span class="chip">{st}</span></li>' for t, st in [(d['features'][0][0], 'Live'), (d['features'][1][0], 'In review'), (d['features'][2][0], 'Queued')])
    return f'''<figure class="appmock rv" aria-label="Illustrative interface of {e(x["name"])}"><div class="am-bar"><i></i><i></i><i></i><span>{e(x["name"])} · workspace</span></div>
  <div class="am-body"><ul class="am-side">{side}</ul><div class="am-main">
    <div class="am-tiles"><div><span>Active</span><b>24</b></div><div><span>This week</span><b>138</b></div><div><span>Health</span><b>99.9%</b></div></div>
    <div class="am-chart" aria-hidden="true">{bars}</div><ul class="am-rows">{rows}</ul></div></div>
  <figcaption class="sr-only">Illustrative interface with sample data.</figcaption></figure>'''

def early_access_form(prod_name=''):
    opts = ''.join(f'<option{" selected" if p["name"] == prod_name else ""}>{e(p["name"])}</option>' for p in PRODUCTS)
    return f'''<section class="sec s-void dots dots-tr" id="early-access"><div class="wrap ea"><div class="rv"><p class="label">Early access · 2027</p><h2 class="h2">Get in early.</h2>
      <p class="lede">Platforms open to GC³ clients first, with wider release planned for Q3 2027.</p></div>
      <form class="form rv d-1" action="{RELAY}" method="post" data-relay novalidate>
        <p class="form-title">Request early access</p>
        <div class="two"><div class="field"><label for="ea-email">Company email</label><input id="ea-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div>
        <div class="field"><label for="ea-prod">Product</label><select id="ea-prod" name="product">{opts}</select></div></div>
        <div class="hp" aria-hidden="true"><label for="ea-web">Website</label><input id="ea-web" name="website" tabindex="-1" autocomplete="off"></div>
        <div class="submit-row"><p class="fine">We will only email you about early access. <a href="/privacy/">Privacy</a></p><button class="btn btn-gold" type="submit">Request access {ARROW}</button></div>
        <p class="form-status" role="status" aria-live="polite"></p></form></div></section>'''


def products_index():
    crumbs = [('/', 'Home'), ('/products/', 'Products')]
    rows = ''.join(f'''<a class="crow rv" href="/products/{x["slug"]}/"><span class="prico sm" aria-hidden="true">{ICONS[x["icon"]]}</span>
        <span class="cname"><span class="t">{e(x["name"])}</span><span class="label bare">{e(x["kind"])}</span></span><span class="cdesc">{e(x["desc"])}</span>
        <span class="chip"><span class="dot"></span>2027</span><span class="circle-btn">{ARROW}</span></a>''' for x in PRODUCTS)
    body = (f'''<section class="prhero s-void dots dots-tr" aria-labelledby="ph"><div class="wrap"><div class="inner">{crumbs_html(crumbs)}
          <span class="prico edge lit" aria-hidden="true">{ICONS["grid"]}</span><p class="label bare">Products</p><h1 id="ph" class="display">The platforms<br>under the group.</h1>
          <p class="lede">Six platforms we build once and use everywhere. External availability begins with early access in 2027.</p>
          <div class="hero-actions"><a class="btn btn-gold" href="#early-access">Request early access {ARROW}</a></div></div>{product_fan()}</div></section>'''
      + f'<section class="sec s-void same"><div class="wrap"><div class="catalog">{rows}</div></div></section>'
      + map_block()
      + early_access_form())
    page('/products/', 'Products', 'Quantocos platforms: APARA, Artus, April, Pulsar, Qore and the GC³ Portal. Early access 2027.', body, crumbs=crumbs, image='data-dark')

# ============================================================== INSIGHTS
CAT_TO_SECTION = {'Perspective': 'blog', 'Strategy': 'blog', 'Workforce': 'blog', 'Creative': 'blog', 'Research': 'research'}

def article_rows(arts):
    return ''.join(f'''<a class="arow rv" href="/insights/{a["slug"]}/" data-img="/assets/img/{a["img"]}-sm.webp"><span class="mono">{a["date"]}</span><span class="mono soft">{e(a["cat"])}</span>
        <span class="at"><span class="t">{e(a["title"])}</span><span class="d">{e(a["desc"])}</span></span><span class="mono soft">{a["read"]}</span><span class="circle-btn">{ARROW}</span></a>''' for a in arts)

def insights_page(path, crumbs, title, desc, active, arts, lead=None):
    chips = ''.join(f'<a class="fchip{" on" if active == key else ""}" href="{href}"{" aria-current=\"page\"" if active == key else ""}>{e(name)}</a>'
                    for key, name, href in [('all', 'All', '/insights/')] + [(s['slug'], s['name'], f'/insights/{s["slug"]}/') for s in INSIGHT_SECTIONS])
    lead_html = ''
    if lead:
        lead_html = f'''<a class="lead-story rv" href="/insights/{lead["slug"]}/"><span class="ls-media">{img(lead["img"], "", sizes="(max-width:820px) 100vw, 58vw")}</span>
            <span class="ls-copy"><span class="chip ink">{e(lead["cat"])}</span><span class="t">{e(lead["title"])}</span><span class="d">{e(lead["desc"])}</span><span class="mono soft">{lead["date"]} · {lead["read"]}</span><span class="link-arrow">Read {ARROW}</span></span></a>'''
    listing = f'<div class="alist">{article_rows(arts)}</div>' if arts else f'<div class="empty rv"><p class="label bare">Coming soon</p><p>Nothing published here yet. New pieces will appear on this page first.</p><a class="link-arrow" href="/insights/">Browse all insights {ARROW}</a></div>'
    body = f'''<section class="mhead s-cream" aria-labelledby="ph"><div class="wrap">{crumbs_html(crumbs)}<p class="label">Insights</p><h1 id="ph" class="h1">{title}</h1><p class="lede">{e(desc)}</p>
        <nav class="filters" aria-label="Insight types">{chips}</nav></div>{story_fan([lead] + [a for a in ARTICLES if a is not lead] if lead else ARTICLES)}</section>
      <section class="sec s-cream same"><div class="wrap">{lead_html}{listing}</div></section>''' + (reel_block([(f'/insights/{x["slug"]}/', x['title'], f'{x["cat"]}, {x["read"]}', x['img']) for x in ARTICLES], 'Keep reading', 'Across every<br>topic.', 'Swipe or drag to browse every article.', 's-cream') if active != 'all' else reading_block() + sphere_block('s-void', 'Beyond the articles', 'See where the<br>thinking is used.', 'Industries, solutions and businesses behind these pieces. Spin it, then open what faces you.')) + cta_band()
    doc_title = 'Insights' if path == '/insights/' else title.replace('<br>', ' ')
    page(path, doc_title, desc, body, crumbs=crumbs, image=(lead or ARTICLES[0])['img'])

def article_body(a):
    topic = a['title'].split(':')[0].lower()
    return [
      ('The shift', [f'{a["desc"]} It is a change we see across sectors, and it rewards teams that decide early what they will own and what they will rent.',
                     'The pattern is consistent: the first wave of pilots proves the technology works; the second wave proves whether the organisation can absorb it.']),
      ('What changes for teams', ['Roles shift from doing every step to directing and reviewing the steps that matter. That needs clear standards, short feedback loops and tools people trust.',
                                  'The teams that move fastest keep a named owner for every output, and let copilots and agents take the repetition around them.']),
      ('Where to start', [f'Pick one workflow where {topic} would remove a visible bottleneck. Measure it before you change anything, then run it for a month with a small dedicated team.',
                          'Keep what works, write down why, and only then scale it to the next team.']),
    ]


def insights_all():
    insights_page('/insights/', [('/', 'Home'), ('/insights/', 'Insights')], 'Thinking from<br>the work.', 'Perspectives, research and stories from across the group.', 'all', ARTICLES[1:], ARTICLES[0])
    for s in INSIGHT_SECTIONS:
        arts = [a for a in ARTICLES if CAT_TO_SECTION.get(a['cat']) == s['slug']]
        insights_page(f'/insights/{s["slug"]}/', [('/', 'Home'), ('/insights/', 'Insights'), (f'/insights/{s["slug"]}/', s['name'])], e(s['name']), s['desc'], s['slug'],
                      arts[1:] if len(arts) > 1 else arts if not arts else [], arts[0] if arts else None)
    for a in ARTICLES:
        article_page(a)

# ============================================================== COMPANY
VALUES = [('Standards first', 'Quality, security and brand rules are ours to keep, on every project.'), ('People lead', 'AI multiplies people; it never replaces the person who owns the outcome.'),
          ('Rent the rest', 'We build only what makes us different and rent everything else that is safe to rent.'), ('Evidence over claims', 'We show the work and the numbers, or we say nothing.')]
ROADMAP = [('2026', 'GC³ pods live', 'Creative, digital and strategy pods open to clients worldwide.'), ('Q3 2027', 'Platforms early access', 'APARA, April, Qore and the rest open beyond GC³ clients.'),
           ('Next', 'New hubs', '[PLACEHOLDER] Further delivery hubs, to be announced.')]
ROLES = [('Senior Product Designer', 'Creative', 'Hyderabad · Hybrid'), ('Full-stack Engineer', 'Development', 'Hyderabad · Remote'), ('Computer Vision Engineer', 'QRL Research Labs', 'Hyderabad'),
         ('Pod Lead, Digital', 'GC³', 'Hyderabad · Hybrid'), ('Learning Designer', 'CECL Academy', 'Remote')]
PRESS = [('2026-12-01', 'Quantocos launches GC³ delivery pods for global teams', 'Announcement'), ('2026-11-12', 'QRL Research Labs publishes notes on vision at the edge', 'Research'),
         ('2026-10-20', 'CECL Academy opens AI-era work programmes', 'Announcement')]
PARTNER_TYPES = [('Technology partners', 'Platforms and clouds our adapters connect to.', 'chip'), ('Referral partners', 'Advisors and firms who introduce clients to the group.', 'handshake'),
                 ('Studio partners', 'Specialist studios that join GC³ pods for peak demand.', 'pen')]

def mhero(crumbs, label, statement, sub):
    return f'''<section class="mhero s-cream dots dots-tr" aria-labelledby="ph"><div class="wrap">{crumbs_html(crumbs)}<p class="label">{e(label)}</p>
  <h1 id="ph" class="display">{statement}</h1><div class="msub"><p class="lede">{e(sub)}</p><a class="link-arrow" href="/contact/">Talk to us {ARROW}</a></div></div>{photo_cols(label)}</section>'''

def earth_band(text):
    a, b = text.split(" to ", 1)
    return f'''<div class="q2c" data-q2c><section class="eband" aria-label="Quantum to Cosmos"><img src="/assets/img/earth-blue.webp" srcset="/assets/img/earth-blue-sm.webp 960w, /assets/img/earth-blue.webp 2560w" sizes="100vw" width="2560" height="1429" alt="" loading="lazy" decoding="async">
  {ATOM}<div class="wrap"><p class="label">Quantum → Cosmos</p><p class="eb-t"><span>{a}</span> <span>to {b}</span></p></div></section></div>'''

def group_rows():
    return '<div class="grows">' + ''.join(f'''<a class="grow rv" href="{b["url"]}"><span class="gimg">{img(b["img"], "", sizes="(max-width:820px) 100vw, 280px")}</span>
        <span class="gname"><span class="label bare">0{n+1} — {e(b["tag"])}</span><span class="t">{e(b["full"])}</span></span><span class="gdesc">{e(b["desc"])}</span><span class="circle-btn">{ARROW}</span></a>''' for n, b in enumerate(BUSINESSES)) + '</div>'

def values_block(surface='s-void'):
    v = ''.join(f'<div class="val rv d-{n+1}"><span class="num">0{n+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for n, (t, d) in enumerate(VALUES))
    return f'<section class="sec {surface} dots dots-bl"><div class="wrap"><div class="head-stack"><p class="label rv">Values</p><h2 class="h2 rv d-1">How we decide.</h2></div><div class="vals">{v}</div></div></section>'

def roadmap_block(surface='s-cream'):
    st = ''.join(f'<li class="tl-step rv d-{n+1}"><span class="node" aria-hidden="true"></span><span class="mono">{e(y)}</span><h3>{e(t)}</h3><p>{e(d)}</p></li>' for n, (y, t, d) in enumerate(ROADMAP))
    return f'<section class="sec {surface}"><div class="wrap"><div class="head-stack"><p class="label rv">Roadmap</p><h2 class="h2 rv d-1">Where we are going.</h2></div><ol class="tl three">{st}</ol></div></section>'

def narrative(label, title, paras, surface='s-cream'):
    ps = ''.join(f'<p>{e(p)}</p>' for p in paras)
    return f'<section class="sec {surface}"><div class="wrap narr"><div class="nlabel"><p class="label">{e(label)}</p></div><div><h2 class="h2 rv">{title}</h2><div class="nbody rv d-1">{ps}</div></div></div></section>'

def company_index():
    crumbs = [('/', 'Home'), ('/company/', 'Company')]
    links = [(f'/company/{c["slug"]}/', c['name'], c['desc']) for c in COMPANY]
    body = (mhero(crumbs, 'Company', 'We build capability,<br>not dependency.', 'Quantocos Holdings India Pvt Ltd is a group of four capability businesses under one standard, headquartered in Hyderabad and built for the world.')
      + forms_block()
      + earth_band('From the smallest unit of work to the widest possible reach.')
      + f'<section class="sec s-cream"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">The group</p><h2 class="h2">Four businesses.</h2></div></div>{group_rows()}</div></section>'
      + values_block() + roadmap_block() + sphere_block()
      + related_rows(links, 's-cream', 'Inside the company.', 'Company'))
    page('/company/', 'Company', 'About Quantocos Holdings: four capability businesses — GC³, Pixerio, QRL Research Labs and CECL Academy — under one standard.', body, crumbs=crumbs, image='earth-blue')



# ============================================================== SHARED (from research: research/TEMPLATE_REFERENCES.md)
GLOBE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/></svg>'

def subnav(items, cta_href='#connect', cta_label='Talk to us'):
    """Sticky in-page section nav with a docked CTA (Accenture / McKinsey / IBM pattern)."""
    links = ''.join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in items)
    return f'''<nav class="subnav" aria-label="On this page" data-subnav><div class="wrap"><ul>{links}</ul>
  <a class="btn btn-gold btn-sm" href="{cta_href}">{e(cta_label)} {ARROW}</a></div></nav>'''

CONNECT = {
 'industry': ('Talk to an industry lead.', ['A lead who knows your sector', 'A scoped first pod within a week', 'No long lock-in']),
 'capability': ('Brief a pod.', ['Senior specialists from day one', 'Your tools and standards', 'Monthly, cancel any cycle']),
 'solution': ('Plan this with us.', ['Two-week discovery', 'Fixed scope for the first cycle', 'People, AI and platforms included']),
 'talent': ('Introduce yourself.', ['Small senior pods', 'Learning time through CECL', 'Hyderabad and remote']),
 'company': ('Start a conversation.', ['One reply within a business day', 'The right business from the group', 'Clear next steps']),
}

def connect_block(kind='industry', surface='s-void'):
    title, benefits = CONNECT[kind]
    ben = ''.join(f'<li>{CHECK}<span>{e(b)}</span></li>' for b in benefits)
    steps = ''.join(f'<li><span class="n">0{n+1}</span><span><b>{t}</b><br>{d}</span></li>' for n, (t, d) in enumerate([
        ('We reply', 'A partner answers within one business day.'), ('We scope', 'A 30-minute call to agree the outcome and the team.'), ('We start', 'Your pod is mobilised and working within days.')]))
    return f'''<section class="sec {surface} connect dots dots-tr" id="connect"><div class="wrap cgrid">
  <div class="rv"><p class="label">Connect</p><h2 class="h2">{title}</h2>
    <p class="label bare cl">Your benefits</p><ul class="checks">{ben}</ul>
    <p class="label bare cl">What happens next</p><ol class="next">{steps}</ol></div>
  <form class="form rv d-1" action="{RELAY}" method="post" data-relay novalidate>
    <p class="form-title">Schedule a free consultation</p>
    <input type="hidden" name="source" value="{e(kind)}">
    <div class="two"><div class="field"><label for="c-name">Name</label><input id="c-name" name="name" autocomplete="name" required placeholder="Your name"></div>
    <div class="field"><label for="c-email">Company email</label><input id="c-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div></div>
    <div class="field"><label for="c-co">Company / Organization</label><input id="c-co" name="company" autocomplete="organization" placeholder="Company"></div>
    <div class="field"><label for="c-msg">Message</label><textarea id="c-msg" name="message" placeholder="To better assist you, please describe how we can help…"></textarea></div>
    <div class="hp" aria-hidden="true"><label for="c-web">Website</label><input id="c-web" name="website" tabindex="-1" autocomplete="off"></div>
    <div class="submit-row"><p class="fine">By sending, you agree to our <a href="/privacy/">privacy notice</a>.</p><button class="btn btn-gold" type="submit">Send {ARROW}</button></div>
    <p class="form-status" role="status" aria-live="polite"></p></form>
</div></section>'''

def insight_cards(arts, surface='s-cream', title='What’s trending.', sid='insights'):
    cs = ''.join(f'''<a class="icard rv d-{n+1}" href="/insights/{a["slug"]}/"><span class="ic-media">{img(a["img"], "", sizes="(max-width:820px) 100vw, 33vw")}</span>
        <span class="chip ink">{e(a["cat"])}</span><span class="t">{e(a["title"])}</span><span class="mono soft">{a["date"]} · {a["read"]}</span></a>''' for n, a in enumerate(arts))
    return f'''<section class="sec {surface}" id="{sid}"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Insights</p><h2 class="h2">{title}</h2></div>
      <a class="link-arrow rv d-1" href="/insights/">All insights {ARROW}</a></div><div class="icards">{cs}</div></div></section>'''

def statement(text, sid='overview', surface='s-void', label='Overview'):
    return f'<section class="sec {surface} statement" id="{sid}"><div class="wrap"><p class="label rv">{e(label)}</p><p class="st-text rv d-1">{text}</p></div></section>'

# ============================================================== INDUSTRIES (Accenture industry page + old-site conversion)
IND_STATEMENT = {
 'manufacturing': 'Plants that see every part, guide every technician and share one version of the truth.',
 'healthcare': 'Clinicians back with patients, records that connect, and journeys that feel calm.',
 'financial-services': 'Onboarding in minutes, controls with evidence, and new journeys on the cores you already run.',
 'retail': 'Content at the speed of commerce, and stores that sense what is happening on the shelf.',
 'logistics': 'Yards, warehouses and networks you can see — and act on — in real time.',
 'energy': 'Assets inspected by machines, crews guided in the field, and warnings before outages.',
}
UC_KICKERS = ['Vision', 'Workforce', 'Operations', 'Experience']

def industry_detail(i):
    d = IND_DETAIL[i['slug']]
    crumbs = [('/', 'Home'), ('/industries/', 'Industries'), (f'/industries/{i["slug"]}/', i['name'])]
    pressures = ''.join(f'<div class="pr rv d-{n+1}"><span class="num">0{n+1}</span><h3>{e(t)}</h3><p>{e(x)}</p></div>' for n, (t, x) in enumerate(d['pressures']))
    def kcard(n):
        t, x = d['uses'][n]
        return f'<article class="kcard rv"><span class="kbar" aria-hidden="true"></span><p class="label bare">{UC_KICKERS[n]}</p><h3>{e(t)}</h3><p>{e(x)}</p><a class="link-arrow" href="#connect">Discuss this {ARROW}</a></article>'
    side_img = {'manufacturing': 'ai-workforce', 'healthcare': 'lab', 'financial-services': 'data-dark', 'retail': 'studio', 'logistics': 'vision-aerial', 'energy': 'delivery'}[i['slug']]
    kgrid = (kcard(0) + f'<div class="ktile rv">{img(i["img"], "", sizes="(max-width:820px) 100vw, 50vw")}</div>'
             + kcard(1) + kcard(2)
             + f'<div class="ktile rv">{img(side_img, "", sizes="(max-width:820px) 100vw, 50vw")}</div>' + kcard(3))
    sols = ''.join(f'<a class="chip ink" href="/solutions/{s["slug"]}/">{e(s["name"])}</a>' for s in SOLUTIONS[:4])
    body = (ihero(crumbs, 'Industry', e(i['name']), i['desc'], i['img'], f'{i["short"]} professional at work', f'{i["short"].upper()} · IN FOCUS')
      + subnav([('overview', 'Overview'), ('priorities', 'Priorities'), ('what-we-do', 'What we do'), ('targets', 'Targets'), ('insights', 'Insights'), ('connect', 'Connect')])
      + statement(e(IND_STATEMENT[i['slug']]), label=f'{i["short"]} now')
      + f'''<section class="sec s-cream" id="priorities"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Priorities</p><h2 class="h2">What leaders in {e(i["short"].lower())}<br>are up against.</h2></div></div>
          <div class="pressures">{pressures}</div></div></section>'''
      + f'''<section class="sec s-cream same" id="what-we-do"><div class="rail" data-rail><div class="rail-stage"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">What we do</p><h2 class="h2">Where we help.</h2></div>
          <p class="lede rv d-1">Four use cases we deliver today, each run by a dedicated pod with AI in the loop.</p></div></div><div class="rail-view wrap"><div class="kgrid">{kgrid}</div></div><i class="rail-bar" aria-hidden="true"></i></div></div>
          <div class="wrap"><div class="usedby rv"><p class="label bare">Solutions used</p><div class="chips">{sols}</div></div></div></section>'''
      + flow_block(i['slug'], 's-cream same')
      + f'<div id="targets">{illustrative_kpis(d["kpis"])}</div>'
      + insight_cards(ARTICLES[:3])
      + connect_block('industry'))
    page(f'/industries/{i["slug"]}/', i['name'], i['desc'], body, crumbs=crumbs, image=i['img'])

# ============================================================== CAPABILITIES (McKinsey capability page)
OFFER_DESC = 'Scoped, staffed and delivered in monthly cycles.'

def capability_detail(c):
    d = CAP_DETAIL[c['slug']]
    crumbs = [('/', 'Home'), ('/capabilities/', 'Capabilities'), (f'/capabilities/{c["slug"]}/', c['name'])]
    idx = [(f'#svc-{n+1}', t) for n, (t, _, _) in enumerate(d['services'])]
    rows = ''.join(f'''<article class="zrow" id="svc-{n+1}"><div class="zmedia rv">{img(im, "", sizes="(max-width:820px) 100vw, 45vw")}</div>
        <div class="zcopy rv d-1"><span class="num">0{n+1}</span><h3>{e(t)}</h3><p>{e(x)}</p><a class="link-arrow" href="#connect">Brief us on {e(t.lower())} {ARROW}</a></div></article>''' for n, (t, x, im) in enumerate(d['services']))
    offers = ''.join(f'<li class="rv"><span class="n">0{n+1}</span><span class="t">{e(x)}</span><span class="d">{OFFER_DESC}</span></li>' for n, x in enumerate(d['deliverables']))
    body = (chero(crumbs, 'Capability', e(c['name']) + '.', c['desc'], idx, c['slug'])
      + subnav([('overview', 'Overview'), ('approach', 'Approach'), ('offerings', 'Offerings'), ('method', 'Method'), ('pods', 'Pods'), ('connect', 'Connect')], '#connect', 'Brief a pod')
      + statement(f'{e(c["name"])} at Quantocos is one senior team working inside your standards, with AI taking the repetition so people can take the decisions.')
      + f'<section class="sec s-cream" id="approach"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Approach</p><h2 class="h2">What we do.</h2></div></div><div class="zig" data-zig>{rows}{cap_stage(c["slug"])}</div></div></section>'
      + f'''<section class="sec s-cream same" id="offerings"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Offerings</p><h2 class="h2">What you can buy.</h2></div></div>
          <ol class="offers">{offers}</ol></div></section>'''
      + cap_lab(c['slug'])
      + f'<div id="method">{method_timeline(d["method"])}</div>'
      + f'<div id="pods">{pod_strip("s-cream")}</div>'
      + insight_cards(ARTICLES[1:4], 's-cream same', 'Thinking on this.')
      + connect_block('capability'))
    page(f'/capabilities/{c["slug"]}/', c['name'], c['desc'], body, crumbs=crumbs, image=c['img'])

# ============================================================== SOLUTIONS
def solution_detail(s):
    d = SOL_DETAIL[s['slug']]
    crumbs = [('/', 'Home'), ('/solutions/', 'Solutions'), (f'/solutions/{s["slug"]}/', s['name'])]
    before = ''.join(f'<li>{XMARK}<span>{e(x)}</span></li>' for x in d['before'])
    after = ''.join(f'<li>{CHECK}<span>{e(x)}</span></li>' for x in d['after'])
    layers = [('People', d['people'], 'Lead, review, decide'), ('AI', d['ai'], 'Draft, detect, route'), ('Platforms', d['platform'], 'Run, secure, measure')]
    stack = ''.join(f'<div class="layer rv d-{n+1}"><span class="lname">{e(a)}</span><span class="lbody">{e(b)}</span><span class="chip">{e(c)}</span></div>' for n, (a, b, c) in enumerate(layers))
    scen = ''.join(f'''<article class="scen rv d-{n+1}"><span class="scen-media">{img(INDUSTRIES[k]["img"], "", sizes="(max-width:820px) 100vw, 33vw")}</span>
        <p class="label bare">Scenario · {e(INDUSTRIES[k]["short"])}</p><h3>{e(d["after"][n])}</h3><p>{e(d["before"][n])} — fixed with a pod, an AI layer and a platform.</p></article>''' for n, k in enumerate([0, 3, 4]))
    inds = ''.join(f'<a class="ichip" href="/industries/{i["slug"]}/">{thumb(i["img"])}<span>{e(i["short"])}</span></a>' for i in INDUSTRIES)
    faq = [(f'How long does a {s["name"].lower()} engagement take to start?', 'Most start with a two-week discovery, followed by a pod working in monthly cycles.'),
           ('Do we need to replace our existing tools?', 'No. We own the adapters, so the solution connects to what you already run.'),
           ('Who owns the output?', 'You do. Code, content, models and data produced for you belong to you.')]
    body = (shero(crumbs, 'Solution', e(s['name']), s['desc'], s['icon'])
      + subnav([('shift', 'The shift'), ('stack', 'How it works'), ('scenarios', 'Scenarios'), ('applied', 'Industries'), ('faq-h', 'FAQ'), ('connect', 'Connect')], '#connect', 'Plan this with us')
      + f'''<section class="sec s-cream" id="shift"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">The shift</p><h2 class="h2">From this,<br>to this.</h2></div></div>
          <div class="shift">{before_after(s["img"], s["name"])}<div class="compare"><div class="cmp before rv"><p class="label bare">Before</p><ul>{before}</ul></div><span class="cmp-arrow" aria-hidden="true">{ARROW}</span>
          <div class="cmp after rv d-1"><p class="label bare">After</p><ul>{after}</ul></div></div></div></div></section>'''
      + flow_block(s['slug'], 's-cream same')
      + layers_section('''<div class="head-split"><div class="rv"><p class="label">How it works</p><h2 class="h2">People, AI<br>and platforms.</h2></div>
          <p class="lede rv d-1">Every solution is the same three layers, tuned to the problem: people set direction, AI takes the repetition, platforms keep it running.</p></div>''', stack)
      + f'''<section class="sec s-cream" id="scenarios"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Scenarios</p><h2 class="h2">What it looks like.</h2></div>
          <p class="footnote rv d-1">Illustrative scenarios, not client case studies.</p></div><div class="scens">{scen}</div></div></section>'''
      + orbit_section(inds, s['icon'])
      + faq_block(faq, 's-cream same', 'Before you start.', 'Questions')
      + connect_block('solution'))
    page(f'/solutions/{s["slug"]}/', s['name'], s['desc'], body, crumbs=crumbs, image=s['img'], extra_ld=[faq_ld(faq)])

# ============================================================== PRODUCTS (IBM product page)
def product_detail(x):
    d = PROD_DETAIL[x['slug']]
    crumbs = [('/', 'Home'), ('/products/', 'Products'), (f'/products/{x["slug"]}/', x['name'])]
    feats = ''.join(f'<div class="feat rv d-{n%3+1}"><span class="num">0{n+1}</span><h3>{e(t)}</h3><p>{e(dd)}</p></div>' for n, (t, dd) in enumerate(d['features']))
    proof = ''.join(f'<div class="proof rv d-{n+1}"><span class="label bare">{k}</span><span class="t">{t}</span><span class="d">{dd}</span></div>' for n, (k, t, dd) in enumerate([
        ('Roadmap', 'Early access in 2027', 'Open to GC³ clients first, then wider release in Q3 2027.'),
        ('Security', 'Built on group standards', 'Identity, audit and data residency shared across every platform.'),
        ('Included', 'With GC³ pods', 'Pods already work on these platforms; you see the output, not the plumbing.')]))
    uc = [('Operations', 'ops', f'Teams use {x["name"]} to run the day-to-day: {d["features"][0][0].lower()} and {d["features"][1][0].lower()} in one place.', 'delivery'),
          ('Leaders', 'lead', f'Leaders get {d["features"][4][0].lower()} without asking for a report, and decide from one source.', 'team-boardroom'),
          ('IT & security', 'it', f'{d["features"][3][0]} and {d["features"][5][0].lower()} keep {x["name"]} inside your rules.', 'data-dark')]
    tabs = ''.join(f'<button class="tab" role="tab" id="t-{k}" aria-selected="{"true" if n == 0 else "false"}" aria-controls="p-{k}"{"" if n == 0 else " tabindex=\"-1\""} type="button">For {e(t)}</button>' for n, (t, k, _, _) in enumerate(uc))
    panels = ''.join(f'<div class="tabpanel ucp" role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if n == 0 else " hidden"}><div><h3>For {e(t)}</h3><p>{e(txt)}</p><a class="link-arrow" href="#early-access">Request early access {ARROW}</a></div><div class="ucp-media">{img(im, "", sizes="(max-width:820px) 100vw, 45vw")}</div></div>' for n, (t, k, txt, im) in enumerate(uc))
    body = (f'''<section class="prhero s-void dots dots-tr" aria-labelledby="ph"><div class="wrap"><div class="inner">{crumbs_html(crumbs)}
          <span class="prico edge lit" aria-hidden="true">{ICONS[x["icon"]]}</span><p class="label bare">{e(x["kind"])}</p><h1 id="ph" class="display">{e(x["name"])}</h1>
          <p class="lede">{e(d["tagline"])}</p><div class="hero-actions"><a class="btn btn-gold" href="#early-access">Request early access {ARROW}</a><span class="chip"><span class="dot"></span>Early access · 2027</span></div></div>
          {app_mock(x, d)}</div></section>'''
      + subnav([('overview', 'Overview'), ('features', 'Features'), ('use-cases', 'Use cases'), ('adapters', 'Adapters'), ('early-access', 'Early access')], '#early-access', 'Request access')
      + f'<section class="sec s-void same" id="overview"><div class="wrap"><div class="proofs">{proof}</div></div></section>'
      + f'<section class="sec s-cream" id="features"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Features</p><h2 class="h2">What {e(x["name"])} does.</h2></div><p class="lede rv d-1">{e(x["desc"])}</p></div><div class="fgrid">{feats}</div></div></section>'
      + flow_block(x['slug'], 's-cream same', 'How a request<br>would move.')
      + f'''<section class="sec s-void" id="use-cases"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Use cases</p><h2 class="h2">Who uses it.</h2></div></div>
          <div class="tabs rv" role="tablist" aria-label="Use cases">{tabs}</div><div class="tabpanels">{panels}</div></div></section>'''
      + f'<section class="sec s-cream" id="adapters"><div class="wrap adapt"><div class="rv"><p class="label">Adapters</p><h2 class="h2">Planned connections.</h2><p class="footnote">Adapter roadmap for early access; availability confirmed per client.</p></div>{adapter_beams(ADAPTERS, x["icon"])}</div></section>'
      + layer_block(x['slug'])
      + early_access_form(x['name'])
      + related_rows([(f'/products/{o["slug"]}/', f'{o["name"]} — {o["kind"]}', o['desc']) for o in PRODUCTS if o is not x][:4], 's-cream', 'More platforms.', 'Products'))
    page(f'/products/{x["slug"]}/', f'{x["name"]} — {x["kind"]}', x['desc'], body, crumbs=crumbs, image='data-dark',
         extra_ld=[{'@type': 'SoftwareApplication', 'name': x['name'], 'applicationCategory': 'BusinessApplication', 'description': x['desc'], 'publisher': {'@id': f'{BASE}/#org'}, 'releaseNotes': 'Early access 2027'}])

# ============================================================== INSIGHTS ARTICLE (McKinsey article)
def article_page(a):
    from urllib.parse import quote
    crumbs = [('/', 'Home'), ('/insights/', 'Insights'), (f'/insights/{a["slug"]}/', a['title'])]
    url = f'{BASE}/insights/{a["slug"]}/'
    secs = article_body(a)
    toc = ''.join(f'<li><a href="#s{n+1}">{e(h)}</a></li>' for n, (h, _) in enumerate(secs))
    take = ''.join(f'<li>{CHECK}<span>{e(t)}</span></li>' for t in ['Start with one visible bottleneck, not a platform.', 'Name an owner for every output an AI touches.', 'Measure before and after, then scale what worked.'])
    prose = f'<aside class="takeaways" aria-label="Key takeaways"><p class="label bare">Key takeaways</p><ul>{take}</ul></aside>'
    for n, (h, ps) in enumerate(secs):
        prose += f'<h2 id="s{n+1}">{e(h)}</h2>' + ''.join(f'<p>{e(p)}</p>' for p in ps)
        if n == 0:
            prose += '<blockquote class="pullquote"><p>Own the standards. Own the adapters. Own the experience. Rent everything else that can be safely rented.</p><cite>Quantocos operating rule</cite></blockquote>'
    prose += '<div class="about-piece"><p class="label bare">About this piece</p><p>Written by the Quantocos Insights team from patterns seen across GC³ pods and QRL Research Labs. [Dummy article for the design pass — final copy from the editorial team.]</p></div>'
    rail = ''.join(f'<li><a href="/insights/{r["slug"]}/"><span class="n">0{n+1}</span><span>{e(r["title"])}</span></a></li>' for n, r in enumerate([x for x in ARTICLES if x is not a][:4]))
    share = (f'<a href="https://www.linkedin.com/sharing/share-offsite/?url={quote(url, safe="")}" rel="noopener" target="_blank">LinkedIn</a>'
             f'<a href="https://x.com/intent/post?url={quote(url, safe="")}" rel="noopener" target="_blank">X</a>'
             f'<a href="mailto:?subject={quote(a["title"])}&amp;body={quote(url, safe="")}">Email</a>'
             f'<button type="button" class="copy-link" data-url="{url}">Copy link</button>')
    body = f'''<article>
      <header class="ahead s-cream"><div class="wrap"><div class="inner">{crumbs_html(crumbs)}<span class="chip ink">{e(a["cat"])}</span><h1 class="h1">{e(a["title"])}</h1>
        <p class="lede">{e(a["desc"])}</p></div>
        <div class="byline"><p class="mono soft"><span>{a["date"]}</span> · <span>{a["read"]} read</span> · <span>By Quantocos Insights</span></p>{LISTEN_BTN}<div class="share" aria-label="Share">{share}</div></div>
        <figure class="afig">{img(a["img"], "", sizes="(max-width:1360px) 100vw, 1264px", eager=True)}</figure></div></header>
      <section class="sec s-cream same"><div class="wrap abody3"><nav class="atoc" aria-label="On this page"><p class="label bare">On this page</p><ol>{toc}</ol></nav>
        <div class="prose">{prose}</div>
        <aside class="arail" aria-label="More to read"><p class="label bare">Most read</p><ol>{rail}</ol>
          <div class="dl"><p class="label bare">Download</p><p>PDF version coming with the final copy.</p></div></aside></div></section>
    </article>{LISTEN_BAR}''' + cta_band()
    ld = [{'@type': 'Article', 'headline': a['title'], 'datePublished': a['date'], 'author': {'@id': f'{BASE}/#org'}, 'publisher': {'@id': f'{BASE}/#org'}, 'image': f'{BASE}/assets/img/{a["img"]}.webp'}]
    page(f'/insights/{a["slug"]}/', a['title'], a['desc'], body, crumbs=crumbs, extra_ld=ld, image=a['img'])

# ============================================================== COMPANY (old-site about timeline + careers benefits)
STORY = [('The idea', 'Most companies rent their ability to improve, one project at a time. We set out to build a group that keeps that ability.', 'team-boardroom'),
         ('The rule', 'Own the standards, the adapters and the experience. Rent everything else that can be safely rented.', 'data-dark'),
         ('The group', 'Four businesses — delivery, studio, research and learning — working to one standard from Hyderabad.', 'delivery'),
         ('Quantum to Cosmos', 'From the smallest unit of work to the widest possible reach. [PLACEHOLDER] Founding dates and milestones from Ravi.', 'earth-hero-sm')]
BENEFITS = [('Learning time', 'Weekly hours and programmes through CECL Academy.'), ('Hybrid by default', 'Hyderabad studio days plus remote focus time.'), ('Health cover', 'Medical cover for you and your family.'),
            ('AI tools', 'The best copilots and agents, paid for by us.'), ('Pod autonomy', 'Small senior teams that own their output.'), ('Annual gathering', 'One week a year where the whole group meets.'),
            ('Paid leave', 'Generous leave, plus public holidays.'), ('Referral bonus', 'Bring great people, share the reward.')]

def story_timeline():
    items = ''
    for n, (t, d, im) in enumerate(STORY):
        media = f'<img src="/assets/img/{im}.webp" width="960" height="540" alt="" loading="lazy" decoding="async">' if im.endswith('-sm') else img(im, "", sizes="(max-width:820px) 100vw, 40vw")
        items += f'<li class="st rv"><span class="st-dot" aria-hidden="true"></span><div class="st-media">{media}</div><div class="st-copy"><span class="mono soft">0{n+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div></li>'
    return f'<section class="sec s-cream same" id="story"><div class="wrap"><div class="head-stack"><p class="label rv">Our story</p><h2 class="h2 rv d-1">How we got here.</h2></div><ol class="stline">{items}</ol></div></section>'

def company_page(c):
    crumbs = [('/', 'Home'), ('/company/', 'Company'), (f'/company/{c["slug"]}/', c['name'])]
    slug = c['slug']
    if slug == 'about':
        hero = mhero(crumbs, 'About', 'Owning the standards.<br>Renting the rest.', c['desc'])
        mid = (subnav([('story', 'Story'), ('values', 'Values'), ('roadmap', 'Roadmap'), ('connect', 'Connect')]) + story_timeline()
               + morph_block() + f'<div id="values">{values_block("s-void same")}</div><div id="roadmap">{roadmap_block()}</div>' + connect_block('company'))
    elif slug == 'careers':
        hero = mhero(crumbs, 'Careers', 'Do the best work<br>of your career.', c['desc'])
        ben = ''.join(f'<div class="ben rv d-{n%4+1}"><span class="num">0{n+1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for n, (t, d) in enumerate(BENEFITS))
        rows = ''.join(f'<a class="role rv" href="#connect"><span class="t">{e(r)}</span><span class="mono soft">{e(t)}</span><span class="mono soft">{e(l)}</span><span class="circle-btn">{ARROW}</span></a>' for r, t, l in ROLES)
        mid = (subnav([('roles', 'Open roles'), ('benefits', 'Benefits'), ('how', 'How we work'), ('connect', 'Apply')], '#connect', 'Introduce yourself')
               + f'<section class="sec s-cream same" id="roles"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Open roles</p><h2 class="h2">Join a pod.</h2></div><p class="footnote rv d-1">Sample roles for the design pass.</p></div>{board_rows(ROLES, [("Role", 24), ("Team", 17), ("Location", 19)], 1)}</div></section>'
               + role_finder()
               + f'<section class="sec s-void dots dots-bl" id="benefits"><div class="wrap"><div class="head-stack"><p class="label rv">Benefits</p><h2 class="h2 rv d-1">What you get.</h2></div><div class="bens">{ben}</div><p class="footnote rv">Benefits shown are a design-pass draft; final package confirmed per location.</p></div></section>'
               + f'<div id="how">{narrative("How we work", "Specialists, with AI on your side.", ["You work in a small, senior pod with a named lead and a clear standard.", "Copilots and agents take the repetition so you can spend your time on the decisions that matter.", "Every role includes time for learning through CECL Academy."], "s-cream")}</div>'
               + connect_block('talent'))
    elif slug == 'partners':
        hero = mhero(crumbs, 'Partners', 'Better together,<br>on one standard.', c['desc'])
        cards_html = ''.join(f'<div class="card rv d-{n+1}"><span class="pt-ico">{ICONS[ic]}</span><h3>{e(t)}</h3><p>{e(d)}</p><a class="link-arrow" href="#connect">Talk to us {ARROW}</a></div>' for n, (t, d, ic) in enumerate(PARTNER_TYPES))
        mid = (f'<section class="sec s-void same"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Partner types</p><h2 class="h2">Build with the group.</h2></div></div><div class="cards">{cards_html}</div></div></section>'
               + narrative('Principles', 'Partnerships that keep standards.', ['Every partner works to the same quality, security and brand rules as our own teams.', 'We publish clear referral and revenue terms before work starts.'], 's-cream')
               + connect_block('company'))
    else:  # newsroom
        hero = mhero(crumbs, 'Newsroom', 'News from<br>the group.', c['desc'])
        rows = ''.join(f'<a class="role rv" href="#connect"><span class="mono">{d}</span><span class="t">{e(t)}</span><span class="mono soft">{e(k)}</span><span class="circle-btn">{ARROW}</span></a>' for d, t, k in PRESS)
        mid = (f'<section class="sec s-cream same"><div class="wrap"><div class="head-split"><div class="rv"><p class="label">Latest</p><h2 class="h2">Announcements.</h2></div><p class="footnote rv d-1">Sample items for the design pass.</p></div>{board_rows(PRESS, [("Date", 10), ("Announcement", 0), ("Type", 12)], None, "news")}</div></section>'
               + press_kit()
               + narrative('Media', 'Press enquiries.', ['For interviews, logos and fact sheets, email press@quantocos.example.', 'We reply to media requests within one business day.'], 's-void')
               + connect_block('company'))
    body = hero + mid
    page(f'/company/{slug}/', c['name'], c['desc'], body, crumbs=crumbs, image='team-boardroom')

def business_page(b):
    crumbs = [('/', 'Home'), ('/company/', 'Company'), (b['url'], b['full'])]
    what = {'pixerio': ['Brand systems and campaign design', 'Always-on social and performance content', 'Motion, 3D and product films'],
            'qrl': ['Applied research in vision and agents', 'Evaluation of models before they ship', 'Open notes and papers'],
            'cecl': ['AI-era work programmes for teams', 'Role-based learning paths', 'Certification for GC³ specialists']}[b['slug']]
    ul = ''.join(f'<li>{CHECK}<span>{e(w)}</span></li>' for w in what)
    body = (mhero(crumbs, b['tag'], e(b['full']) + '.', b['desc'])
      + f'''<section class="sec s-cream same"><div class="wrap split"><div class="media rv" data-dz>{img(b["img"], b["full"], sizes="(max-width:820px) 100vw, 50vw")}</div>
          <div class="rv d-1"><p class="label">What it does</p><h2 class="h2">In practice.</h2><ul class="checks">{ul}</ul><a class="link-arrow" href="#connect">Work with {e(b["name"])} {ARROW}</a></div></div></section>'''
      + biz_play(b['slug'])
      + values_block()
      + related_rows([(o['url'], o['full'], o['desc']) for o in BUSINESSES if o is not b], 's-cream', 'The rest of the group.', 'Businesses')
      + connect_block('company'))
    page(b['url'], b['full'], b['desc'], body, crumbs=crumbs, image=b['img'])


def build_sections():
    industries_index()
    for i in INDUSTRIES: industry_detail(i)
    capabilities_index()
    for c in CAPABILITIES: capability_detail(c)
    solutions_index()
    for s in SOLUTIONS: solution_detail(s)
    products_index()
    for x in PRODUCTS: product_detail(x)
    insights_all()
    company_index()
    for c in COMPANY: company_page(c)
    for b in BUSINESSES[1:]: business_page(b)
