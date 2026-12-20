# "Tiny bird. Flock mentality." (draft): she pecks in a plant-stand pot of wood chips, eyes closed,
# daydreaming of foraging on the lawn with her flock: the family, as cockatiels with their own human heads.
# Writes inner.svg next to itself. Heads come from lineup/scene.py (girlish_head, MAN_HEAD, boy_head, elder_head).
import os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
src = open('/home/claude/lineup/scene.py').read()
exec(src[:src.index('# ---------- bodies')])          # SK, pts, girlish_head, MAN_HEAD, boy_head, elder_head
P = []; a = P.append
random.seed(int(os.environ.get('SEED', 7)))

# ---------- bird parts (reference frame, feet ~ 276,905; head centre 310,645) ----------
TAIL = '''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"/>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"/>'''
BODY = '''<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"/>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"/>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"/>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"/>'''
CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"/>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"/>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"/>'''
HAPPY_FACE = '''<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>
<path d="M 318 644 Q 334 628 350 644" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"/>
<ellipse cx="330" cy="668" rx="13" ry="8" fill="#f2a7a0" opacity="0.7"/>
<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/>
<path d="M 360 664 Q 352 668 345 660" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>'''
FEET = '''<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"/>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"/>'''

def rot(x, y, ang, cx=276, cy=905):
    t = math.radians(ang); dx, dy = x - cx, y - cy
    return cx + dx*math.cos(t) - dy*math.sin(t), cy + dx*math.sin(t) + dy*math.cos(t)

CROWN = ('<path d="M 262 604 L 254 546 L 280 572 L 300 532 L 320 568 L 346 540 L 342 602 C 316 592, 288 594, 262 604 Z" fill="#f2b632"/>'
         '<path d="M 262 604 C 288 594, 316 592, 342 602 L 341 588 C 314 579, 288 581, 261 591 Z" fill="#d9a030"/>'
         '<circle cx="301" cy="589" r="7" fill="#c9473a"/><circle cx="254" cy="546" r="6" fill="#f2b632"/>'
         '<circle cx="300" cy="532" r="6" fill="#f2b632"/><circle cx="346" cy="540" r="6" fill="#f2b632"/>')

def pecker(fx, fy, s, lean, head, headrot, mirror=False, head_svg=None, head_scale=1.0, crown=False):
    """a cockatiel body leaning forward by `lean` degrees about her feet, with either her own head (head_svg None)
    or a human head group (frame centre 0,0) in place of hers. Feet at (fx, fy), scale s."""
    hx, hy = rot(310, 645, lean)
    ox, oy = rot(276+head[0], 905+head[1], lean); hx += ox-276; hy += oy-905
    m = 'scale(-1 1) ' if mirror else ''
    g = [f'<g transform="translate({fx:.1f} {fy:.1f}) {m}scale({s:.3f}) translate(-276 -905)">']
    g.append(f'<g transform="rotate({lean} 276 905)">{TAIL}{BODY}</g>')
    g.append(FEET)
    if head_svg is None:
        g.append(f'<g transform="translate({hx-310:.1f} {hy-645:.1f}) rotate({headrot} 310 645)">{CREST}{HAPPY_FACE}{CROWN if crown else ''}</g>')
    else:
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({headrot}) scale({head_scale:.3f})">{head_svg}</g>')
    g.append('</g>')
    return ''.join(g)

# ---------- room (day) ----------
a('<rect x="0" y="0" width="1080" height="1080" fill="#b9c8d6"/>')
a('<rect x="0" y="820" width="1080" height="260" fill="#b08a66"/>')
for y in [866, 930, 1010]:
    a(f'<path d="M 0 {y} L 1080 {y}" stroke="#a37e5c" stroke-width="3"/>')
a('<rect x="0" y="812" width="1080" height="12" fill="#e6dfd2"/>')
# sun patch from an off-frame window, left
a('<path d="M 40 836 L 300 836 L 230 1080 L -80 1080 Z" fill="#c9a37c" opacity="0.55"/>')
# rug behind the caption
a('<path d="M 600 842 L 1080 842 L 1080 1080 L 540 1080 Z" fill="#d8cfc0"/>')
a('<path d="M 610 850 L 1080 850 L 1080 1080 L 552 1080 Z" fill="#efe9de"/>')

# ---------- plant stand ----------
PX = 360   # pot centre
WOOD, WOODD, WOODL = "#6b5240", "#4a3a30", "#8a6a50"
a(f'<path d="M {PX-110} 806 L {PX-128} 986 L {PX-110} 986 L {PX-84} 806 Z" fill="{WOOD}"/>')
a(f'<path d="M {PX+110} 806 L {PX+128} 986 L {PX+110} 986 L {PX+84} 806 Z" fill="{WOOD}"/>')
a(f'<path d="M {PX-12} 806 L {PX-14} 970 L {PX+14} 970 L {PX+12} 806 Z" fill="{WOODD}"/>')
a(f'<rect x="{PX-118}" y="910" width="236" height="12" rx="4" fill="{WOODD}"/>')
a(f'<ellipse cx="{PX}" cy="804" rx="150" ry="20" fill="{WOODD}"/>')
a(f'<ellipse cx="{PX}" cy="796" rx="150" ry="20" fill="{WOOD}"/>')
a(f'<ellipse cx="{PX}" cy="792" rx="140" ry="15" fill="{WOODL}"/>')

# ---------- pot ----------
RIMY = 690
a(f'<path d="M {PX-112} {RIMY+18} L {PX-88} 796 C {PX-60} 806, {PX+60} 806, {PX+88} 796 L {PX+112} {RIMY+18} Z" fill="#b5694e"/>')
a(f'<path d="M {PX-60} {RIMY+40} L {PX-48} 790" stroke="#c9774f" stroke-width="10" stroke-linecap="round" opacity="0.6"/>')
a(f'<rect x="{PX-130}" y="{RIMY-4}" width="260" height="36" rx="8" fill="#c9673f"/>')
a(f'<ellipse cx="{PX}" cy="{RIMY-2}" rx="130" ry="22" fill="#c9673f"/>')
a(f'<ellipse cx="{PX}" cy="{RIMY-2}" rx="116" ry="17" fill="#5b4636"/>')
# a small leafy plant at the back of the pot
for (bx, tx, ty, w) in [(PX+60, PX+40, 600, 22), (PX+70, PX+96, 580, 24), (PX+80, PX+140, 620, 20)]:
    a(f'<path d="M {bx} {RIMY-6} Q {(bx+tx)/2-10} {(RIMY+ty)/2} {tx} {ty}" stroke="#4f6b5c" stroke-width="5" fill="none"/>')
    ang = math.degrees(math.atan2(ty-RIMY, tx-bx))
    a(f'<ellipse cx="{tx}" cy="{ty}" rx="{w}" ry="{w*0.5}" fill="#6f9a6a" transform="rotate({ang:.0f} {tx} {ty})"/>')
    a(f'<path d="M {tx-w*0.8*math.cos(math.radians(ang)):.1f} {ty-w*0.8*math.sin(math.radians(ang)):.1f} L {tx+w*0.8*math.cos(math.radians(ang)):.1f} {ty+w*0.8*math.sin(math.radians(ang)):.1f}" stroke="#5c8558" stroke-width="3" transform=""/>')

# wood chips heaped in the pot (a low mound clipped by the rim ellipse, chips piling slightly above it)
CHIPS = ["#c9a45c", "#a8823e", "#8a6a48", "#d8b878", "#b88a5a", "#7a5a3e"]
a(f'<defs><clipPath id="potTop"><path d="M {PX-116} {RIMY-2} C {PX-100} {RIMY-30}, {PX+100} {RIMY-30}, {PX+116} {RIMY-2} A 116 17 0 0 1 {PX-116} {RIMY-2} Z"/></clipPath></defs>')
a(f'<g clip-path="url(#potTop)"><rect x="{PX-120}" y="{RIMY-40}" width="240" height="60" fill="#6b5240"/>')
for i in range(150):
    u = random.uniform(-1, 1); v = random.uniform(-1, 1)
    x = PX + u*112; top = RIMY - 2 - 22*(1-u*u) ; y = top + (v+1)/2*(RIMY+16-top)
    w, h = random.uniform(10, 18), random.uniform(5, 8)
    a(f'<rect x="{x-w/2:.1f}" y="{y-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="{random.choice(CHIPS)}" transform="rotate({random.uniform(-60,60):.0f} {x:.1f} {y:.1f})"/>')
a('</g>')
# chips on the rim front edge (so the rim reads in front of the mound)
a(f'<path d="M {PX-130} {RIMY-2} A 130 22 0 0 0 {PX+130} {RIMY-2} L {PX+130} {RIMY+8} A 130 22 0 0 1 {PX-130} {RIMY+8} Z" fill="#c9673f"/>')
a(f'<path d="M {PX-130} {RIMY+8} A 130 22 0 0 0 {PX+130} {RIMY+8} L {PX+130} {RIMY+32} L {PX-130} {RIMY+32} Z" fill="#c9673f"/>')
a(f'<path d="M {PX-130} {RIMY+30} L {PX+130} {RIMY+30}" stroke="#a85a3e" stroke-width="4"/>')
# chips she has flicked out: on the stand and the floor
for x, y, r_ in [(PX+170, 792, 20), (PX+152, 800, -30), (PX-160, 798, 40), (PX+230, 972, 15), (PX+258, 980, -50), (PX-200, 990, 70), (PX+190, 1000, 10)]:
    a(f'<rect x="{x-8}" y="{y-3}" width="16" height="7" rx="2" fill="{random.choice(CHIPS)}" transform="rotate({r_} {x} {y})"/>')

# ---------- the real bird: on the left of the rim, facing right, leaning in, beak in the chips ----------
BS = float(os.environ.get('BS', 0.5)); LEAN = float(os.environ.get('LEAN', 58)); HR = float(os.environ.get('HR', 22))
FX, FY = float(os.environ.get('FX', 248)), float(os.environ.get('FY', RIMY-6))
HO = (float(os.environ.get('HOX', 30)), float(os.environ.get('HOY', 60)))
a(pecker(FX, FY, BS, LEAN, HO, HR))
hx, hy = rot(310, 645, LEAN); ox, oy = rot(276+HO[0], 905+HO[1], LEAN); hx += ox-276; hy += oy-905
HX, HY = FX + (hx-276)*BS, FY + (hy-905)*BS     # her head centre on the page
# chips kicked up by her beak
for x, y, r_ in [(HX+70, HY+20, 30), (HX+92, HY-2, -20), (HX+56, HY-14, 60)]:
    a(f'<rect x="{x-7:.1f}" y="{y-3:.1f}" width="14" height="6" rx="2" fill="{random.choice(CHIPS)}" transform="rotate({r_} {x:.1f} {y:.1f})"/>')

# ---------- dream bubble ----------
CX, CY, RX, RY = float(os.environ.get('CX', 556)), float(os.environ.get('CY', 274)), 440, 215
a(f'<defs><clipPath id="dream"><ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}"/></clipPath>'
  '<linearGradient id="daysky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8fb3e0"/><stop offset="1" stop-color="#d6e6f4"/></linearGradient></defs>')
a('<g fill="#eef1f7">')
for k in range(14):
    t = 2*math.pi*k/14
    a(f'<circle cx="{CX+RX*math.cos(t):.0f}" cy="{CY+RY*math.sin(t):.0f}" r="{56 + (k%3)*3}"/>')
a(f'<ellipse cx="{CX}" cy="{CY}" rx="{RX}" ry="{RY}"/>')
# trail from her head (behind and above) up to the bubble
for (x, y, r_) in [(HX-10, HY-80, 9), (HX+4, HY-118, 14), (HX+30, HY-160, 20)]:
    a(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r_}"/>')
a('</g>')

a('<g clip-path="url(#dream)">')
a(f'<rect x="{CX-RX}" y="{CY-RY}" width="{2*RX}" height="{2*RY}" fill="url(#daysky)"/>')
a(f'<circle cx="{CX+250}" cy="{CY-120}" r="34" fill="#f3eed8"/>')
# a fence and some shrubs at the back of the lawn
a(f'<rect x="{CX-RX}" y="{CY-54}" width="{2*RX}" height="12" fill="#e6dfd2"/>')
for x in range(int(CX-RX), int(CX+RX), 34):
    a(f'<path d="M {x} {CY+2} L {x} {CY-66} L {x+11} {CY-76} L {x+22} {CY-66} L {x+22} {CY+2} Z" fill="#eef1f7"/>')
for x, r_ in [(CX-330, 60), (CX-250, 46), (CX+300, 64), (CX+220, 44), (CX+370, 50)]:
    a(f'<circle cx="{x}" cy="{CY-20}" r="{r_}" fill="#4f6b5c"/>')
a(f'<rect x="{CX-RX}" y="{CY-10}" width="{2*RX}" height="{RY+20}" fill="#8fbf6a"/>')
a(f'<path d="M {CX-RX} {CY-10} L {CX+RX} {CY-10}" stroke="#7aa85a" stroke-width="6"/>')
# grass tufts
for i in range(46):
    x = random.uniform(CX-RX, CX+RX); y = random.uniform(CY+6, CY+RY)
    a(f'<path d="M {x-6:.0f} {y:.0f} L {x-3:.0f} {y-11:.0f} L {x:.0f} {y:.0f} L {x+3:.0f} {y-13:.0f} L {x+6:.0f} {y:.0f} Z" fill="#7aa85a"/>')

# the flock: (head, radius in head frame, x, feetY, scale, lean, head offset, head rot, mirror)
GIRL = girlish_head("#e8c77a", "#f3dc9a", "#c9a45c", "#4f8ed0", "#c9a45c", stretch=0.55, clip="#c9a45c")
SIS = girlish_head("#7a5236", "#9a6e4c", "#5a3c27", "#7a4e2c", "#5a3c27", stretch=0.55, round_face=True)
MOM = girlish_head("#6e4a30", "#8f6646", "#523622", "#8a7d3c", "#523622", stretch=0.75, glasses="#3b2a24", volume=6)
PHONES = ('<path d="M -8 -6 C -12 -70, 50 -78, 52 -30" stroke="#2b2e35" stroke-width="9" fill="none" stroke-linecap="round" transform="rotate(-20)"/>'
          '<ellipse cx="0" cy="6" rx="15" ry="20" fill="#c9673f"/><ellipse cx="0" cy="6" rx="9" ry="13" fill="#b0582f"/>')
def hs(r): return 62 / r * float(os.environ.get('HK', 1.25))           # human head as big as her own head
flock = [
    # (name, head, head frame radius, x, feet y, scale, body lean, head rot, mirror). Head offset forward/down in her frame.
    # back row, smaller
    ('elder', elder_head() + PHONES, 54, CX-165, CY+92, 0.22, 52, 40, True),   # facing away from her, headphones on
    ('boy', boy_head(), 54, CX+215, CY+90, 0.22, 56, 44, True),
    # front row
    ('man', MAN_HEAD, 54, CX-262, CY+140, 0.27, 56, 44, False),
    ('mother', MOM, 49, CX-140, CY+168, 0.27, 50, 34, False),
    ('bird', None, 0, CX-10, CY+186, 0.28, 56, 22, False),
    ('girl', GIRL, 49, CX+168, CY+178, 0.28, 50, 34, True),
    ('sister', SIS, 49, CX+282, CY+138, 0.27, 50, 34, True),
]
FK = float(os.environ.get('FK', 1.2))
a(f'<g transform="translate({CX} {CY+120}) scale({FK}) translate({-CX} {-(CY+150)})">')
for name, head, r, x, y, s, lean, hr, mir in flock:
    if head is None:
        a(pecker(x, y, s, lean, (30, 60), hr, mir, crown=True))
    else:
        a(pecker(x, y, s, lean, (40, 66), hr, mir, head_svg=head, head_scale=hs(r)))
a('</g>')
a('</g>')

open(os.path.join(HERE, 'inner.svg'), 'w').write('\n'.join(P))
print('ok', round(HX), round(HY))
