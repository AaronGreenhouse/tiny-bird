# Happy New Year promo (1080 x 1080), take two: the whole family in the back garden at midnight,
# watching the fireworks over the houses across the way. The bird, in her party hat, rides on top of
# the girl's head blowing a party horn at the sky. The older brother, in headphones, faces away.
# The logo hangs from the porch eave, top left. Greeting: "Happy New Year 2027".
# Usage: python3 scene.py  -> writes inner.svg next to itself
# Needs scripts/lineup (restore.sh puts it in /home/claude/lineup) for the family drawings.
import os, re, math, random
E = os.environ.get
HERE = os.path.dirname(os.path.abspath(__file__))
LINEUP = E('LINEUP', '/home/claude/lineup/scene.py')
LOGO = E('LOGO', '/mnt/project-files/tiny-bird-project/images/logo/tiny-bird-logo.svg')
LW = float(E('LW', 230)); LCX = float(E('LCX', 168)); LTOP = float(E('LTOP', 92))
GY = float(E('GY', 858))          # where their feet are
K = float(E('K', 0.58))           # family scale (the man is 810 px at 1.0)
TILT = float(E('TILT', -9))       # heads tipped up toward the sky
YEAR = E('YEAR', '2027')
BDX, BDY = float(E('BDX', 70)), float(E('BDY', -16))   # the bird's feet on the girl's head (person frame)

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
  '<stop offset="0" stop-color="#ffd98a" stop-opacity="0.42"/><stop offset="0.5" stop-color="#ffd98a" stop-opacity="0.12"/>'
  '<stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>')
a('<rect width="1080" height="1080" fill="#151a33"/>')
rnd = random.Random(3)
for _ in range(36):
    a(f'<circle cx="{rnd.uniform(10, 1070):.0f}" cy="{rnd.uniform(10, 600):.0f}" r="{rnd.choice([1.6, 2.2])}" fill="#f3eed8" opacity="{rnd.uniform(.4, .85):.2f}"/>')
a('<ellipse cx="700" cy="230" rx="260" ry="260" fill="url(#fglow)"/>')

def burst(x, y, r, col, n=16, tip=None, rot=0.0):
    for k in range(n):
        t = rot + 2 * math.pi * k / n
        c, s = math.cos(t), math.sin(t)
        a(f'<path d="M {x + c*r*0.32:.1f} {y + s*r*0.32:.1f} L {x + c*r*0.82:.1f} {y + s*r*0.82:.1f}" stroke="{col}" stroke-width="{max(3, r/18):.1f}" stroke-linecap="round"/>')
        a(f'<circle cx="{x + c*r:.1f}" cy="{y + s*r:.1f}" r="{max(2.5, r/22):.1f}" fill="{tip or col}"/>')
burst(700, 230, 140, '#f2b632', 20, '#ffe3a3')
burst(470, 150, 70, '#e0525a', 14, rot=0.2)
burst(940, 140, 80, '#8fb3e0', 14, '#eef1f7', rot=0.1)
burst(930, 400, 52, '#eef1f7', 12, rot=0.3)
burst(500, 400, 44, '#6f9a6a', 10, '#c9e0b8', rot=0.15)
a('<path d="M 800 660 C 796 600, 792 560, 790 520" stroke="#f3eed8" stroke-width="3" stroke-dasharray="6 8" stroke-linecap="round" fill="none" opacity="0.8"/>')

# the houses across the way, trees, the garden fence and the lawn
for (x, y, w, h) in [(300, 640, 170, 100), (480, 620, 150, 110), (650, 650, 180, 96), (850, 628, 170, 104), (1030, 650, 140, 90)]:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="200" fill="#232a4a"/>')
    a(f'<path d="M {x-12} {y} L {x+w/2} {y-h*0.6} L {x+w+12} {y} Z" fill="#2d3558"/>')
    for k in range(2):
        a(f'<rect x="{x + w*0.2 + k*w*0.42:.0f}" y="{y+26}" width="{w*0.18:.0f}" height="26" fill="#ffd98a" opacity="0.85"/>')
for (tx, ty, tr) in [(470, 690, 40), (840, 700, 46)]:
    a(f'<rect x="{tx-5}" y="{ty}" width="10" height="60" fill="#1b2038"/><circle cx="{tx}" cy="{ty-10}" r="{tr}" fill="#1f2642"/>')
a('<rect x="0" y="706" width="1080" height="70" fill="#3a3346"/>')
for x in range(0, 1080, 36):
    a(f'<rect x="{x+3}" y="700" width="30" height="76" rx="3" fill="#433b52"/>')
a('<rect x="0" y="770" width="1080" height="310" fill="#22303a"/>')
a('<ellipse cx="560" cy="880" rx="520" ry="60" fill="#273642"/>')

# the house behind them on the left: wall, porch post and eave
a('<rect x="0" y="0" width="70" height="776" fill="#262b40"/>')
a('<rect x="0" y="0" width="360" height="34" fill="#3d4463"/><rect x="0" y="34" width="360" height="8" fill="#2e3452"/>')
a('<rect x="340" y="42" width="14" height="734" fill="#3d4463"/>')

# logo, hanging from the eave
lsrc = open(LOGO).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', lsrc, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
inner = inner.replace('id="', 'id="nl_').replace('url(#', 'url(#nl_')
s = LW / 852; lx = LCX - 478 * s; ly = LTOP - 40 * s
rx_, ry_ = lx + 465 * s, ly + 60 * s
a(f'<path d="M {rx_:.1f} 42 L {rx_:.1f} {ry_:.1f}" stroke="#9a5940" stroke-width="4"/>')
a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>')

# the family, left to right; all but the older brother face the fireworks, heads tipped up
PXCM = 810 / 183
RAD = {'elder': 54, 'man': 54, 'mother': 46, 'girl': 49, 'sister': 47, 'brother': 49}
cast = [('elder', 150, 72, True), ('man', 322, 72, False), ('mother', 462, 60, False),
        ('girl', 610, 65, False), ('sister', 770, 62, False), ('brother', 918, 62, False)]
for kind, x, inch, away in cast:
    H = inch * 2.54 * PXCM
    svg, (hx, hy, ys, s_) = person(kind, H, RAD[kind])
    if not away:   # tip the head group up toward the sky
        svg = svg.replace(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(',
                          f'<g transform="rotate({TILT} {hx:.1f} {hy:.1f}) translate({hx:.1f} {hy:.1f}) scale(')
    flip = f' scale({-K} {K})' if away else f' scale({K})'
    a(f'<g transform="translate({x} {GY}){flip}">{svg}')
    if kind == 'girl':
        # the bird rides on top of her head, blowing her horn at the sky
        r = RAD['girl']
        a(f'<g transform="rotate({TILT} {hx:.1f} {hy:.1f}) translate({hx + BDX:.1f} {hy - r + BDY:.1f}) scale(0.52) rotate(-6 276 905) translate(-276 -905)">{TAIL}{bird_body()}</g>')
    a('</g>')

# confetti from the horn
rnd = random.Random(9)
cols = ['#f2b632', '#e0525a', '#6b7fa8', '#6f9a6a', '#c9673f', '#eef1f7']
for k in range(12):
    x = 742 + rnd.gauss(0, 26); y = 300 + rnd.gauss(30, 40)
    a(f'<rect x="{x:.0f}" y="{y:.0f}" width="{rnd.choice([8, 10, 12])}" height="6" rx="1.5" fill="{cols[k % len(cols)]}" transform="rotate({rnd.uniform(-60, 60):.0f} {x:.0f} {y:.0f})"/>')

a('<text x="540" y="990" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="84" letter-spacing="-1.5">'
  f'<tspan fill="#eef1f7">Happy New Year </tspan><tspan fill="#f2b632">{YEAR}</tspan></text>')
open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(o))
print('ok')
