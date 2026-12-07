# Happy Hanukkah promo (1080 x 1080): night window, menorah on the sill (8th night),
# the bird in a blue-and-white scarf beside it with a dreidel, gelt and a jelly doughnut,
# the series logo hanging in the window, "Happy Hanukkah" below the sill.
# Usage: python3 scene.py  -> writes inner.svg next to itself
import os, re, sys, math
sys.path.insert(0, '/home/claude/logo')
from birdparts import CREST
E = os.environ.get
HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = E('LOGO', '/mnt/project-files/tiny-bird-project/images/logo/tiny-bird-logo.svg')
LW = float(E('LW', 430))           # logo sign width
LTOP = float(E('LTOP', 40))        # top of the logo's ring
SILL = float(E('SILL', 772))       # sill top
BX = float(E('BX', 790)); BS = float(E('BS', 0.64))
MX = float(E('MX', 350))           # menorah centre

o = []
a = o.append
a('<defs><radialGradient id="hglow" cx="0.5" cy="0.5" r="0.5">'
  '<stop offset="0" stop-color="#ffd98a" stop-opacity="0.55"/>'
  '<stop offset="0.55" stop-color="#ffd98a" stop-opacity="0.16"/>'
  '<stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
  '<clipPath id="hwin"><rect x="120" y="96" width="840" height="660"/></clipPath></defs>')
# wall
a('<rect width="1080" height="1080" fill="#262b40"/>')
# window
a('<rect x="104" y="80" width="872" height="692" fill="#3d4463"/>')
a('<rect x="120" y="96" width="840" height="660" fill="#151a33"/>')
a('<g clip-path="url(#hwin)">')
# stars
import random
rnd = random.Random(7)
for _ in range(46):
    x, y = rnd.uniform(130, 950), rnd.uniform(110, 520)
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([1.6,2.2,2.8])}" fill="#f3eed8" opacity="{rnd.uniform(.5,.95):.2f}"/>')
# crescent moon (top right)
a('<circle cx="872" cy="178" r="40" fill="#f3eed8"/><circle cx="892" cy="164" r="36" fill="#151a33"/>')
# houses across the street, snowy roofs, lit windows
houses = [(110, 560, 190, 110), (300, 590, 150, 90), (450, 548, 210, 120), (660, 584, 150, 95), (810, 556, 190, 115)]
for (x, y, w, h) in houses:
    a(f'<rect x="{x}" y="{y}" width="{w}" height="300" fill="#232a4a"/>')
    a(f'<path d="M {x-14} {y} L {x+w/2} {y-h*0.62} L {x+w+14} {y} Z" fill="#2d3558"/>')
    a(f'<path d="M {x-14} {y} L {x+w/2} {y-h*0.62} L {x+w+14} {y} L {x+w+4} {y-8} L {x+w/2} {y-h*0.62+12} L {x-4} {y-8} Z" fill="#c9d1ea"/>')
    for k in range(2):
        wx = x + w*0.22 + k*w*0.4
        a(f'<rect x="{wx:.0f}" y="{y+26}" width="{w*0.18:.0f}" height="30" fill="#ffd98a" opacity="0.85"/>')
# snowy ground
a('<path d="M 120 676 C 340 660, 700 668, 960 656 L 960 760 L 120 760 Z" fill="#c9d1ea"/>')
# falling snow
for _ in range(70):
    x, y = rnd.uniform(126, 954), rnd.uniform(104, 700)
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([2.5,3.5,4.5])}" fill="#eef1f7" opacity="0.9"/>')
a('</g>')
# muntins
a('<rect x="533" y="96" width="14" height="660" fill="#3d4463"/>')
a('<rect x="120" y="420" width="840" height="12" fill="#3d4463"/>')

# glow from the candles (the one light source)
a(f'<ellipse cx="{MX}" cy="{SILL-210}" rx="300" ry="280" fill="url(#hglow)"/>')

# logo hanging from a cord, in the window
src = open(LOGO).read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', src, re.S).group(1)
inner = re.sub(r'<title>.*?</title>|<metadata>.*?</metadata>', '', inner, flags=re.S)
inner = inner.replace('id="', 'id="hl_').replace('url(#', 'url(#hl_')
s = LW / 852
lx = 540 - 478 * s
ly = LTOP - 40 * s
ring_x, ring_y = lx + 465 * s, ly + 60 * s
a(f'<path d="M {ring_x:.1f} 0 L {ring_x:.1f} {ring_y:.1f}" stroke="#9a5940" stroke-width="4"/>')
a(f'<g transform="translate({lx:.2f} {ly:.2f}) scale({s:.5f})">{inner}</g>')

# sill
a(f'<rect x="76" y="{SILL}" width="928" height="22" rx="4" fill="#6b5240"/>')
a(f'<rect x="88" y="{SILL+22}" width="904" height="18" fill="#4a3a30"/>')

# menorah (brass), 9 branches, the shamash raised in the middle
BR, BD = '#d9b25c', '#a8823e'
cy = SILL - 176
a(f'<path d="M {MX-70} {SILL} C {MX-60} {SILL-22}, {MX-22} {SILL-28}, {MX-12} {SILL-40} L {MX+12} {SILL-40} C {MX+22} {SILL-28}, {MX+60} {SILL-22}, {MX+70} {SILL} Z" fill="{BD}"/>')
a(f'<rect x="{MX-9}" y="{cy-6}" width="18" height="{SILL-40-cy+6}" fill="{BR}"/>')
for r in (40, 80, 120, 160):
    a(f'<path d="M {MX-r} {cy} A {r} {r*0.92} 0 0 0 {MX+r} {cy}" stroke="{BR}" stroke-width="10" fill="none"/>')
a(f'<ellipse cx="{MX}" cy="{cy+60}" rx="14" ry="10" fill="{BD}"/>')
cups = [MX + d for d in (-160, -120, -80, -40, 40, 80, 120, 160)]
def candle(x, top, h, col, stripe):
    a(f'<rect x="{x-8}" y="{top}" width="16" height="{h}" rx="2" fill="{col}"/>')
    a(f'<path d="M {x-8} {top+h*0.35} L {x+8} {top+h*0.25} L {x+8} {top+h*0.4} L {x-8} {top+h*0.5} Z" fill="{stripe}"/>')
    a(f'<path d="M {x} {top-4} L {x} {top-10}" stroke="#2b2e35" stroke-width="2.5"/>')
    a(f'<path d="M {x} {top-44} C {x+10} {top-28}, {x+11} {top-14}, {x} {top-8} C {x-11} {top-14}, {x-10} {top-28}, {x} {top-44} Z" fill="#f2b632"/>')
    a(f'<path d="M {x} {top-30} C {x+5} {top-22}, {x+5} {top-14}, {x} {top-11} C {x-5} {top-14}, {x-5} {top-22}, {x} {top-30} Z" fill="#ffe3a3"/>')
for i, x in enumerate(cups):
    a(f'<rect x="{x-14}" y="{cy-12}" width="28" height="12" rx="3" fill="{BD}"/>')
    blue = i % 2 == 0
    candle(x, cy-76, 64, '#6b7fa8' if blue else '#eef1f7', '#eef1f7' if blue else '#6b7fa8')
# shamash
a(f'<rect x="{MX-16}" y="{cy-52}" width="32" height="14" rx="3" fill="{BD}"/>')
a(f'<rect x="{MX-6}" y="{cy-40}" width="12" height="40" fill="{BR}"/>')
candle(MX, cy-116, 64, '#eef1f7', '#c9a45c')

# gelt
def gelt(x, y, r, tilt=0, wrapped=True):
    a(f'<g transform="rotate({tilt} {x} {y})">'
      f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*0.42}" fill="#c9a45c"/>'
      f'<ellipse cx="{x}" cy="{y-2.5}" rx="{r}" ry="{r*0.42}" fill="#f2b632"/>'
      f'<ellipse cx="{x}" cy="{y-2.5}" rx="{r*0.62}" ry="{r*0.26}" fill="none" stroke="#c9a45c" stroke-width="2"/></g>')
def gelt_up(x, y, r):   # a coin standing on its edge
    a(f'<circle cx="{x}" cy="{y-r}" r="{r}" fill="#c9a45c"/><circle cx="{x-2}" cy="{y-r}" r="{r-2}" fill="#f2b632"/>'
      f'<circle cx="{x-2}" cy="{y-r}" r="{r*0.6}" fill="none" stroke="#c9a45c" stroke-width="2"/>')
gelt(MX-210, SILL-4, 15); gelt(MX+196, SILL-5, 14, 4); gelt_up(MX+226, SILL, 13)
gelt(580, SILL-4, 15, -3); gelt(612, SILL-8, 14, 5); gelt(596, SILL-12, 14); gelt(896, SILL-4, 15)

# plate with a sufganiyah (jelly doughnut), dusted with sugar, jelly peeking out
px = 950
a(f'<ellipse cx="{px}" cy="{SILL-3}" rx="44" ry="8" fill="#c9d1ea"/><ellipse cx="{px}" cy="{SILL-6}" rx="34" ry="5" fill="#eef1f7"/>')
a(f'<ellipse cx="{px}" cy="{SILL-26}" rx="32" ry="22" fill="#d79a5a"/>')
a(f'<path d="M {px-31} {SILL-30} C {px-28} {SILL-54}, {px+28} {SILL-54}, {px+31} {SILL-30} C {px+20} {SILL-36}, {px+12} {SILL-28}, {px+2} {SILL-34} C {px-8} {SILL-27}, {px-20} {SILL-36}, {px-31} {SILL-30} Z" fill="#f6f2ea"/>')
a(f'<path d="M {px+20} {SILL-22} C {px+30} {SILL-24}, {px+36} {SILL-16}, {px+30} {SILL-10} C {px+26} {SILL-14}, {px+20} {SILL-16}, {px+20} {SILL-22} Z" fill="#c9473a"/>')

# dreidel, spinning, between the menorah and the bird
dx, dy = 668, SILL
a(f'<g transform="rotate(-14 {dx} {dy})">'
  f'<path d="M {dx-26} {dy-70} L {dx+26} {dy-70} L {dx+26} {dy-28} L {dx} {dy} L {dx-26} {dy-28} Z" fill="#6b7fa8"/>'
  f'<path d="M {dx+6} {dy-70} L {dx+26} {dy-70} L {dx+26} {dy-28} L {dx+4} {dy-4} Z" fill="#56688f"/>'
  f'<rect x="{dx-4}" y="{dy-92}" width="8" height="24" rx="3" fill="#c9a45c"/>'
  f'<path d="M {dx-12} {dy-60} L {dx-2} {dy-60} L {dx-2} {dy-36} M {dx-2} {dy-48} L {dx-14} {dy-34} M {dx-2} {dy-36} L {dx+2} {dy-34}" stroke="#eef1f7" stroke-width="4.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
  '</g>')
for k, r in enumerate((44, 56)):
    a(f'<path d="M {dx-r} {dy-30-k*6} A {r} {r*0.3} 0 0 0 {dx+r} {dy-30-k*6}" stroke="#c9d1ea" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="0.8"/>')

# the bird, awake and happy, facing left toward the candles, in a knitted scarf
BIRD_BODY = '''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>'''
# scarf tail hanging down her chest (drawn over the body)
SB, SW = '#6b7fa8', '#eef1f7'
scarf_tail = (f'<path d="M 318 708 C 332 740, 344 770, 350 810 L 322 816 C 318 780, 308 748, 296 716 Z" fill="{SB}"/>'
  f'<path d="M 326 744 L 340 740 L 344 756 L 330 761 Z M 335 774 L 347 771 L 350 787 L 338 790 Z" fill="{SW}"/>'
  f'<path d="M 324 816 L 322 830 M 332 815 L 331 830 M 340 813 L 340 828 M 348 811 L 349 826" stroke="{SB}" stroke-width="4" stroke-linecap="round"/>')
HEAD = CREST + '''<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>
<path d="M 322 646 Q 334 632 346 646" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"/>
<ellipse cx="346" cy="664" rx="13" ry="8" fill="#f2a7a0" fill-opacity="0.7"/>
<path d="M 357 662 Q 352 668 344 666" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>
<circle cx="380" cy="664" r="2.6" fill="#f6f2ea"/><circle cx="373" cy="674" r="2.2" fill="#f6f2ea"/><circle cx="385" cy="672" r="1.8" fill="#f6f2ea"/>'''
# scarf wrap around the neck (over the bottom of the head)
scarf_wrap = (f'<path d="M 252 688 Q 306 726 364 684 L 368 712 Q 306 758 250 716 Z" fill="{SB}"/>'
  f'<path d="M 270 702 L 282 708 L 278 734 L 266 728 Z M 300 712 L 314 712 L 314 740 L 300 740 Z M 334 704 L 346 698 L 350 724 L 338 731 Z" fill="{SW}"/>')
bird = BIRD_BODY + scarf_tail + HEAD + scarf_wrap
a(f'<g transform="translate({BX} {SILL}) scale({-BS} {BS}) translate(-276 -908)">{bird}</g>')

# three small hearts rising from her head (happy), up and to the right, away from the logo
hx, hy = BX + 52, SILL - 300
def heart(x, y, w):
    k = w / 40
    a(f'<path transform="translate({x} {y}) scale({k})" d="M 0 12 C -6 0, -22 -2, -20 -16 C -18 -28, -4 -28, 0 -18 C 4 -28, 18 -28, 20 -16 C 22 -2, 6 0, 0 12 Z" fill="#e0525a"/>')
heart(hx, hy, 22); heart(hx + 30, hy - 44, 30); heart(hx + 66, hy - 100, 40)

# greeting
a('<text x="540" y="962" text-anchor="middle" font-family="Space Grotesk" font-weight="700" font-size="96" letter-spacing="-1.5">'
  '<tspan fill="#eef1f7">Happy </tspan><tspan fill="#f2b632">Hanukkah</tspan></text>')

open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(o))
print('ok')
