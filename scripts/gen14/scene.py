# Tiny bird #14 draft: "Crumb detective". A floor-level view under the kitchen table.
# The camera sits low (about 33 cm up, near her eye level), so the tabletop's underside fills the top of the
# frame, the table legs, the man's legs (left) and the girl's legs (right, far side) stand on the floor, and the
# kitchen's counter base and sliding door show far behind. Depth d scales everything: d = 1 is 11.5 px per cm.
import math, os, random
E = lambda k, v: type(v)(os.environ.get(k, v))
D = os.path.dirname(os.path.abspath(__file__))
P = []; a = P.append

H = E('H', 222)            # horizon (camera height on screen)
CAM = E('CAM', 60.0)       # camera height above the floor, cm
U = E('U', 10.0)           # px per cm at d = 1
def fy(d): return H + CAM * U / d                 # floor line at depth d
def hy(h, d): return H - (h - CAM) * U / d        # height h (cm) at depth d
def sx(xw, d): return 540 + (xw - 540) / d        # world x (screen px at d = 1) to screen x

# ---------------- the room far behind (d = 4.2) ----------------
DW = 4.5
FW = fy(DW)
a('<rect x="0" y="0" width="1080" height="1080" fill="#b9c8d6"></rect>')
# wall clock (lunchtime, ten past twelve) high on the left wall
CKX, CKY, CKR = E('CKX', 170), hy(185, DW), 17 * U / DW
a(f'<circle cx="{CKX}" cy="{CKY:.1f}" r="{CKR:.1f}" fill="#c9673f"></circle><circle cx="{CKX}" cy="{CKY:.1f}" r="{CKR*0.8:.1f}" fill="#f4f1ea"></circle>')
a(f'<path d="M {CKX} {CKY:.1f} L {CKX} {CKY-CKR*0.6:.1f}" stroke="#262b40" stroke-width="3" stroke-linecap="round"></path>')
a(f'<path d="M {CKX} {CKY:.1f} L {CKX+CKR*0.45:.1f} {CKY-CKR*0.2:.1f}" stroke="#262b40" stroke-width="3" stroke-linecap="round"></path>')
# sliding glass door to the backyard, seen low: lawn, picket fence, tree trunks and leaves
DX0 = E('DX0', 470)
glass_top = hy(200, DW)
a(f'<rect x="{DX0}" y="{glass_top:.1f}" width="{1080-DX0}" height="{FW-glass_top:.1f}" fill="#f4f1ea"></rect>')
GX0, GX1 = DX0 + 16, 1080
a(f'<clipPath id="glass"><rect x="{GX0}" y="{glass_top:.1f}" width="{GX1-GX0}" height="{FW-10-glass_top:.1f}"></rect></clipPath>')
g = ['<g clip-path="url(#glass)">']
g.append(f'<rect x="{GX0}" y="0" width="{GX1-GX0}" height="1080" fill="#8fc7ee"></rect>')
for (tx, tw) in [(560, 26), (760, 30), (980, 24)]:
    g.append(f'<rect x="{tx}" y="200" width="{tw}" height="420" fill="#6b5240"></rect>')
for (cx, cy, r, c) in [(520, 300, 110, '#6f9a6a'), (650, 330, 120, '#5e8a5a'), (800, 290, 130, '#7fae74'), (960, 320, 125, '#6f9a6a'), (1080, 300, 110, '#5e8a5a')]:
    g.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"></circle>')
FEN = hy(100, 9)  # picket fence top, far out in the yard
g.append(f'<rect x="{GX0}" y="{FEN+22:.1f}" width="{GX1-GX0}" height="14" fill="#d8cfc0"></rect>')
for px in range(GX0 + 6, GX1, 36):
    g.append(f'<path d="M {px} {FEN+6:.1f} L {px+8} {FEN:.1f} L {px+16} {FEN+6:.1f} L {px+16} {fy(9):.1f} L {px} {fy(9):.1f} Z" fill="#e6dfd2"></path>')
g.append(f'<rect x="{GX0}" y="{fy(9)-4:.1f}" width="{GX1-GX0}" height="{FW-fy(9)+4:.1f}" fill="#8db86e"></rect>')
g.append('</g>')
a("".join(g))
a(f'<rect x="{DX0}" y="{FW-12:.1f}" width="{1080-DX0}" height="12" fill="#e6dfd2"></rect>')   # door sill
STX = E('STX', 800)
a(f'<rect x="{STX}" y="{glass_top:.1f}" width="20" height="{FW-12-glass_top:.1f}" fill="#f4f1ea"></rect><rect x="{STX+20}" y="{glass_top:.1f}" width="6" height="{FW-12-glass_top:.1f}" fill="#e6dfd2"></rect>')
# the kitchen counter's base cabinets on the left, with the worktop just under the table's end
CX1 = DX0 - 30
ct = hy(90, DW)
a(f'<rect x="0" y="{ct:.1f}" width="{CX1}" height="{FW-ct:.1f}" fill="#f4f1ea"></rect>')
a(f'<rect x="0" y="{ct-4:.1f}" width="{CX1+6}" height="{16*U/DW*0.4:.1f}" fill="#6b7fa8"></rect>')
for (x0, x1) in [(10, 140), (150, 290), (300, CX1 - 10)]:
    a(f'<rect x="{x0}" y="{ct+14:.1f}" width="{x1-x0}" height="{FW-ct-46:.1f}" rx="3" fill="#ebe5da"></rect>')
    a(f'<rect x="{(x0+x1)/2-14:.1f}" y="{ct+24:.1f}" width="28" height="5" rx="2.5" fill="#a7abb3"></rect>')
a(f'<rect x="0" y="{FW-26:.1f}" width="{CX1}" height="26" fill="#d8cfc0"></rect>')
# a bread box on the worktop (crumbs start somewhere)
BBX = E('BBX', 40)
a(f'<path d="M {BBX} {ct-4:.1f} L {BBX} {ct-44:.1f} C {BBX} {ct-70:.1f}, {BBX+90} {ct-70:.1f}, {BBX+110} {ct-44:.1f} L {BBX+110} {ct-4:.1f} Z" fill="#c4935f"></path>')
a(f'<rect x="{BBX+38}" y="{ct-30:.1f}" width="34" height="6" rx="3" fill="#8a5f3e"></rect>')
# skirting along the visible wall
a(f'<rect x="{CX1}" y="{FW-26:.1f}" width="{DX0-CX1}" height="26" fill="#e6dfd2"></rect>')

# ---------------- the floor ----------------
a(f'<rect x="0" y="{FW:.1f}" width="1080" height="{1080-FW:.1f}" fill="#b08a66"></rect>')
for d in (3.0, 2.0):
    a(f'<rect x="0" y="{fy(d):.1f}" width="1080" height="3" fill="#a37e5c"></rect>')
a(f'<rect x="0" y="{fy(1.4):.1f}" width="560" height="3" fill="#a37e5c"></rect>')

# ---------------- table geometry ----------------
DN, DF = E('DN', 0.68), E('DF', 1.6)     # near and far edges of the tabletop
XL = E('XL', -900)                          # left end of the table, world x (screen px at d = 1)
under = hy(72, DN)
far = hy(72, DF)
LEG = 7 * U                                # leg is 7 cm square
def leg(xw, d, col):
    x = sx(xw, d); w = LEG / d
    a(f'<rect x="{x:.1f}" y="{hy(72, d)-2:.1f}" width="{w:.1f}" height="{fy(d)-hy(72, d)+2:.1f}" fill="{col}"></rect>')

# sunlight from the sliding door: long, pale patches slanting across the floor toward the camera
SUNO = E('SUNO', 0.2)
for (x0, x1, b0, b1) in [(560, 650, 20, 230), (690, 770, 300, 470)]:
    a(f'<path d="M {x0} {FW+1:.1f} L {x1} {FW+1:.1f} L {b1} 1080 L {b0} 1080 Z" fill="#fff3d6" opacity="{SUNO}"></path>')
FLOOR_IDX = len(P)   # crumbs behind her go here, under the legs and chairs
# far legs (behind everything else under the table)
leg(E('FLX', 0), DF - 0.1, '#7a5236')

# ---------------- the girl, on the far side, facing left; only her lap and legs show under the table ----------------
GD = E('GD', 1.65)
GS = U / GD                                 # px per cm at her depth
GF = fy(GD)
GHIP = E('GHIP', 990)                       # her hip, screen x
seat = hy(46, GD)
# chair: back post and legs, behind her
a(f'<rect x="{GHIP+16*GS:.1f}" y="{far-10:.1f}" width="{3*GS:.1f}" height="{GF-far+10:.1f}" fill="#6b5240"></rect>')
a(f'<rect x="{GHIP-32*GS:.1f}" y="{seat+3*GS:.1f}" width="{2.8*GS:.1f}" height="{GF-seat-3*GS:.1f}" fill="#5b4636"></rect>')
a(f'<rect x="{GHIP+12*GS:.1f}" y="{seat+3*GS:.1f}" width="{2.8*GS:.1f}" height="{GF-seat-3*GS:.1f}" fill="#5b4636"></rect>')
a(f'<rect x="{GHIP-34*GS:.1f}" y="{seat:.1f}" width="{50*GS:.1f}" height="{3.6*GS:.1f}" rx="3" fill="#6b5240"></rect>')
# her top (cream knit) and tan belt, from the seat up to the table edge
TW = 18 * GS
a(f'<path d="M {GHIP-4*GS:.1f} {far:.1f} L {GHIP+TW:.1f} {far:.1f} L {GHIP+TW:.1f} {seat-4*GS:.1f} L {GHIP-6*GS:.1f} {seat-4*GS:.1f} Z" fill="#efe9de"></path>')
a(f'<rect x="{GHIP-6*GS:.1f}" y="{seat-9*GS:.1f}" width="{TW+6*GS:.1f}" height="{4*GS:.1f}" fill="#c9a45c"></rect>')
# thigh, knee, shin, ankle sock and tan shoe (far leg first, darker)
KN = GHIP - 44 * GS
for (dx, pant, shoe) in [(10, '#5d6f96', '#b39250'), (0, '#6b7fa8', '#c9a45c')]:
    k = KN + dx
    a(f'<path d="M {GHIP+8*GS+dx:.1f} {seat-14*GS:.1f} L {k+4*GS:.1f} {seat-14*GS:.1f} C {k-2*GS:.1f} {seat-14*GS:.1f}, {k-4*GS:.1f} {seat-6*GS:.1f}, {k-4*GS:.1f} {seat:.1f} L {GHIP+8*GS+dx:.1f} {seat:.1f} Z" fill="{pant}"></path>')
    a(f'<path d="M {k-4.4*GS:.1f} {seat-4*GS:.1f} L {k+5.4*GS:.1f} {seat-4*GS:.1f} L {k+5*GS:.1f} {GF-9*GS:.1f} L {k-4*GS:.1f} {GF-9*GS:.1f} Z" fill="{pant}"></path>')
    a(f'<rect x="{k-4*GS:.1f}" y="{GF-9*GS:.1f}" width="{9*GS:.1f}" height="{3*GS:.1f}" fill="#eef1f7"></rect>')
    a(f'<path d="M {k+5*GS:.1f} {GF-6*GS:.1f} L {k-10*GS:.1f} {GF-6*GS:.1f} C {k-19*GS:.1f} {GF-6*GS:.1f}, {k-22*GS:.1f} {GF:.1f}, {k-15*GS:.1f} {GF:.1f} L {k+5*GS:.1f} {GF:.1f} Z" fill="{shoe}"></path>')

# ---------------- the man, at the left end, facing right; his legs come in from the left ----------------
MD = E('MD', 1.4)
MS = U / MD
MF = fy(MD)
MK = E('MK', 250)                           # his knee, screen x
mseat = hy(46, MD)
# chair: front leg under his knee side, seat edge
a(f'<rect x="{MK-54*MS:.1f}" y="{mseat:.1f}" width="{3*MS:.1f}" height="{MF-mseat:.1f}" fill="#5b4636"></rect>')
a(f'<rect x="{MK-56*MS:.1f}" y="{mseat:.1f}" width="{44*MS:.1f}" height="{3.6*MS:.1f}" rx="3" fill="#6b5240"></rect>')
a(f'<rect x="{MK-16*MS:.1f}" y="{mseat+3*MS:.1f}" width="{3*MS:.1f}" height="{MF-mseat-3*MS:.1f}" fill="#5b4636"></rect>')
for (dx, pant, shoe) in [(-12, '#323853', '#22252b'), (0, '#3d4463', '#2b2e35')]:
    k = MK + dx
    a(f'<path d="M -20 {mseat-15*MS:.1f} L {k-4*MS:.1f} {mseat-15*MS:.1f} C {k+3*MS:.1f} {mseat-15*MS:.1f}, {k+6*MS:.1f} {mseat-8*MS:.1f}, {k+6*MS:.1f} {mseat:.1f} L -20 {mseat:.1f} Z" fill="{pant}"></path>')
    a(f'<path d="M {k-5*MS:.1f} {mseat-4*MS:.1f} L {k+6*MS:.1f} {mseat-4*MS:.1f} L {k+5.6*MS:.1f} {MF-9*MS:.1f} L {k-4.4*MS:.1f} {MF-9*MS:.1f} Z" fill="{pant}"></path>')
    a(f'<rect x="{k-4.4*MS:.1f}" y="{MF-9*MS:.1f}" width="{10*MS:.1f}" height="{2.6*MS:.1f}" fill="#8a8f98"></rect>')
    a(f'<path d="M {k-5*MS:.1f} {MF-6.6*MS:.1f} L {k+12*MS:.1f} {MF-6.6*MS:.1f} C {k+23*MS:.1f} {MF-6.6*MS:.1f}, {k+26*MS:.1f} {MF:.1f}, {k+18*MS:.1f} {MF:.1f} L {k-5*MS:.1f} {MF:.1f} Z" fill="{shoe}"></path>')

# ---------------- the tabletop's underside (seen from below) ----------------
xn, xf = sx(XL, DN), sx(XL, DF)
a(f'<path d="M {xn:.1f} {under:.1f} L 1080 {under:.1f} L 1080 {far:.1f} L {xf:.1f} {far:.1f} Z" fill="#a07a56"></path>')
for d in (1.1, 1.45, 1.85):                 # board seams
    y = hy(72, d)
    a(f'<path d="M {sx(XL, d)+3:.1f} {y:.1f} L 1080 {y:.1f}" stroke="#936e4c" stroke-width="2.4"></path>')
# far apron rail, a band just under the far edge
a(f'<path d="M {xf:.1f} {far-1:.1f} L 1080 {far-1:.1f} L 1080 {hy(69, DF):.1f} L {xf+2:.1f} {hy(69, DF):.1f} Z" fill="#8a5f3e"></path>')
# the near edge of the top (its front face), across the top of the frame
a(f'<path d="M {xn-3:.1f} {hy(76, DN):.1f} L 1080 {hy(76, DN):.1f} L 1080 {under:.1f} L {xn-3:.1f} {under:.1f} Z" fill="#9a6a44"></path>')
a(f'<rect x="{xn-3:.1f}" y="-10" width="{1083-xn:.1f}" height="{hy(76, DN)+10:.1f}" fill="#c4935f"></rect>')

# the near-left leg, close to the camera
leg(E('NLX', 90), E('DNL', 1.0), '#8a5f3e')

# ---------------- crumbs ----------------
rnd = random.Random(14)
def crumb(x, y, r, rot=0):
    cols = ['#e8cf9a', '#d9b27a', '#c9a45c']
    pts = []
    n = 6
    for i in range(n):
        t = 2 * math.pi * i / n + rot
        rr = r * (0.7 + 0.5 * rnd.random())
        pts.append((x + rr * math.cos(t), y + rr * 0.8 * math.sin(t)))
    d = 'M ' + ' L '.join(f'{px:.1f} {py:.1f}' for px, py in pts) + ' Z'
    c = rnd.choice(cols)
    s = f'<path d="{d}" fill="{c}"></path>'
    if r > 6:   # a crusty edge on the bigger ones
        s += f'<path d="M {pts[0][0]:.1f} {pts[0][1]:.1f} L {pts[1][0]:.1f} {pts[1][1]:.1f} L {pts[2][0]:.1f} {pts[2][1]:.1f}" stroke="#b07a45" stroke-width="{max(1.6, r*0.28):.1f}" fill="none" stroke-linejoin="round"></path>'
    return s
CR = []
# a little trail from under the man's foot to the girl's shoes (on the floor, at various depths)
crng = random.Random(E('SEED', 21))
for k in range(E('NCR', 26)):   # crumbs scattered all over the floor under the table
    d = 0.9 + 2.0 * crng.random() ** 1.3
    x = 20 + 1040 * crng.random()
    r = 4 + 5 * crng.random()
    CR.append((x, fy(d) - 2, r * 2.8 * (U / 11.5) / d))

# ---------------- the cockatiel: crumb detective ----------------
BD = E('BD', 1.0)
BS = E('BS', 0.5) * 2.6 * (U / 11.5) / BD               # her scale (twice life size, like the man's legs)
BX = E('BX', 290); BY = fy(BD)
LEAN = E('LEAN', 52)                        # tipped well forward: she's about to peck
HR = E('HR', 6)                            # head turned a little further down
CRB = E('CRB', -20)                         # crest swept back a touch against the head turn
LIFT = E('LIFT', 34)
th = math.radians(LEAN)
def R(p, ang, c):
    x0, y0 = p[0] - c[0], p[1] - c[1]; ca, sa = math.cos(ang), math.sin(ang)
    return (c[0] + x0 * ca - y0 * sa, c[1] + x0 * sa + y0 * ca)
EYE = (332, 638)
LR = E('LR', 32)                            # lens radius (bird units)

def face(mag=False):
    """Head in its own frame (centre 310, 645), with the deerstalker. mag=True: only what shows in the lens."""
    o = []; b = o.append
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    if not mag:
        cap = 'M 252 640 C 246 588, 284 566, 314 566 C 346 566, 372 588, 368 636 C 340 620, 284 620, 252 640 Z'
        b(f'<g transform="rotate({E("CAPR", -24)} 310 645)">')
        b(f'<path d="{cap}" fill="#c9a45c"></path><clipPath id="capc"><path d="{cap}"></path></clipPath>')
        b('<g clip-path="url(#capc)" stroke="#a8823e" stroke-width="3" opacity="0.8">')
        for x in range(250, 380, 18): b(f'<path d="M {x} 560 L {x-6} 650"></path>')
        for y in range(578, 650, 18): b(f'<path d="M 240 {y} L 380 {y-4}"></path>')
        b('</g>')
        b('<path d="M 352 620 C 372 616, 398 622, 412 634 C 396 640, 370 640, 350 634 Z" fill="#a8823e"></path>')   # front peak
        b('<path d="M 264 630 C 244 628, 222 638, 212 652 C 230 654, 252 648, 268 642 Z" fill="#a8823e"></path>')   # back peak
        b('<path d="M 300 568 C 292 556, 296 548, 306 552 C 312 544, 324 548, 318 560 Z" fill="#a8823e"></path>')   # flaps tied on top
        b('</g>')
        b(f'<g transform="rotate({CRB} 310 600)">')
        b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
        b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
        b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
        b('</g>')
    b('<path d="M 356 660 C 366 668, 374 678, 378 686 L 372 692 C 366 682, 360 674, 353 668 Z" fill="#6e6460"></path>')   # open mouth
    b('<path d="M 352 668 L 360 666 C 366 676, 372 688, 372 700 C 364 694, 356 684, 350 674 Z" fill="#8a807c"></path>')   # lower beak, dropped open
    b('<path d="M 364 648 C 386 650, 394 668, 378 684 C 372 676, 364 668, 357 662 Z" fill="#9a8f8c"></path>')
    if not mag:   # a few crumbs stuck to her beak: she's been eating the evidence
        for (cx, cy, r, c) in [(380, 664, 3.6, '#e8cf9a'), (372, 652, 2.8, '#d9b27a'), (386, 676, 2.6, '#e8cf9a'), (364, 690, 3.0, '#d9b27a'), (358, 680, 2.2, '#e8cf9a')]:
            b(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"></circle>')
    b('<path d="M 318 622 Q 332 612 346 620" stroke="#c3c6cb" stroke-width="4" fill="none" stroke-linecap="round"></path>')  # raised, curved brow
    b(f'<circle cx="{EYE[0]}" cy="{EYE[1]}" r="6" fill="#2b2e35"></circle><circle cx="{EYE[0]+2}" cy="{EYE[1]-2}" r="1.8" fill="#ffffff"></circle>')
    return "".join(o)

def W(p):   # bird frame (pre-lean) -> screen
    q = R(p, th, (276, 905)); q = (q[0], q[1] - LIFT)
    return (BX + (q[0] - 276) * BS, BY + (q[1] - 905) * BS)
def Winv(P):
    q = ((P[0] - BX) / BS + 276, (P[1] - BY) / BS + 905 + LIFT)
    return R(q, -th, (276, 905))
def body_bottom():
    # lowest points of her leaned body, so the legs come out from under her belly
    best = []
    for (cx, cy, rx, ry) in [(260, 780, 85, 120), (292, 800, 55, 95)]:
        for k in range(360):
            t = math.radians(k)
            p = (cx + rx*math.cos(t), cy + ry*math.sin(t))
            p = R(p, math.radians(-15), (cx, cy))
            q = R(p, th, (276, 905)); best.append((q[1] - LIFT, q[0]))
    best.sort(reverse=True)
    return best[0][1], best[0][0]
BBx, BBy = body_bottom()

# the magnifying glass, held out front over the next crumb (screen coordinates)
tip = W(R((390, 680), math.radians(HR), (310, 645)))     # her beak tip
LRS = E('LRS', 44.0)
LCX, LCY = tip[0] + E('LDX', 14.0), BY - E('LCH', 24.0)
HA = math.radians(E('HA', 18.0)); HLEN = LRS + E('HL', 40.0)
HAND = (LCX - HLEN * math.cos(HA), LCY - HLEN * math.sin(HA))   # end of the handle, in her wing tip
TIP = Winv(HAND)

def bird():
    o = []; b = o.append
    # legs from under her belly to her feet, both on the floor
    for dx in (-22, 14):
        fx = BBx + dx + E('FDX', 6)
        b(f'<path d="M {BBx+dx*0.5:.1f} {BBy-14:.1f} L {fx:.1f} 898" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
        b(f'<ellipse cx="{fx+4:.1f}" cy="902" rx="17" ry="8" fill="#b9a7a0"></ellipse>')
    b(f'<g transform="translate(0 {-LIFT}) rotate({LEAN} 276 905)">')
    b(f'<g transform="rotate({E('TL', 30)} 258 876)">')
    b('<path d="M 232 868 L 140 1030 L 180 1040 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 186 1046 L 220 1048 L 284 880 Z" fill="#9ba0a8"></path>')
    b('</g>')
    b('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
    b('<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>')
    # near wing swung forward, its tip gripping the magnifying glass's handle (as with the Maccabee's hammer)
    tx, ty = TIP
    b(f'<path d="M 222 700 C 262 690, {tx-40:.1f} {ty-40:.1f}, {tx+10:.1f} {ty-4:.1f} C {tx-4:.1f} {ty+26:.1f}, {tx-60:.1f} {ty+40:.1f}, 268 800 C 246 830, 226 860, 214 890 C 184 830, 180 750, 222 700 Z" fill="#6e737c"></path>')
    b(f'<path d="M 236 724 C 266 716, {tx-60:.1f} {ty-28:.1f}, {tx-34:.1f} {ty-8:.1f} C {tx-60:.1f} {ty+2:.1f}, 270 762, 234 748 Z" fill="#f1f1ee"></path>')
    b(f'<g transform="rotate({HR} 310 645)">' + face() + '</g>')
    b('</g>')
    return "".join(o)

near = [c for c in CR if c[1] > BY]
farc = [c for c in CR if c[1] <= BY]
skip = lambda c: (c[0] > 540 and c[1] > 830) or (abs(c[0] - LCX) < LRS + 14 and abs(c[1] - BY) < 40)
P.insert(FLOOR_IDX, "".join(crumb(*c) for c in farc if not skip(c)))
# fine dust from the crumbs she has already eaten, around her feet and under her beak
drng = random.Random(E('DSEED', 5))
dust = []
for k in range(E('NDUST', 70)):
    x = E('DX0', 360.0) + E('DW', 330.0) * drng.random()
    y = BY - 22 + 44 * drng.random() ** 0.9
    r = 1.2 + 2.0 * drng.random() ** 2
    c = drng.choice(['#e8cf9a', '#d9b27a', '#c9a45c'])
    dust.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{c}"></circle>')
DUST = "".join(dust)
a(f'<g transform="translate({BX} {BY:.1f}) scale({BS:.3f}) translate(-276 -905)">' + bird() + '</g>')
a(DUST)
for c in near:
    if not skip(c): a(crumb(*c))
# the next crumb, under the glass: small on the floor, big through the lens
rnd.seed(7); clue = crumb(0, 0, 9)
a(f'<g transform="translate({LCX:.1f} {BY-3:.1f})">{clue}</g>')
a(f'<path d="M {HAND[0]:.1f} {HAND[1]:.1f} L {LCX-LRS*math.cos(HA):.1f} {LCY-LRS*math.sin(HA):.1f}" stroke="#6b5240" stroke-width="12" stroke-linecap="round"></path>')
a(f'<clipPath id="lensc"><circle cx="{LCX:.1f}" cy="{LCY:.1f}" r="{LRS}"></circle></clipPath>')
a(f'<g clip-path="url(#lensc)"><rect x="{LCX-LRS:.1f}" y="{LCY-LRS:.1f}" width="{2*LRS}" height="{2*LRS}" fill="#b08a66"></rect>'
  f'<rect x="{LCX-LRS:.1f}" y="{fy(1.4)+(LCY-fy(1.4))*0:.1f}" width="0" height="0"></rect>'
  f'<g transform="translate({LCX:.1f} {LCY+4:.1f}) scale({E('MAG', 4.2)})">{clue}</g>'
  f'<circle cx="{LCX:.1f}" cy="{LCY:.1f}" r="{LRS}" fill="#dfeaf3" opacity="0.25"></circle>'
  f'<path d="M {LCX-LRS*0.55:.1f} {LCY-LRS*0.35:.1f} A {LRS*0.7:.1f} {LRS*0.7:.1f} 0 0 1 {LCX-LRS*0.1:.1f} {LCY-LRS*0.66:.1f}" stroke="#ffffff" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.85"></path></g>')
a(f'<circle cx="{LCX:.1f}" cy="{LCY:.1f}" r="{LRS}" fill="none" stroke="#3d4463" stroke-width="8"></circle>')
print('bird', round(BX), round(BY), 'beak tip', round(tip[0]), round(tip[1]), 'belly', round(BBx), round(BBy), 'tip', [round(v) for v in TIP])

open(os.path.join(D, 'inner.svg'), 'w').write("\n".join(P))
print('ok')
