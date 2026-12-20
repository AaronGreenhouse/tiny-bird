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
    return (_elder() + '<path d="M -4 -2 C -14 -52, 0 -70, 22 -68" stroke="#2b2e35" stroke-width="9" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="0" cy="6" rx="15" ry="20" fill="#2b2e35"/><ellipse cx="2" cy="6" rx="9" ry="13" fill="#6b7fa8"/>')
ns['elder_head'] = elder_with_phones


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
cast = [  # kind, x, inches, faces ('R' toward the middle, 'L' toward the middle from the right, 'away')
    ('elder', 78, 72, 'away'), ('man', 214, 72, 'R'), ('mother', 360, 60, 'R'),
    ('girl', 716, 65, 'L'), ('brother', 862, 62, 'L'), ('sister', 1010, 62, 'L')]
for kind, x, inch, face in cast:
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
