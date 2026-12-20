# Happy New Year promo (1080 x 1080), take three: an indoor party at midnight. The family, seen from the
# waist up behind the party table, gathers round the bird, who stands on the table in her party hat
# blowing her horn. Fireworks through the window behind, the wall clock on twelve, the older brother in
# headphones facing away. The logo hangs from a cord, top left. Greeting on the table front.
# Usage: python3 scene.py  -> writes inner.svg next to itself
# Needs scripts/lineup (restore.sh puts it in /home/claude/lineup) for the family drawings.
import os, re, math, random
E = os.environ.get
HERE = os.path.dirname(os.path.abspath(__file__))
LINEUP = E('LINEUP', '/home/claude/lineup/scene.py')
LOGO = E('LOGO', '/mnt/project-files/tiny-bird-project/images/logo/tiny-bird-logo.svg')
LW = float(E('LW', 220)); LCX = float(E('LCX', 150)); LTOP = float(E('LTOP', 70))
TT = float(E('TT', 800))          # table top (the family is cut off here)
K = float(E('K', 1.0))           # family scale (the man is 810 px at 1.0)
TILT = float(E('TILT', 7))        # heads tipped down toward the bird
YEAR = E('YEAR', '2027')
BX, BS, BTILT = float(E('BX', 520)), float(E('BS', 0.62)), float(E('BTILT', -30))   # the bird on the table

# the family drawings from the lineup (everything above its "scene" section)
src = open(LINEUP).read()
ns = {'__file__': LINEUP}
exec(src[:src.index('# ---------- scene ----------')], ns)
person = ns['person']
exec(open(os.path.join(HERE, 'birdparty.py')).read(), ns)
TAIL, bird_body = ns['TAIL'], ns['bird_body']

# the older brother in over-ear headphones (head frame: centre 0,0, r 54, ear at 0,6)
_elder = ns['elder_head']
def elder_with_phones():
    h = _elder().replace('<path d="M 37 31 Q 45 37 53 31" stroke="#b5705a" stroke-width="3" fill="none" stroke-linecap="round"/>',
        '<path d="M 26 27 Q 34 33 42 27" stroke="#b5705a" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return (h + '<path d="M -4 -2 C -14 -52, 0 -70, 22 -68" stroke="#2b2e35" stroke-width="9" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="6" rx="15" ry="20" fill="#2b2e35"/><ellipse cx="2" cy="6" rx="9" ry="13" fill="#6b7fa8"/>'
            + hat(HAT['c'], HAT_TOP['elder']))
ns['elder_head'] = elder_with_phones

# ---- party mode: open grins, party hats, raised glasses and cheering arms ----
HAT = {'c': None}      # the current person's hat colour (set before each person() call)
POSE = {'p': None}     # the current person's arm pose: 'toast', 'cheer', 'horn' or None
def hat(col, top=-58, dx=0):
    """A party hat seated square on the head: base centred over the head centre at height `top`
    (head frame, just into the hair), axis through the head centre so it turns with the head."""
    if not col: return ''
    t = top
    return (f'<g transform="translate({dx} 0)">'
            f'<path d="M -31 {t+2} Q 0 {t+8} 31 {t+2} L 0 {t-84} Z" fill="{col}"/>'
            f'<path d="M -17.5 {t-38} L 17.5 {t-38} L 12.6 {t-50} L -12.6 {t-50} Z" fill="#eef1f7"/>'
            f'<path d="M -29.5 {t-2} Q 0 {t+3} 29.5 {t-2} L 26 {t-14} Q 0 {t-10} -26 {t-14} Z" fill="#eef1f7"/>'
            f'<circle cx="0" cy="{t-86}" r="9" fill="#eef1f7"/></g>')
HAT_TOP = {'man': -66, 'elder': -60, 'brother': -52, 'girlish': -54}
GRIN = ('<path d="M {x0} {y0} Q {xm} {yb} {x1} {y1} Q {xm} {yt} {x0} {y0} Z" fill="#a84d45"/>'
        '<path d="M {x0} {y0} Q {xm} {yt} {x1} {y1} L {x1} {y2} Q {xm} {yt2} {x0} {y3} Z" fill="#ffffff"/>')
def grin(x0, y0, x1, y1, depth=15):
    xm = (x0 + x1) / 2
    return GRIN.format(x0=x0, y0=y0, x1=x1, y1=y1, xm=xm, yb=y0 + depth, yt=y0 + 3, y2=y1 + 2.5, yt2=y0 + 6, y3=y0 + 2.5)
_girlish = ns['girlish_head']
def girlish_party(*args, **kw):
    g = _girlish(*args, **kw)
    # the grin sits inside the face circle, like the boy's (the lineup's smile sits on its edge)
    g = g.replace('<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/>',
                  grin(464, 322, 483, 322, 15))
    return g + hat(HAT['c'], HAT_TOP['girlish'], -10)
ns['girlish_head'] = girlish_party
ns['MAN_HEAD'] = ns['MAN_HEAD'].replace('<path d="M 38 32 Q 45 37 52 32" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"/>',
                                        grin(26, 24, 46, 25, 16))
_boy = ns['boy_head']
ns['boy_head'] = lambda: _boy() + hat(HAT['c'], HAT_TOP['brother'])
_man_head = ns['MAN_HEAD']
_arm = ns['arm']
def party_arm(x0, y0, H, s, sleeve, w, hand="#f1c7a5", short=False, cuff=None, sleeve_end=None):
    p = POSE['p']
    if p is None:
        return _arm(x0, y0, H, s, sleeve, w, hand=hand, short=short, cuff=cuff, sleeve_end=sleeve_end)
    if p == 'toast':     # elbow down at the side, forearm up, glass raised in front
        ex, ey, wx, wy = x0 + 26*s, y0 + 92*s, x0 + 78*s, y0 + 10*s
    elif p == 'horn':    # hand at the mouth, holding a party horn
        ex, ey, wx, wy = x0 + 24*s, y0 + 70*s, x0 + 52*s, y0 - 50*s
    else:                # cheer: arm thrown up and forward
        ex, ey, wx, wy = x0 + 74*s, y0 - 4*s, x0 + 112*s, y0 - 96*s
    g = []
    if short:
        g.append(f'<path d="M {x0} {y0} L {ex:.1f} {ey:.1f} L {wx:.1f} {wy:.1f}" stroke="{hand}" stroke-width="{w*0.78:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        mx, my = x0 + (ex - x0)*0.42, y0 + (ey - y0)*0.42
        g.append(f'<path d="M {x0} {y0} L {mx:.1f} {my:.1f}" stroke="{sleeve}" stroke-width="{w*1.12:.1f}" fill="none"/>')
        g.append(f'<circle cx="{x0}" cy="{y0}" r="{w*0.56:.1f}" fill="{sleeve}"/>')
    else:
        g.append(f'<path d="M {x0} {y0} L {ex:.1f} {ey:.1f} L {wx:.1f} {wy:.1f}" stroke="{sleeve}" stroke-width="{w:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
        if cuff:
            g.append(f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="{w*0.55:.1f}" fill="{cuff}"/>')
    if p == 'horn':    # striped paper horn blown straight out from the grin, curl at the end
        hy0 = y0 - 62*s
        g.append(f'<g transform="rotate(-32 {wx:.1f} {hy0:.1f})">')
        g.append(f'<rect x="{wx-6*s:.1f}" y="{hy0-5*s:.1f}" width="{14*s:.1f}" height="{10*s:.1f}" rx="3" fill="#c9673f"/>')
        for k in range(6):
            g.append(f'<rect x="{wx+8*s+k*15*s:.1f}" y="{hy0-6*s-k*0.4*s:.1f}" width="{15.5*s:.1f}" height="{12*s+k*0.8*s:.1f}" fill="{"#f2b632" if k % 2 == 0 else "#eef1f7"}"/>')
        ex2 = wx + 98*s
        g.append(f'<path d="M {ex2:.1f} {hy0:.1f} C {ex2+22*s:.1f} {hy0-4*s:.1f}, {ex2+30*s:.1f} {hy0-24*s:.1f}, {ex2+18*s:.1f} {hy0-32*s:.1f} C {ex2+8*s:.1f} {hy0-38*s:.1f}, {ex2-2*s:.1f} {hy0-26*s:.1f}, {ex2+8*s:.1f} {hy0-20*s:.1f}" stroke="#f2b632" stroke-width="{10*s:.1f}" fill="none" stroke-linecap="round"/>')
        g.append('</g>')
    if p == 'toast':   # a flute of something sparkling, held by the stem
        g.append(f'<rect x="{wx-2*s:.1f}" y="{wy-40*s:.1f}" width="{4*s:.1f}" height="{30*s:.1f}" fill="#eef1f7"/>')
        g.append(f'<path d="M {wx-11*s:.1f} {wy-88*s:.1f} L {wx+11*s:.1f} {wy-88*s:.1f} L {wx+7*s:.1f} {wy-40*s:.1f} C {wx+4*s:.1f} {wy-34*s:.1f}, {wx-4*s:.1f} {wy-34*s:.1f}, {wx-7*s:.1f} {wy-40*s:.1f} Z" fill="#eef1f7"/>')
        g.append(f'<path d="M {wx-9.5*s:.1f} {wy-76*s:.1f} L {wx+9.5*s:.1f} {wy-76*s:.1f} L {wx+7*s:.1f} {wy-42*s:.1f} C {wx+4*s:.1f} {wy-37*s:.1f}, {wx-4*s:.1f} {wy-37*s:.1f}, {wx-7*s:.1f} {wy-42*s:.1f} Z" fill="#f2c95c"/>')
        g.append(f'<circle cx="{wx-2*s:.1f}" cy="{wy-58*s:.1f}" r="{1.8*s:.1f}" fill="#fff6d8"/><circle cx="{wx+3*s:.1f}" cy="{wy-66*s:.1f}" r="{1.5*s:.1f}" fill="#fff6d8"/>')
    g.append(f'<ellipse cx="{wx:.1f}" cy="{wy:.1f}" rx="{11*s:.1f}" ry="{13*s:.1f}" fill="{hand}"/>')
    POSE['last'] = ''.join(g)
    return POSE['last']
ns['arm'] = party_arm


o = []; a = o.append
a('<defs><radialGradient id="fglow" cx="0.5" cy="0.5" r="0.5">'
  '<stop offset="0" stop-color="#ffd98a" stop-opacity="0.45"/><stop offset="0.5" stop-color="#ffd98a" stop-opacity="0.12"/>'
  '<stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
  '<clipPath id="win"><rect x="380" y="70" width="320" height="400"/></clipPath></defs>')
a('<rect width="1080" height="1080" fill="#262b40"/>')

# window with the fireworks, centre back
a('<rect x="364" y="54" width="352" height="432" fill="#3d4463"/><rect x="380" y="70" width="320" height="400" fill="#151a33"/>')
a('<g clip-path="url(#win)">')
rnd = random.Random(4)
for _ in range(14):
    a(f'<circle cx="{rnd.uniform(390, 690):.0f}" cy="{rnd.uniform(80, 380):.0f}" r="{rnd.choice([1.6, 2.2])}" fill="#f3eed8" opacity="{rnd.uniform(.4, .85):.2f}"/>')
a('<ellipse cx="560" cy="200" rx="190" ry="190" fill="url(#fglow)"/>')
def burst(x, y, r, col, n=16, tip=None, rot=0.0):
    for k in range(n):
        t = rot + 2 * math.pi * k / n
        c, s = math.cos(t), math.sin(t)
        a(f'<path d="M {x + c*r*0.32:.1f} {y + s*r*0.32:.1f} L {x + c*r*0.82:.1f} {y + s*r*0.82:.1f}" stroke="{col}" stroke-width="{max(3, r/18):.1f}" stroke-linecap="round"/>')
        a(f'<circle cx="{x + c*r:.1f}" cy="{y + s*r:.1f}" r="{max(2.5, r/22):.1f}" fill="{tip or col}"/>')
burst(560, 200, 100, '#f2b632', 18, '#ffe3a3')
burst(430, 130, 46, '#e0525a', 12, rot=0.2)
burst(660, 120, 50, '#8fb3e0', 12, '#eef1f7', rot=0.1)
burst(650, 320, 34, '#eef1f7', 10, rot=0.3)
for (x, y, w, h) in [(370, 400, 130, 80), (510, 380, 110, 90), (630, 404, 120, 76)]:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="200" fill="#232a4a"/>')
    a(f'<path d="M {x-10} {y} L {x+w/2} {y-h*0.6} L {x+w+10} {y} Z" fill="#2d3558"/>')
    a(f'<rect x="{x + w*0.3:.0f}" y="{y+22}" width="{w*0.2:.0f}" height="22" fill="#ffd98a" opacity="0.85"/>')
a('</g>')
a('<rect x="533" y="70" width="14" height="400" fill="#3d4463"/>')

# wall clock on twelve, top right
CX, CY, CR = 900, 150, 80
a(f'<circle cx="{CX}" cy="{CY}" r="{CR}" fill="#b5694e"/><circle cx="{CX}" cy="{CY}" r="{CR-11}" fill="#eef1f7"/>')
for k in range(12):
    t = 2 * math.pi * k / 12
    r0, r1, w = (CR-30, CR-18, 5) if k % 3 == 0 else (CR-24, CR-18, 3)
    a(f'<path d="M {CX + math.sin(t)*r0:.1f} {CY - math.cos(t)*r0:.1f} L {CX + math.sin(t)*r1:.1f} {CY - math.cos(t)*r1:.1f}" stroke="#3d4463" stroke-width="{w}" stroke-linecap="round"/>')
a(f'<path d="M {CX} {CY+6} L {CX} {CY-CR+28}" stroke="#262b40" stroke-width="4" stroke-linecap="round"/>')
a(f'<path d="M {CX} {CY+5} L {CX} {CY-CR+42}" stroke="#262b40" stroke-width="8" stroke-linecap="round"/>')
a(f'<circle cx="{CX}" cy="{CY}" r="7" fill="#c9673f"/>')

# logo, hanging from a cord
lsrc = open(LOGO).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', lsrc, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
inner = inner.replace('id="', 'id="nl_').replace('url(#', 'url(#nl_')
s = LW / 852; lx = LCX - 478 * s; ly = LTOP - 40 * s
rx_, ry_ = lx + 465 * s, ly + 60 * s
a(f'<path d="M {rx_:.1f} 0 L {rx_:.1f} {ry_:.1f}" stroke="#9a5940" stroke-width="4"/>')
a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>')

# the family, waist up behind the table, turned toward the bird in the middle
PXCM = 810 / 183
RAD = {'elder': 54, 'man': 54, 'mother': 46, 'girl': 49, 'sister': 47, 'brother': 49}
HIPS = float(E('HIPS', 0.46))     # fraction of height above the feet hidden below the table top
cast = [  # kind, x, inches, faces ('R' toward the middle, 'L' toward the middle from the right, 'away'), arm pose, hat
    ('elder', 78, 72, 'away', None, '#8c6b8f'), ('man', 214, 72, 'R', 'toast', '#c9673f'), ('mother', 360, 60, 'R', 'toast', '#6f9a6a'),
    ('girl', 716, 65, 'L', 'cheer', '#6b7fa8'), ('brother', 868, 62, 'L', 'horn', '#e0525a'), ('sister', 1010, 62, 'L', 'toast', '#f2b632')]
for kind, x, inch, face, pose, hatc in cast:
    POSE['p'], HAT['c'] = pose, hatc
    ns['MAN_HEAD'] = _man_head + hat(hatc, HAT_TOP['man'])
    H = inch * 2.54 * PXCM
    svg, (hx, hy, ys, s_) = person(kind, H, RAD[kind])
    if face != 'away':
        svg = svg.replace(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(',
                          f'<g transform="rotate({TILT} {hx:.1f} {hy:.1f}) translate({hx:.1f} {hy:.1f}) scale(')
    gy = TT + HIPS * H * K           # feet below the table, so the table top cuts them at the hips
    flip = f' scale({-K} {K})' if face in ('L', 'away') else f' scale({K})'
    a(f'<g transform="translate({x} {gy:.1f}){flip}">{svg}</g>')

# the table: top and front
a(f'<rect x="0" y="{TT}" width="1080" height="26" fill="#6b5240"/><rect x="0" y="{TT+26}" width="1080" height="{1080-TT-26}" fill="#4a3a30"/>')
a(f'<rect x="0" y="{TT+26}" width="1080" height="6" fill="#3f3128"/>')

# the bird on the table, blowing her horn at the ceiling
a(f'<g transform="translate({BX} {TT+4}) scale({BS}) translate(-276 -905)">{TAIL}{bird_body(BTILT)}</g>')

# confetti in the air, a few pieces settled on the table
rnd = random.Random(12)
cols = ['#f2b632', '#e0525a', '#6b7fa8', '#6f9a6a', '#c9673f', '#eef1f7']
hx0, hy0 = BX + (600 - 276) * BS, TT + 4 + (560 - 905) * BS
for k in range(18):
    x = hx0 + rnd.gauss(0, 50); y = hy0 + rnd.gauss(-20, 70)
    a(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rnd.choice([10, 12, 14])}" height="7" rx="1.5" fill="{cols[k % len(cols)]}" transform="rotate({rnd.uniform(-60, 60):.0f} {x:.0f} {y:.0f})"/>')
for k in range(7):
    x = rnd.uniform(120, 960)
    a(f'<rect x="{x:.0f}" y="{TT+6+rnd.uniform(0, 10):.0f}" width="12" height="6" rx="1.5" fill="{cols[k % len(cols)]}" transform="rotate({rnd.uniform(-20, 20):.0f} {x:.0f} {TT+10})"/>')

a('<text x="540" y="1004" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="84" letter-spacing="-1.5">'
  f'<tspan fill="#eef1f7">Happy New Year </tspan><tspan fill="#f2b632">{YEAR}</tspan></text>')
open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(o))
print('ok')
