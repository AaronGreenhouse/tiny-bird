# Tiny bird #15 (draft): Fluffy potato. A close-up of the kitchen worktop. A cream bowl of potatoes sits on the
# blue worktop, and nestled among them, fluffed up round and plump with her eyes happily shut, is the bird. The
# girl, peeling potatoes for dinner, reaches into the bowl for the next one and freezes mid-reach: double take.
import os, math, random
P = []; a = P.append
E = lambda k, d: float(os.environ.get(k, d))
D = os.path.dirname(os.path.abspath(__file__))
_src = open('/home/claude/lineup/scene.py').read().split("\na(f'<rect x=\"0\" y=\"0\" width=\"{W}\"")[0]
LN = {'__file__': '/home/claude/lineup/scene.py'}; exec(_src, LN)

WALL = "#b9c8d6"
WT = 628          # worktop back edge (meets the wall)
WF = 676          # worktop front edge
CT = 694          # cabinet top (under the worktop's front lip)

# ---------- wall ----------
a(f'<rect x="0" y="0" width="1080" height="1080" fill="{WALL}"></rect>')
# the sliding door's frame at the right edge (the counter stops short of it): glimpse of the backyard
a('<defs><clipPath id="kDoor"><rect x="1010" y="70" width="80" height="700"></rect></clipPath></defs>')
a('<rect x="992" y="52" width="100" height="720" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#kDoor)"><rect x="1010" y="70" width="80" height="700" fill="#8fc7ee"></rect>')
a('<circle cx="1060" cy="300" r="90" fill="#6f9a6a"></circle><circle cx="1090" cy="420" r="80" fill="#5e8a5a"></circle>')
a('<rect x="1052" y="380" width="18" height="300" fill="#6b5240"></rect>')
a('<rect x="1010" y="560" width="80" height="210" fill="#8db86e"></rect>')
a('<rect x="1010" y="540" width="80" height="22" fill="#d8cfc0"></rect>')
for x in range(1016, 1090, 26):
    a(f'<rect x="{x}" y="526" width="14" height="36" rx="3" fill="#e6dfd2"></rect>')
a('<path d="M 1030 70 L 1070 70 L 1010 200 L 1010 120 Z" fill="#ffffff" opacity="0.2"></path></g>')
a('<rect x="992" y="70" width="18" height="702" fill="#e6dfd2"></rect>')
a('<rect x="980" y="20" width="110" height="46" rx="16" fill="#eef1f7"></rect><rect x="980" y="56" width="110" height="10" rx="5" fill="#dfe3ec"></rect>')
a('<rect x="1010" y="66" width="80" height="54" fill="#e6dfd2"></rect><rect x="1010" y="116" width="80" height="8" fill="#d8cfc0"></rect>')

# clock (cream face, terracotta rim, navy hands): about half past five, time to start dinner
CX, CY, CR = 800, 170, 74
a(f'<circle cx="{CX}" cy="{CY}" r="{CR}" fill="#f4f1ea"></circle>')
a(f'<circle cx="{CX}" cy="{CY}" r="{CR}" fill="none" stroke="#c9673f" stroke-width="11"></circle>')
for i in range(12):
    t = math.radians(i * 30)
    a(f'<circle cx="{CX+56*math.sin(t):.1f}" cy="{CY-56*math.cos(t):.1f}" r="3.6" fill="#3d4463"></circle>')
def hand(deg, L, w):
    t = math.radians(deg); return f'<path d="M {CX} {CY} L {CX+L*math.sin(t):.1f} {CY-L*math.cos(t):.1f}" stroke="#262b40" stroke-width="{w}" stroke-linecap="round"></path>'
a(hand(165, 32, 7)); a(hand(180, 50, 4.5)); a(f'<circle cx="{CX}" cy="{CY}" r="7" fill="#262b40"></circle>')

# ---------- counter: blue worktop seen a little from above, cream cabinets below ----------
a(f'<rect x="0" y="{CT}" width="980" height="{1080-CT}" fill="#f4f1ea"></rect>')
# a row of drawers, then doors; the right-hand door is one wide plain panel, the caption sits on it
for (x0, x1) in [(14, 310), (326, 622), (638, 966)]:
    a(f'<rect x="{x0}" y="{CT+22}" width="{x1-x0}" height="72" rx="5" fill="#ebe5da"></rect>')
    a(f'<rect x="{(x0+x1)//2-26}" y="{CT+50}" width="52" height="8" rx="4" fill="#a7abb3"></rect>')
for (x0, x1, hx) in [(14, 310, 290), (326, 622, 344), (638, 966, 656)]:
    a(f'<rect x="{x0}" y="{CT+110}" width="{x1-x0}" height="{1080-CT-110}" rx="5" fill="#ebe5da"></rect>')
    a(f'<rect x="{hx-4}" y="{CT+128}" width="8" height="52" rx="4" fill="#a7abb3"></rect>')
a(f'<path d="M 0 {WT} L 990 {WT} L 990 {WF} L 0 {WF} Z" fill="#7a8db5"></path>')      # top surface (lit)
a(f'<rect x="0" y="{WF}" width="990" height="20" rx="3" fill="#6b7fa8"></rect>')          # front edge
a(f'<rect x="0" y="{WF+20}" width="980" height="6" fill="#5b6e96" opacity="0.6"></rect>')  # lip shadow

# ---------- against the wall: a wooden cutting board leaning behind the bowl, and a terracotta utensil crock
# with wooden spoons and a spatula behind the frying pan ----------
CBX, CBY = E('CBX', 410), 640        # board's bottom centre on the worktop
a(f'<g transform="rotate(-7 {CBX} {CBY})">'
  f'<rect x="{CBX-78}" y="{CBY-286}" width="156" height="286" rx="22" fill="#9a6a44"></rect>'
  f'<rect x="{CBX-78}" y="{CBY-286}" width="14" height="286" rx="7" fill="#7d5536"></rect>'
  f'<rect x="{CBX-24}" y="{CBY-262}" width="48" height="18" rx="9" fill="#b9c8d6"></rect>'
  f'<path d="M {CBX-30} {CBY-200} q 30 -6 56 4 M {CBX-20} {CBY-150} q 26 -4 44 2" stroke="#8a5f3e" stroke-width="3" fill="none" stroke-linecap="round" opacity="0.8"></path>'
  f'</g>')
UX, UY = E('UX', 934), 640           # crock bottom centre
# utensils first (they stand in the crock): two wooden spoons and a spatula
a(f'<path d="M {UX-18} {UY-90} L {UX-40} {UY-206}" stroke="#c4935f" stroke-width="8" stroke-linecap="round"></path>')
a(f'<ellipse cx="{UX-44}" cy="{UY-228}" rx="14" ry="22" fill="#c4935f" transform="rotate(-11 {UX-44} {UY-228})"></ellipse>')
a(f'<path d="M {UX+16} {UY-90} L {UX+36} {UY-196}" stroke="#9a6a44" stroke-width="8" stroke-linecap="round"></path>')
a(f'<ellipse cx="{UX+40}" cy="{UY-216}" rx="12" ry="19" fill="#9a6a44" transform="rotate(11 {UX+40} {UY-216})"></ellipse>')
a(f'<path d="M {UX} {UY-90} L {UX+2} {UY-206}" stroke="#2b2e35" stroke-width="8" stroke-linecap="round"></path>')
a(f'<rect x="{UX-20}" y="{UY-266}" width="44" height="62" rx="7" fill="#3d4463"></rect>')
a(f'<path d="M {UX-8} {UY-256} L {UX-8} {UY-218} M {UX+2} {UY-256} L {UX+2} {UY-218} M {UX+12} {UY-256} L {UX+12} {UY-218}" stroke="#2b2e35" stroke-width="3.5" stroke-linecap="round"></path>')
# the crock
a(f'<path d="M {UX-44} {UY-108} L {UX+44} {UY-108} L {UX+38} {UY} L {UX-38} {UY} Z" fill="#b5694e"></path>')
a(f'<rect x="{UX-48}" y="{UY-116}" width="96" height="14" rx="5" fill="#9a5940"></rect>')
a(f'<rect x="{UX-41}" y="{UY-70}" width="82" height="8" fill="#9a5940" opacity="0.6"></rect>')

# ---------- on the worktop (right): a frying pan of golden fried potato wedges, dinner almost ready ----------
def potato_path(cx, cy, rx, ry, rot, seed):
    r = random.Random(seed); n = 8
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        j = r.uniform(0.9, 1.08)
        x, y = rx * j * math.cos(t), ry * j * math.sin(t)
        c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    # smooth closed curve through the points (Catmull-Rom to Bezier)
    d = f'M {pts[0][0]:.1f} {pts[0][1]:.1f} '
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6)
        c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
        d += f'C {c1[0]:.1f} {c1[1]:.1f}, {c2[0]:.1f} {c2[1]:.1f}, {p2[0]:.1f} {p2[1]:.1f} '
    return d + 'Z'
def potato(cx, cy, rx, ry, rot, seed, peeled=False):
    o = []
    tones = [("#c9a45c", "#b8924e"), ("#d2ae68", "#bf9a55"), ("#bf9850", "#aa8644")]
    base, shade = tones[seed % 3]
    spot = "#a8823e"
    if peeled: base, shade, spot = "#f3dc9a", "#e8c77a", "#d9b25c"
    d = potato_path(cx, cy, rx, ry, rot, seed)
    cid = f'pc{seed}'
    o.append(f'<defs><clipPath id="{cid}"><path d="{d}"></path></clipPath></defs>')
    o.append(f'<path d="{d}" fill="{base}"></path>')
    # flat shade along the underside
    o.append(f'<g clip-path="url(#{cid})"><ellipse cx="{cx+rx*0.1:.1f}" cy="{cy+ry*1.05:.1f}" rx="{rx*1.1:.1f}" ry="{ry*0.55:.1f}" fill="{shade}"></ellipse></g>')
    r = random.Random(seed * 7 + 1)
    for k in range(4 if not peeled else 2):
        sx = cx + r.uniform(-0.6, 0.6) * rx; sy = cy + r.uniform(-0.5, 0.3) * ry
        if peeled:
            o.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="2.6" ry="2" fill="{spot}"></ellipse>')
        elif k % 2:
            o.append(f'<path d="M {sx-5:.1f} {sy:.1f} q 5 -4 10 0" stroke="{spot}" stroke-width="2.6" fill="none" stroke-linecap="round"></path>')
        else:
            o.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{r.uniform(3, 5):.1f}" ry="{r.uniform(2, 3.4):.1f}" fill="{spot}"></ellipse>')
    return "".join(o)
PX0, PY0 = E('PANX', 900), 616
# a round cork trivet under the pan
a(f'<path d="M {PX0-84} 652 L {PX0-84} 660 A 84 12 0 0 0 {PX0+84} 660 L {PX0+84} 652 Z" fill="#b8875a"></path>')
a(f'<ellipse cx="{PX0}" cy="652" rx="84" ry="12" fill="#d2a46c"></ellipse>')
# handle out to the right
a(f'<path d="M {PX0+60} {PY0+6} L {PX0+128} {PY0-10}" stroke="#2b2e35" stroke-width="14" stroke-linecap="round"></path>')
# pan body (slightly from above): dark outside, rim, and the inside floor
a(f'<path d="M {PX0-82} {PY0} C {PX0-80} {PY0+26}, {PX0-62} {PY0+34}, {PX0-50} {PY0+34} L {PX0+50} {PY0+34} C {PX0+62} {PY0+34}, {PX0+80} {PY0+26}, {PX0+82} {PY0} Z" fill="#3d4463"></path>')
a(f'<ellipse cx="{PX0}" cy="{PY0}" rx="82" ry="20" fill="#2b2e35"></ellipse>')
a(f'<ellipse cx="{PX0}" cy="{PY0+2}" rx="72" ry="15" fill="#3a3f52"></ellipse>')
# fried potato wedges, heaped: golden faces, browned crisp edges
rf = random.Random(21)
def wedge(x, y, L, rot, c=("#f2b632", "#c9873a")):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M {-L/2:.1f} 4 Q {-L/2:.1f} -9 {-L/2+8:.1f} -10 L {L/2:.1f} -2 Q {L/2+3:.1f} 4 {L/2-2:.1f} 7 Z" fill="{c[1]}"></path>'
            f'<path d="M {-L/2+3:.1f} 1 Q {-L/2+4:.1f} -6 {-L/2+10:.1f} -6 L {L/2-3:.1f} -1 Q {L/2-2:.1f} 3 {L/2-6:.1f} 4 Z" fill="{c[0]}"></path></g>')
for (dx, dy, rot) in [(-50, 0, -14), (-22, 4, 12), (8, 2, -6), (38, 0, 18), (54, 4, -20), (-38, -8, 26), (-8, -10, -24),
                      (22, -9, 8), (46, -6, -4), (-20, -18, 4), (12, -20, 20), (-2, -6, 40)]:
    a(wedge(PX0+dx, PY0+dy, rf.uniform(30, 38), rot))
# a little steam
for (dx, ph) in [(-58, 0), (-28, 1)]:
    a(f'<path d="M {PX0+dx} {PY0-34} q -8 -14 0 -26 q 8 -12 0 -26" stroke="#eef1f7" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.7"></path>')

# ---------- the bowl of potatoes ----------
BX, RIM = E('BX', 570), E('RIM', 548)     # bowl centre x, rim y
BRX, BRY = 236, 34
BASE = 662
a(f'<ellipse cx="{BX}" cy="{BASE+2}" rx="150" ry="12" fill="#5b6e96" opacity="0.55"></ellipse>')
a(f'<ellipse cx="{BX}" cy="{RIM}" rx="{BRX}" ry="{BRY}" fill="#e6dfd2"></ellipse>')           # back inside of the bowl
a(f'<ellipse cx="{BX}" cy="{RIM+6}" rx="{BRX-14}" ry="{BRY-8}" fill="#d8cfc0"></ellipse>')
# back row of potatoes, piled above the rim
for (dx, dy, rx, ry, rot, sd) in [(-168, -14, 58, 42, -12, 1), (-84, -40, 62, 44, 8, 2), (118, -38, 60, 42, 14, 3), (186, -10, 54, 40, -6, 4), (190, 14, 50, 34, 10, 8)]:
    a(potato(BX+dx, RIM+dy, rx, ry, rot, sd))

# ---------- the bird, fluffed up, nestled among the potatoes, facing the girl (mirrored) ----------
FX, FY, S = E("FX", 604), E('FY', 600), E('S', 0.72)
HD = E('HD', 44)        # head sunk into the fluffed body (bird units)
def bird():
    B = []; b = B.append
    # tail, swung back so it rests over the bowl's rim
    b(f'<g transform="rotate({E("TR", 88)} 262 874) translate(262 874) scale(1.15) translate(-262 -874)">')
    b('<path d="M 232 868 L 140 1046 Q 138 1074 166 1062 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 186 1056 Q 186 1082 210 1066 L 284 880 Z" fill="#9ba0a8"></path>')
    b('</g>')
    # body fluffed: rounder and fuller, but still her shape (not a ball): body, belly, wing, wing patch
    b('<ellipse cx="262" cy="790" rx="114" ry="116" fill="#8a8f98" transform="rotate(-24 262 790)"></ellipse>')
    b('<ellipse cx="300" cy="806" rx="76" ry="96" fill="#a7abb3" transform="rotate(-24 304 806)"></ellipse>')
    b('<path d="M 212 700 C 150 750, 150 860, 200 912 C 248 890, 282 806, 270 726 Z" fill="#6e737c"></path>')
    b('<path d="M 194 772 C 182 812, 192 852, 206 872 C 224 842, 232 802, 226 770 Z" fill="#f1f1ee"></path>')
    # head: sunk low into the fluff, crest relaxed a little
    b(f'<g transform="translate(6 {HD}) rotate(-6 310 645)">')
    b('<g transform="rotate(-8 310 645)">')
    b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
    b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
    b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
    b('</g>')
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    b('<ellipse cx="344" cy="664" rx="15" ry="9" fill="#f2a7a0" opacity="0.7"></ellipse>')
    b('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
    b('<path d="M 358 664 Q 352 662 349 655" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
    if E('FRY', 1):   # a stolen fried potato wedge held crosswise in the tip of her beak
        b('<g transform="translate(384 690) rotate(72) scale(1.45)"><path d="M -34 6 Q -34 -12 -24 -14 L 36 -3 Q 40 5 34 10 Z" fill="#c9873a"></path>'
          '<path d="M -30 2 Q -29 -8 -21 -9 L 31 -1 Q 32 4 28 6 Z" fill="#f2b632"></path></g>')
        b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 374 678, 370 674, 366 670 Z" fill="#9a8f8c"></path>')
    b('</g>')
    # chest fluff rising over the bottom of her face, so the head sits down in the feathers
    return "".join(B)
a(f'<g transform="translate({FX} {FY}) scale({-S} {S}) translate(-276 -905)">' + bird() + '</g>')

# front row of potatoes, in front of her lower body
for (dx, dy, rx, ry, rot, sd) in [(-126, 6, 60, 42, 6, 5), (-36, 12, 54, 38, -10, 6)]:
    a(potato(BX+dx, RIM+dy, rx, ry, rot, sd))

# front of the bowl: cream, with a terracotta band
a(f'<path d="M {BX-BRX} {RIM} C {BX-BRX+10} {RIM+70}, {BX-150} {BASE-6}, {BX-110} {BASE} L {BX+110} {BASE} C {BX+150} {BASE-6}, {BX+BRX-10} {RIM+70}, {BX+BRX} {RIM} A {BRX} {BRY} 0 0 1 {BX-BRX} {RIM} Z" fill="#f4f1ea"></path>')
a(f'<defs><clipPath id="bowlFront"><path d="M {BX-BRX} {RIM} C {BX-BRX+10} {RIM+70}, {BX-150} {BASE-6}, {BX-110} {BASE} L {BX+110} {BASE} C {BX+150} {BASE-6}, {BX+BRX-10} {RIM+70}, {BX+BRX} {RIM} A {BRX} {BRY} 0 0 1 {BX-BRX} {RIM} Z"></path></clipPath></defs>')
a(f'<g clip-path="url(#bowlFront)"><path d="M {BX-BRX-10} {RIM+52} Q {BX} {RIM+86} {BX+BRX+10} {RIM+52} L {BX+BRX+10} {RIM+70} Q {BX} {RIM+104} {BX-BRX-10} {RIM+70} Z" fill="#c9673f"></path>'
  f'<path d="M {BX+80} {RIM} L {BX+BRX+10} {RIM} L {BX+BRX+10} {BASE+10} L {BX+130} {BASE+10} C {BX+200} {RIM+70}, {BX+150} {RIM+30}, {BX+80} {RIM} Z" fill="#000000" opacity="0.05"></path></g>')
a(f'<path d="M {BX-BRX} {RIM} A {BRX} {BRY} 0 0 0 {BX+BRX} {RIM}" stroke="#fbfaf6" stroke-width="7" fill="none"></path>')     # rim lip
a(f'<rect x="{BX-104}" y="{BASE-4}" width="208" height="10" rx="5" fill="#e6dfd2"></rect>')                                 # foot ring

# ---------- the girl, at the left, reaching into the bowl and freezing: double take ----------
k = E('K', 1.3)
H, R = 731 * k, 49 * k
GX, FLOOR = E('GX', 196), E('FLOOR', 1190)
o = {'top': '#4f6b5c', 'topd': '#435c4f'}     # matched: sage top, navy jeans, tan belt, shoes and hair clip
svg, (hx, hy, ys, s) = LN['person']('girl', H, R, o)
# drop her hanging arm: she reaches into the bowl instead
hang = LN['arm'](-2*s, ys+18*s, H, s, o['topd'], 26*s)
svg = svg.replace(hang, '')
# double take: brows raised high, eye wide, small "o" mouth
svg = svg.replace('<path d="M 462 284 Q 472 278 484 283"', '<path d="M 460 276 Q 472 266 485 274"')
svg = svg.replace('<circle cx="474" cy="302" r="4.5"', '<circle cx="474" cy="302" r="5.6"').replace('<circle cx="475" cy="304" r="2.2"', '<circle cx="475" cy="303" r="2.8"')
svg = svg.replace('<path d="M 468 298 Q 474 295 480 298"', '<path d="M 467 295 Q 474 291 481 295"')
svg = svg.replace('<path d="M 474 331 Q 481 337 489 330" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"/>',
                  '<ellipse cx="480" cy="330" rx="3.6" ry="4.6" fill="#a84d45"/>')
# head turned a touch down toward the bowl
svg = svg.replace(f'<g transform="translate({hx:.1f} {hy:.1f}) scale(', f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({E("GT", 6)}) scale(')
a(f'<g transform="translate({GX} {FLOOR})">{svg}</g>')
# her near arm: from the shoulder down and out over the bowl, hand open, frozen just above the bird
shx, shy = GX - 2*s, FLOOR + ys + 18*s
ELX, ELY = E('ELX', 276), E('ELY', 550)
HX_, HY_ = E('HX', 412), E('HY', 456)
a(f'<path d="M {shx:.1f} {shy:.1f} L {ELX} {ELY} L {HX_} {HY_}" stroke="#435c4f" stroke-width="{26*s:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
# her hand, seen from the back with the thumb on top, fingers reaching for the bowl (the hand from "Pure dinosaur",
# turned to point right and scaled to her)
HAND = ('<path d="M 4 -20 C -16 -28, -34 -38, -50 -46" stroke="#f1c7a5" stroke-width="15" fill="none" stroke-linecap="round"></path>'
        '<path d="M -50 -13 L -116 -15 M -52 -2 L -124 -1 M -52 9 L -118 12 M -50 19 L -104 23" stroke="#f1c7a5" stroke-width="11.5" fill="none" stroke-linecap="round"></path>'
        '<path d="M 14 -24 C -10 -26, -34 -22, -56 -19 C -60 -6, -60 10, -54 25 C -30 30, -8 30, 14 26 Z" fill="#f1c7a5"></path>'
        '<path d="M -2 -16 C -14 -20, -24 -26, -32 -32" stroke="#e2ae8c" stroke-width="3" fill="none" stroke-linecap="round"></path>'
        '<path d="M -60 -13 L -70 -13.5 M -62 -2 L -72 -2 M -61 9 L -71 9.5 M -58 19 L -66 20" stroke="#e2ae8c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>')
ang = math.degrees(math.atan2(HY_-ELY, HX_-ELX))
a(f'<g transform="translate({HX_} {HY_}) rotate({ang+E("HA", 45):.1f}) scale(-{E("HS", 0.62)} {E("HS", 0.62)})">' + HAND + '</g>')
# the "?" of the double take, above her head
QX, QY = GX + hx + 30, FLOOR + hy - R - 30
a(f'<text x="{QX:.0f}" y="{QY:.0f}" font-family="\'Space Grotesk\', sans-serif" font-weight="700" font-size="64" fill="#262b40" transform="rotate(10 {QX:.0f} {QY:.0f})">?</text>')

open(os.path.join(D, 'inner.svg'), 'w').write("\n".join(P))
print("ok", "head", round(GX+hx), round(FLOOR+hy), "shoulder", round(shx), round(shy))
