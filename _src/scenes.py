# Third feature set: globe with shared hours, live review board, numeral steps, pilot pass, particle story, article reader.
# Executed inside build.py's namespace after extras.py. Ideas studied: Kokonut UI (Timezone Planner, Split-flap Text, Boarding Pass,
# Synced Transcript), getlayers.ai (Dot Globe, Particle Forms, Numeral Steps, Holo Card), Watermelon UI (Bento 01 live cursors),
# 21st.dev (Connection Globe). All code here is written for this site.
import math

# ---------------------------------------------------------------- land dots: coarse hand-drawn outlines (lon, lat)
_LAND = '''-168,66 -156,71 -141,70 -128,70 -115,68 -108,68 -94,72 -85,69 -81,68 -87,64 -94,61 -94,58.5 -88,56.5 -82,55 -80,51.5 -79,54.5 -77,57 -78,62 -73,62 -70,58.5 -65,60 -61,56 -56,52.5 -60,50 -66,50 -65,48.5 -61,46 -66,44 -70,43 -70,41.5 -74,40.5 -76,37 -76,35 -81,31.5 -80,26.5 -81,25.2 -83,29 -85,30 -90,29.5 -94,29.5 -97.5,27 -97.5,22 -95,18.5 -91,18.5 -90,21 -87,21.3 -88,16 -83.5,15 -83.5,11 -81.5,9 -79.5,9.5 -77.5,8.5 -78,7.5 -80,7.5 -83,8.3 -85.7,10 -87.5,13 -94,16 -97,16 -102,18 -105.5,20.5 -106,23 -109.5,26.5 -112.5,30 -114.7,31.5 -112,27.5 -109.7,23 -112,25 -115,29 -117,32.5 -120.5,34.5 -123,38 -124.3,41 -124,47 -127,50 -130,54.5 -134,58 -140,60 -147,61 -152,59 -158,56.5 -164,54.6 -158,58.5 -162,60 -165,62 -161,64.5 -167,65
-73,78 -60,82 -35,83.5 -20,81 -19,76 -22,71 -32,68 -41,63 -44,60 -50,62 -54,67 -55,70 -58,75
-80,73.5 -68,69.5 -62,66.5 -66,62.5 -74,64.5 -78,70 -88,73.5
-117,72 -105,73 -102,69 -115,69
-90,77 -78,77 -64,82 -85,82
-85,22 -80,23 -74,20 -78,20
-74.5,19.8 -69,19.5 -69,18.2 -74,18
-77.5,8.5 -75,11 -72,12 -68,10.8 -62,10.5 -57,6 -51.5,4.5 -50,0 -44,-2.5 -38,-4 -35,-6 -35,-9 -39,-14 -39,-18 -41,-22 -48,-26 -49,-29 -54,-34 -57.5,-35 -57,-38 -62,-39 -65,-42 -66,-46 -69,-50 -68.5,-53 -66,-55 -71,-54.5 -75,-50 -74,-44 -73,-37 -71.5,-30 -70.3,-18.5 -76,-14 -81,-6 -80,-2 -80,1 -77.5,4
-6,35.8 3,37 10.5,37.3 11,33.5 20,31 23,32.7 32,31.2 34,27.5 37,21 39.5,15 43,11.7 51,12 49,6 42,-2 39.5,-5 40.5,-14.5 35,-20 35.5,-24 32.5,-28 28,-33 20,-34.8 18,-32 15,-27 12,-18 13.5,-11 12,-5 9,-1 9.5,4 4.5,6.3 -4,5 -8,4.5 -13,8.5 -17,14.7 -16.5,20 -13,27.5 -10,30.5 -9.5,32
49.3,-12 50.3,-16 47,-25 44,-24.5 44,-17
-9.5,43 -1.7,43.4 -1.2,46 -4.5,48.5 1.5,50.5 4.5,52.5 8.5,54 8.2,57 10.5,57.5 10.5,54.3 19,54.5 21.5,57.5 24,59 30,60 23,60 21.5,61 25,65 22,65.7 17.5,62 18.5,60 16.5,57 14.2,55.5 11,59 7,58 5,61 12,66 19,70 28,71 40,67.5 40,64.5 44,67 54,68.5 60,69 68,68.5 73,71.5 80,73 104,77.5 113,73.8 130,71 140,72.5 160,70 180,69 180,65 177,62.5 170,60 163,59.5 162,56 157,51 156,57 163,62 155,59.5 143,59.3 135.5,54.7 141,53 140,48 135,43.5 130.5,42.5 127.5,39.8 129.3,37 129,35.2 126.5,34.5 125,38 121.5,39 121,40.7 118,39 122,37 119.5,35 122,31 121,28 117,23.5 110,21 108,21.5 106,19 109,13 106.5,10.5 105,9 102.5,12 100.5,13.5 99.5,10 103.5,4 103.5,1.5 101,3 98.5,8 98,14 94.5,16 92,21 90,22 87,21 82,16.5 80.2,13 79.5,10 77.5,8 75,12.5 73,18 72.5,21 69,22 67,24.5 61.5,25 57,27 51,28 49,30 50,26.5 51.5,25 54,24 56.3,26 59.5,22.5 55,17.5 45,12.8 43,13 39,21 35,28 34.5,31.5 36,36 30.5,36.5 27,37 26,40 23,40.5 24,38 22.5,36.5 19.5,41 13.5,45.5 12.5,44 18.5,40 16,38 15,40.2 10,44 3,43 0,40 -2,37 -5.5,36 -9,37 -9.3,39
-5.5,50 1,51 1.5,52.7 -2,56 -2,57.7 -5,58.5 -6,56 -3,54.5 -4.5,53 -5,52
-10,52 -6,52.3 -6,55 -10,54
-24,65.5 -14,65.5 -18,63.5 -22,64
130,31.5 131,34 136,35.7 140,39 140.5,43 142,45.5 145,43.5 141.5,41 141,37 140,35 135.5,33.7
120,23 121.5,25 121,22
80,9.5 81.8,7.5 80.5,6
95.5,5.5 104,-2 105.8,-5.8 102,-4
105.5,-6 114,-7.5 114.4,-8.6 106.5,-7.3
109,1.5 116.5,7 119,5 116,-3.8 110.5,-2.8
119.5,-5 119.5,0.5 125,1.5 121,-1 122.5,-4.5
131,-1 141,-2.7 150.5,-10.3 143,-9 138.5,-8 133,-4
120.5,18.5 122,18 124,13 126.3,7 122,7 120.5,14
114,-22 122,-17.5 129,-15 131,-11.5 136.5,-12 136,-15.5 139.5,-17.5 142,-11 146,-19 153,-25.5 153,-31 150,-37.5 144,-38.5 138,-35 135,-34.7 131,-31.5 124,-33.5 116,-35 115.5,-32
145,-41 148,-41 147,-43.5
173,-34.7 178.3,-37.8 175.3,-41.5 174.5,-38.5
172.7,-40.7 174,-42 170.5,-46 167,-46
52,71 56,75 68,77 57,71'''
_SEA = '''28,41.5 31,46 37,47 41.5,42 35,42
47,45 52,47 54,41 54,37 49,37.5'''

def land_mask(step=2.4):
    """One bit per dot, row by row from 82°N to 56°S; scenes.js walks the same rows."""
    polys = lambda s: [[tuple(map(float, p.split(','))) for p in l.split()] for l in s.split('\n')]
    land, sea = polys(_LAND), polys(_SEA)
    def inside(x, y, P):
        c = False
        for (x1, y1), (x2, y2) in zip(P, P[1:] + P[:1]):
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c
    bits, lat = '', 82.0
    while lat >= -56:
        n = max(1, int(360 * math.cos(math.radians(lat)) / step + .5))
        for i in range(n):
            lon = -180 + 360 * i / n
            bits += '1' if any(inside(lon, lat, P) for P in land) and not any(inside(lon, lat, P) for P in sea) else '0'
        lat = round(lat - step, 4)
    bits += '0' * (-len(bits) % 4)
    return ''.join(f'{int(bits[i:i+4], 2):x}' for i in range(0, len(bits), 4))


# ---------------------------------------------------------------- globe + shared hours
CITIES = [('London', 'Europe/London', 51.5, -.1, 'UK and Ireland'), ('New York', 'America/New_York', 40.7, -74, 'US Eastern'), ('San Francisco', 'America/Los_Angeles', 37.8, -122.4, 'US Pacific'),
          ('Dubai', 'Asia/Dubai', 25.2, 55.3, 'Gulf (GST)'), ('Singapore', 'Asia/Singapore', 1.35, 103.8, 'Singapore'), ('Sydney', 'Australia/Sydney', -33.9, 151.2, 'Australia (Sydney)')]

def reach_block():
    rows = ''.join(f'<li><button type="button" class="rc-row" aria-pressed="{"true" if i == 0 else "false"}" data-tz="{z}" data-lat="{la}" data-lon="{lo}" data-opt="{o}"><span class="rc-city">{n}</span><span class="rc-t" data-flap></span><span class="rc-sh"></span></button></li>' for i, (n, z, la, lo, o) in enumerate(CITIES))
    hours = ''.join(f'<span>{h:02d}</span>' for h in (0, 6, 12, 18, 24))
    return f'''<section class="sec s-void reach" id="reach" aria-labelledby="rc-h">
  <div class="wrap">{fx_head("Hyderabad to everywhere", "Your working day,<br>shared with ours.", "Pick your city to see the hours both teams are at their desks. Overlap hours are agreed for your time zone before work starts.", "rc-h")}
    <div class="rc-grid" data-reach>
      <div class="rc-globe rv"><canvas data-land="{land_mask()}" aria-hidden="true"></canvas><p class="rc-hint" aria-hidden="true">Drag to turn</p></div>
      <div class="rc-side rv d-1">
        <div class="rc-board"><div class="rc-home"><span class="rc-city">Hyderabad</span><span class="rc-t" data-flap data-home></span><span class="rc-sh">Pod base</span></div><ul>{rows}</ul></div>
        <div class="rc-plan">
          <p class="rc-sum"><b data-rc-sum></b> <span data-rc-when></span></p>
          <div class="rc-day" aria-hidden="true"><p data-rc-you>London</p><div class="rc-bar"><i class="you"></i></div><p>Hyderabad pod</p><div class="rc-bar"><i class="pdy"></i><i class="pdy"></i></div><div class="rc-both"><i></i><i></i></div><div class="rc-hrs">{hours}</div></div>
          <label for="rc-s">Move the pod’s day <output for="rc-s" data-rc-shift></output></label>
          <input id="rc-s" type="range" min="6" max="15" step="0.5" value="9.5">
          <a class="btn btn-gold" href="/book/" data-rc-book>Book in your time zone {ARROW}</a>
        </div>
        <p class="sr-only" role="status" data-say></p>
        <noscript><p class="footnote">The planner needs JavaScript. Hyderabad runs on IST, five and a half hours ahead of UTC.</p></noscript>
      </div>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- live review board
NOTES = [('Headline', 'Say what changes for the reader.', 'Headline rewritten'), ('Photo', 'Show the team, not the office.', 'Photo replaced'), ('Button', 'This is hard to see. Make it the main action.', 'Button restyled')]

def board_block():
    li = ''.join(f'<li><button type="button" data-fix="{i}" aria-pressed="false"><span class="bd-n">{i+1}</span><span><b>{a}</b><small>{e(b)}</small></span><span class="bd-s">Resolve</span></button></li>' for i, (a, b, _) in enumerate(NOTES))
    pins = ''.join(f'<span class="bd-pin bd-p{i}">{i+1}</span>' for i in range(3))
    cur = lambda c, t: f'<span class="bd-cur {c}"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M3 2l13 7-5.6 1.6L7.6 16z" fill="currentColor"/></svg><b>{t}</b></span>'
    return f'''<section class="sec s-void bd dots dots-bl" id="review" aria-labelledby="bd-h">
  <div class="wrap">{fx_head("Client review, G4", "Comment once.<br>Watch it change.", "Your notes sit on the work itself, and each one is logged until it is resolved. Try it: resolve the three notes on this draft.", "bd-h")}
    <div class="bd-grid" data-board>
      <div class="bd-stage rv" aria-hidden="true"><div class="bd-page"><div class="bd-top"><i></i><i></i><i></i></div>
        <div class="bd-body"><div><p class="bd-hl"><span class="a">Welcome to our new product page</span><span class="b">Close the month in two days, not ten</span></p><p class="bd-tx"><i></i><i></i><i></i></p><span class="bd-btn">Get started</span></div>
        <div class="bd-ph">{img("vision-aerial", "", cls="a", sizes="320px")}{img("team-boardroom", "", cls="b", sizes="320px")}</div></div></div>{pins}{cur("c-you", "You")}{cur("c-pod", "Pod designer")}</div>
      <div class="bd-side rv d-1"><p class="bd-st"><b data-bd-count>0 of 3</b> <span data-bd-state>notes resolved</span></p><ol>{li}</ol><p class="bd-done" data-bd-done>Approval opens when every note is resolved.</p><button type="button" class="link-arrow" data-bd-reset hidden>Start again</button>
        <p class="sr-only" role="status" data-say></p><p class="footnote">Illustrative draft, not client work.</p></div>
    </div>
  </div>
</section>'''


# ---------------------------------------------------------------- numeral steps
def numeral_steps(items, label, title, lede='', sid='stages'):
    reel = ''.join(f'<b>{i+1}</b>' for i in range(len(items)))
    li = ''.join(f'<li><span class="ns-i" aria-hidden="true">{n}</span><h3>{e(t)}</h3><p>{e(x)}</p></li>' for n, t, x in items)
    return f'''<section class="sec s-cream ns" id="{sid}" aria-labelledby="ns-h"><div class="wrap">{fx_head(label, title, lede, "ns-h")}
    <div class="ns-g" data-numerals><div class="ns-l" aria-hidden="true"><div class="ns-num"><span>{reel}</span></div><div class="ns-prog"><i></i></div></div><ol>{li}</ol></div></div></section>'''


# ---------------------------------------------------------------- pilot pass
def pass_block():
    days = ''.join('<i></i>' for _ in range(14))
    return f'''<section class="sec s-void ppass dots dots-tr" id="pass" aria-labelledby="pp-h"><div class="wrap pp-g">
    <div class="rv"><p class="label">Your pilot pass</p><h2 class="h2" id="pp-h">Put your name<br>on two weeks.</h2><p class="lede">Everything the pilot includes, on one card. Add your company and take it to the booking form.</p>
      <form class="pp-f" data-pass-form action="/book/"><label for="pp-n">Company name</label><input id="pp-n" type="text" maxlength="28" autocomplete="organization" placeholder="Your company"><button class="btn btn-gold" type="submit">Use this pass {ARROW}</button></form></div>
    <div class="pp-w rv d-1" data-pass><article class="pp-c" aria-label="Pilot Sprint pass"><div class="pp-foil" aria-hidden="true"></div>
      <div class="pp-m"><header><img src="/assets/img/q-mark-96.webp" width="34" height="34" alt="" loading="lazy"><p>Pilot Sprint</p></header>
        <p class="pp-r"><span>Brief</span><svg viewBox="0 0 120 12" aria-hidden="true"><path d="M2 6h112M108 1l6 5-6 5" fill="none" stroke="url(#spec)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Go-live</span></p>
        <dl><div class="w"><dt>Issued to</dt><dd data-pass-name>Your company</dd></div><div><dt>Length</dt><dd>14 days</dd></div><div><dt>Credits</dt><dd>60</dd></div><div><dt>Gates</dt><dd>G1 to G5</dd></div></dl></div>
      <div class="pp-s"><p class="pp-p">$1,500</p><p>Credited to your first month if you subscribe within 14 days</p><div class="pp-d" aria-hidden="true">{days}</div></div></article></div>
  </div></section>'''


# ---------------------------------------------------------------- particle story
FORMS = [('Skills start out scattered.', 'People, tools and suppliers, each working alone.'), ('A pod gives them structure.', 'One manager, one brief and five approval gates.'),
         ('The group gives them reach.', 'Delivery, studio, research and training, led from Hyderabad.'), ('One standard holds it together.', 'Quantocos.')]

def forms_block():
    li = ''.join(f'<li{" class=on" if i == 0 else ""}><h3 class="h1">{e(a)}</h3><p class="lede">{e(b)}</p></li>' for i, (a, b) in enumerate(FORMS))
    return f'''<section class="s-void pf" id="story" aria-labelledby="pf-h" data-forms data-img="/assets/img/q-mark-512.png"><h2 class="sr-only" id="pf-h">How the group fits together</h2>
  <div class="pf-stage"><canvas aria-hidden="true"></canvas><div class="wrap"><ol>{li}</ol></div></div></section>'''


# ---------------------------------------------------------------- article reader
PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path class="pl" d="M8 5.5v13l10.5-6.5z"/><path class="pa" d="M7 5.5h3.6v13H7zM13.4 5.5H17v13h-3.6z"/></svg>'
LISTEN_BTN = f'<button type="button" class="ls-b" data-listen hidden>{PLAY}<span>Listen</span></button>'
LISTEN_BAR = f'''<div class="ls" data-listen-bar role="group" aria-label="Article reader" hidden><button type="button" class="ls-t" data-ls="toggle" aria-label="Pause">{PLAY}</button><p><b data-ls-now></b><span class="ls-p"><i></i></span></p>
  <button type="button" data-ls="rate" aria-label="Reading speed, 1 times">1×</button><button type="button" data-ls="stop">Stop</button></div>'''
