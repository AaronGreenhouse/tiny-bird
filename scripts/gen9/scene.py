# Tiny bird #9: Fluff storm. Girl's room, sunny day.
# The bird, puffed into a ball on the cage's play top, mid-sneeze after a big shake,
# with a cloud of molted down drifting all around her.
import math, os, random
E = lambda k, d: float(os.environ.get(k, d))
FX, FY, S = E('FX', 422), E('FY', 420), E('S', 0.8)      # bird's feet and scale
HR, HXo, HYo = E('HR', 16), E('HXo', 14), E('HYo', 2)    # sneeze: head jerk
P = []; a = P.append

a('<defs><clipPath id="gWin"><rect x="196" y="86" width="668" height="458"></rect></clipPath></defs>')
# floor, skirting, sun patch, rug
a('<rect x="0" y="990" width="1080" height="90" fill="#b08a66"></rect>')
a('<rect x="0" y="984" width="1080" height="8" fill="#e6dfd2"></rect>')
a('<path d="M 560 992 L 980 992 L 1080 1080 L 700 1080 Z" fill="#fff3d6" opacity="0.35"></path>')
a('<ellipse cx="400" cy="1004" rx="250" ry="22" fill="#8c6b8f"></ellipse>')
a('<ellipse cx="400" cy="1004" rx="210" ry="15" fill="#a383a6"></ellipse>')
# big window with trees, sun top right
a('<rect x="180" y="70" width="700" height="490" rx="8" fill="#f4f1ea"></rect>')
a('<g clip-path="url(#gWin)">')
a('<rect x="196" y="86" width="668" height="458" fill="#8fc7ee"></rect>')
a('<circle cx="250" cy="150" r="28" fill="#fff3c4"></circle>')
a('<ellipse cx="790" cy="150" rx="40" ry="13" fill="#ffffff" opacity="0.85"></ellipse><ellipse cx="812" cy="140" rx="22" ry="12" fill="#ffffff" opacity="0.85"></ellipse>')
for (x, w) in [(260, 16), (420, 18), (600, 16), (770, 18)]:
    a(f'<rect x="{x-w//2}" y="300" width="{w}" height="250" fill="#6b5240"></rect>')
for (x, y, r, c) in [(230, 300, 80, "#5e8a5a"), (330, 250, 90, "#6f9a6a"), (450, 290, 96, "#5e8a5a"), (560, 240, 84, "#6f9a6a"), (680, 280, 100, "#5e8a5a"), (800, 250, 86, "#6f9a6a"), (870, 320, 80, "#5e8a5a"),
                     (260, 410, 90, "#6f9a6a"), (400, 420, 96, "#7fae74"), (560, 400, 100, "#6f9a6a"), (720, 420, 96, "#7fae74"), (860, 430, 90, "#6f9a6a")]:
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"></circle>')
a('<rect x="196" y="500" width="668" height="44" fill="#5e8a5a"></rect>')
a('</g>')
a('<rect x="524" y="86" width="12" height="458" fill="#f4f1ea"></rect>')
a('<rect x="196" y="86" width="668" height="22" fill="#e6dfd2"></rect>')
a('<rect x="196" y="104" width="668" height="6" rx="3" fill="#c9c0b2"></rect>')
a('<rect x="166" y="46" width="728" height="34" rx="17" fill="#eef1f7"></rect>')
a('<rect x="166" y="72" width="728" height="8" rx="4" fill="#d8d2c6"></rect>')
a('<path d="M 846 110 L 846 170" stroke="#a7abb3" stroke-width="2"></path>')
a('<circle cx="846" cy="178" r="7" fill="none" stroke="#a7abb3" stroke-width="3"></circle>')
a('<rect x="196" y="310" width="668" height="10" fill="#f4f1ea"></rect>')
a('<rect x="166" y="556" width="728" height="16" rx="4" fill="#e6dfd2"></rect>')
# posters
a('<rect x="972" y="250" width="90" height="120" fill="#4f6b5c"></rect><circle cx="1017" cy="300" r="24" fill="#f2b632"></circle><path d="M 980 360 L 1010 322 L 1030 344 L 1044 330 L 1056 360 Z" fill="#3a5546"></path>')
a('<rect x="972" y="400" width="90" height="70" fill="#b5694e"></rect><rect x="984" y="414" width="66" height="8" rx="4" fill="#eef1f7"></rect><rect x="984" y="430" width="44" height="8" rx="4" fill="#eef1f7"></rect>')

# the cage, floor-standing, in front of the window, with a play top
cx0, cy0, cw, ch = 280, 500, 280, 420
a(f'<rect x="{cx0+14}" y="{cy0+ch+20}" width="16" height="{985-(cy0+ch+20)}" fill="#2b2e35"></rect>')
a(f'<rect x="{cx0+cw-30}" y="{cy0+ch+20}" width="16" height="{985-(cy0+ch+20)}" fill="#2b2e35"></rect>')
a(f'<rect x="{cx0-8}" y="{cy0+ch}" width="{cw+16}" height="30" rx="6" fill="#4a5275"></rect>')
a(f'<rect x="{cx0}" y="{cy0}" width="{cw}" height="{ch}" fill="#ffffff" opacity="0.18"></rect>')
for (x1, x2, y) in [(cx0+10, cx0+160, cy0+120), (cx0+110, cx0+cw-10, cy0+230), (cx0+10, cx0+180, cy0+330)]:
    a(f'<rect x="{x1}" y="{y}" width="{x2-x1}" height="10" rx="5" fill="#a8693f"></rect>')
a(f'<path d="M {cx0+cw-62} {cy0+ch-56} L {cx0+cw-14} {cy0+ch-56} L {cx0+cw-20} {cy0+ch-30} L {cx0+cw-56} {cy0+ch-30} Z" fill="#c9673f"></path>')
a(f'<path d="M {cx0+14} {cy0+ch-56} L {cx0+62} {cy0+ch-56} L {cx0+56} {cy0+ch-30} L {cx0+20} {cy0+ch-30} Z" fill="#6b7fa8"></path>')
a(f'<path d="M {cx0+200} {cy0+12} L {cx0+200} {cy0+50}" stroke="#4a5275" stroke-width="2"></path>')
a(f'<circle cx="{cx0+200}" cy="{cy0+78}" r="26" stroke="#f2b632" stroke-width="5" fill="none"></circle>')
a(f'<path d="M {cx0+190} {cy0+112} C {cx0+190} {cy0+96}, {cx0+210} {cy0+96}, {cx0+210} {cy0+112} Z" fill="#f2b632"></path>')
bars = "".join(f'<rect x="{x}" y="{cy0}" width="3" height="{ch}"></rect>' for x in range(cx0, cx0 + cw + 1, 18))
a(f'<g fill="#4a5275">{bars}</g>')
a(f'<rect x="{cx0}" y="{cy0+ch/2-2}" width="{cw}" height="4" fill="#4a5275"></rect>')
# solid top (flat play top)
a(f'<rect x="{cx0-10}" y="{cy0-14}" width="{cw+20}" height="20" rx="6" fill="#6b7fa8"></rect>')
# play-top perch on two posts
px1, px2, py = cx0+40, cx0+cw-40, FY
a(f'<rect x="{px1+6}" y="{py}" width="10" height="{cy0-14-py}" fill="#8a5f3e"></rect>')
a(f'<rect x="{px2-16}" y="{py}" width="10" height="{cy0-14-py}" fill="#8a5f3e"></rect>')
a(f'<rect x="{px1}" y="{py-4}" width="{px2-px1}" height="13" rx="6.5" fill="#a8693f"></rect>')

# ---------- fluff ----------
random.seed(9)
FL = ["#f4f4f2", "#f4f4f2", "#ecece8", "#d4d6d9", "#c3c6cb", "#a7abb3", "#8a8f98"]
QUILL = {"#f4f4f2": "#c3c6cb", "#ecece8": "#c3c6cb", "#d4d6d9": "#a7abb3", "#c3c6cb": "#8a8f98", "#a7abb3": "#7b8089", "#8a8f98": "#6e737c"}
def wisp(x, y, s, col, rot):
    # a tiny feather: a soft vane with a split, a thin quill and a fluffy base
    L = 30 * s; W = 7.5 * s
    c = random.uniform(-0.25, 0.25) * L          # a slight curl
    q = QUILL.get(col, "#a7abb3")
    o = f'<g transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(rot):.0f})">'
    o += (f'<path d="M {0.12*L:.1f} 0 C {0.3*L:.1f} {-W:.1f}, {0.75*L:.1f} {-W+c*0.3:.1f}, {L:.1f} {c*0.2:.1f} '
          f'C {0.85*L:.1f} {0.7*W+c*0.2:.1f}, {0.7*L:.1f} {0.8*W:.1f}, {0.6*L:.1f} {0.9*W:.1f} '
          f'L {0.5*L:.1f} {0.45*W:.1f} C {0.45*L:.1f} {0.9*W:.1f}, {0.25*L:.1f} {0.9*W:.1f}, {0.12*L:.1f} 0 Z" fill="{col}"></path>')
    o += f'<path d="M 0 0 Q {0.5*L:.1f} {c*0.15:.1f} {0.92*L:.1f} {c*0.18:.1f}" stroke="{q}" stroke-width="{1.4*s:.1f}" fill="none" stroke-linecap="round"></path>'
    o += (f'<path d="M {0.14*L:.1f} 0 q {-0.08*L:.1f} {-0.22*L:.1f} {-0.2*L:.1f} {-0.26*L:.1f} M {0.14*L:.1f} 0 q {-0.12*L:.1f} {0.04*L:.1f} {-0.24*L:.1f} {0.16*L:.1f} '
          f'M {0.2*L:.1f} 0 q {-0.02*L:.1f} {0.2*L:.1f} {-0.12*L:.1f} {0.3*L:.1f}" stroke="{col}" stroke-width="{1.8*s:.1f}" fill="none" stroke-linecap="round"></path>')
    return o + '</g>'

BX, BY = FX - 10, FY - 150        # centre of the storm (her body)
def ok(x, y):
    if x > 560 and y > 760: return False            # caption
    if 540 < x < 860 and 120 < y < 330: return False  # sneeze burst
    if x < 20 or x > 1060 or y < 90: return False
    return True
storm = []
tries = 0
while len(storm) < 62 and tries < 5000:
    tries += 1
    ang = random.uniform(0, 2 * math.pi); r = random.uniform(160, 340)
    x, y = BX + r * math.cos(ang) * 1.15, BY + r * math.sin(ang) * 0.95
    if not ok(x, y): continue
    if any((x - u) ** 2 + (y - v) ** 2 < 56 ** 2 for u, v, _ in storm): continue
    storm.append((x, y, random.uniform(0.8, 1.15) * (1.1 if r < 240 else 0.9)))
# drifting down below her, sparser
drift = []
tries = 0
while len(drift) < 12 and tries < 5000:
    tries += 1
    x, y = random.uniform(110, 720), random.uniform(600, 940)
    if not ok(x, y): continue
    if any((x - u) ** 2 + (y - v) ** 2 < 80 ** 2 for u, v, _ in drift): continue
    drift.append((x, y, random.uniform(0.75, 1.0)))
for (x, y, s) in storm + drift:
    a(wisp(x, y, s, random.choice(FL), random.uniform(0, 6.3)))
# settled fluff: on the cage top, the tray and the floor
for (x, y, s) in [(300, 936, 1.0), (420, 934, 0.9), (540, 938, 1.0),
                  (200, 1002, 1.1), (340, 1012, 1.0), (570, 1004, 1.1), (660, 1034, 1.0), (130, 1042, 1.0), (470, 1046, 1.05)]:
    a(wisp(x, y, s, random.choice(FL[:5]), random.choice([0.2, 3.0, -0.3, 3.4])))

# ---------- the bird: puffed into a ball, mid-sneeze ----------
B = []; b = B.append
# tail
b('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
b('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
def ruff(cx, cy, rx, ry, col, r, n, a0=0, a1=360, k=0.92):
    o = []
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * (i + 0.5) / n)
        o.append(f'<circle cx="{cx + rx*k*math.cos(t):.1f}" cy="{cy + ry*k*math.sin(t):.1f}" r="{r}" fill="{col}"></circle>')
    return "".join(o)
# body: puffed up but still oval, like a football, tilted like the reference
def ruffr(cx, cy, rx, ry, rot, col, r, n, a0=0, a1=360, k=0.93):
    o = []; ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * (i + 0.5) / n)
        ex, ey = rx * k * math.cos(t), ry * k * math.sin(t)
        o.append(f'<circle cx="{cx + ex*ca - ey*sa:.1f}" cy="{cy + ex*sa + ey*ca:.1f}" r="{r}" fill="{col}"></circle>')
    return "".join(o)
def poke(cx, cy, rx, ry, rot, col, angs, k=0.82, sz=(1.5, 1.9)):
    ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    o = []
    for t0 in angs:
        t = math.radians(t0 + random.uniform(-4, 4))
        ex, ey = rx * k * math.cos(t), ry * k * math.sin(t)
        px, py = cx + ex*ca - ey*sa, cy + ex*sa + ey*ca
        nx, ny = math.cos(t) / rx, math.sin(t) / ry          # outward normal
        nx, ny = nx*ca - ny*sa, nx*sa + ny*ca
        o.append(wisp(px, py, random.uniform(*sz), col, math.atan2(ny, nx) + random.uniform(-0.35, 0.35)))
    return "".join(o)
random.seed(21)
BODY = os.environ.get('BODY', 'A')
REFWING = ('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>'
           '<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
if BODY == 'A':
    # her normal shape, a little fuller, with a few stray molting feathers sticking out
    b(poke(262, 782, 96, 128, -15, "#8a8f98", [150, 200, 238, 20], 0.86, (1.4, 1.7)))
    b(poke(294, 802, 62, 100, -15, "#a7abb3", [-20, 30], 0.86, (1.2, 1.4)))
    b('<ellipse cx="262" cy="782" rx="96" ry="128" fill="#8a8f98" transform="rotate(-15 262 782)"></ellipse>')
    b('<ellipse cx="294" cy="802" rx="62" ry="100" fill="#a7abb3" transform="rotate(-15 294 802)"></ellipse>')
    b(REFWING)
    b(wisp(180, 870, 1.3, "#6e737c", 2.2))
elif BODY == 'P':
    # pear: slim at the shoulders, puffed out wide at the bottom, feathers sticking out low down
    PB = 'M 262 650 C 330 650, 378 740, 392 830 C 404 906, 340 934, 266 934 C 186 934, 122 906, 132 830 C 142 742, 196 650, 262 650 Z'
    b(poke(262, 830, 132, 104, 0, "#8a8f98", [110, 140, 165, 190, 30, 60, 85], 0.9, (1.4, 1.8)))
    b(f'<path d="{PB}" fill="#8a8f98"></path>')
    b('<path d="M 300 680 C 350 700, 384 790, 386 850 C 388 900, 350 924, 310 922 C 280 880, 276 760, 300 680 Z" fill="#a7abb3"></path>')
    b(poke(330, 830, 60, 90, 0, "#a7abb3", [-10, 20, 50], 0.95, (1.2, 1.5)))
    b('<path d="M 214 690 C 150 740, 140 860, 190 916 C 236 896, 266 812, 260 720 Z" fill="#6e737c"></path>')
    b('<path d="M 190 770 C 180 806, 188 846, 200 868 C 216 838, 222 800, 216 770 Z" fill="#f1f1ee"></path>')
elif BODY == 'L':
    # her normal outline, fuller, with rows of lifted feathers layered over the body like shingles
    b('<ellipse cx="262" cy="786" rx="104" ry="136" fill="#8a8f98" transform="rotate(-15 262 786)"></ellipse>')
    b('<ellipse cx="296" cy="806" rx="68" ry="108" fill="#a7abb3" transform="rotate(-15 296 806)"></ellipse>')
    rows = [(700, [262, 300, 336]), (750, [250, 290, 330, 366]), (800, [250, 290, 330, 370]), (850, [260, 300, 340, 374]), (896, [280, 320, 356])]
    for y, xs in rows:
        for x in xs:
            col = "#a7abb3" if x > 285 else "#8a8f98"
            b(wisp(x - 4, y - 14, 1.25, "#9ea2aa" if col == "#a7abb3" else "#7d828b", math.radians(100)))
            b(wisp(x, y - 18, 1.15, col, math.radians(98)))
    b(poke(262, 786, 104, 136, -15, "#8a8f98", [130, 165, 200, 236], 1.0, (1.3, 1.6)))
    b('<path d="M 214 680 C 148 730, 140 850, 190 914 C 236 892, 270 806, 262 712 Z" fill="#6e737c"></path>')
    b('<path d="M 190 766 C 178 806, 186 848, 200 872 C 218 840, 224 800, 218 766 Z" fill="#f1f1ee"></path>')
else:
    b(poke(262, 782, 108, 148, -15, "#8a8f98", [100, 122, 140, 158, 176, 196, 214, 232, 250, 268, 70, 48, 26, 4, -18]))
    b(poke(298, 806, 70, 118, -15, "#a7abb3", [-40, -12, 14, 40, 66], 0.8, (1.3, 1.6)))
    b('<ellipse cx="262" cy="782" rx="108" ry="148" fill="#8a8f98" transform="rotate(-15 262 782)"></ellipse>')
    b('<ellipse cx="298" cy="806" rx="70" ry="118" fill="#a7abb3" transform="rotate(-15 298 806)"></ellipse>')
    # wing, feathers standing out at the tips
    b('<path d="M 214 680 C 148 730, 140 850, 190 914 C 236 892, 270 806, 262 712 Z" fill="#6e737c"></path>')
    b('<path d="M 160 876 L 146 916 L 178 898 Z M 182 896 L 176 930 L 200 904 Z" fill="#6e737c"></path>')
    b('<path d="M 190 766 C 178 806, 186 848, 200 872 C 218 840, 224 800, 218 766 Z" fill="#f1f1ee"></path>')

# toes gripping the perch (peeking out under the fluff)
b('<ellipse cx="258" cy="906" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
b('<ellipse cx="294" cy="906" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
# head group: jerked forward and down in the sneeze
b(f'<g transform="translate({HXo} {HYo}) rotate({HR} 318 662)">')
b('<path d="M 300 612 C 268 576, 238 546, 212 531 C 248 546, 284 576, 314 610 Z" fill="#c3c6cb"></path>')
b('<path d="M 308 606 C 288 556, 268 516, 242 486 C 270 511, 300 551, 326 604 Z" fill="#ecece8"></path>')
b('<path d="M 320 604 C 308 556, 298 521, 283 496 C 308 521, 326 561, 338 606 Z" fill="#d4d6d9"></path>')
b('<circle cx="318" cy="662" r="64" fill="#f4f4f2"></circle>')
# open beak (sneezing): mouth, lower mandible, upper mandible
b('<path d="M 364 670 L 388 692 L 382 702 L 358 680 Z" fill="#4a2f35"></path>')
b('<path d="M 356 678 C 366 690, 376 698, 386 702 C 378 710, 362 700, 352 686 Z" fill="#8a807c"></path>')
b('<path d="M 372 660 C 394 660, 404 680, 392 694 C 382 686, 372 678, 364 672 Z" fill="#9a8f8c"></path>')
# a bit of fluff stuck on the beak
b('<path d="M 396 676 q 6 -9 13 -10 M 396 676 q 9 -2 14 3 M 396 676 q 4 7 11 10 M 396 676 q -2 -8 1 -14" stroke="#f4f4f2" stroke-width="2.4" fill="none" stroke-linecap="round"></path><circle cx="396" cy="676" r="3.6" fill="#f4f4f2"></circle>')
# eye squeezed shut: a chevron pointing at the beak
b('<path d="M 322 646 L 346 658 L 322 670" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
b('</g>')
MARK = len(P)
GRX, GRY = (106, 138) if BODY == 'A' else (118, 156)
GH = (f'<ellipse cx="262" cy="782" rx="{GRX}" ry="{GRY}" transform="rotate(-15 262 782)"></ellipse>'
      '<circle cx="332" cy="664" r="72"></circle>'
      '<path d="M 316 606 C 304 556, 290 516, 264 486 C 296 516, 326 556, 344 610 Z"></path>')
for dx, rot in [(-30, -7), (30, 7)]:
    a(f'<g transform="translate({FX + dx} {FY}) scale({S}) translate(-276 -905) rotate({rot} 276 905)" fill="#eef1f7" opacity="0.38">' + GH + '</g>')
a(f'<g transform="translate({FX} {FY}) scale({S}) translate(-276 -905)">' + "".join(B) + '</g>')

a(f'<rect x="{cx0-10}" y="{cy0-14}" width="{cw+20}" height="20" rx="6" fill="#6b7fa8"></rect>')
for (x, y, s) in [(300, 482, 1.0), (520, 480, 1.05)]:
    a(wisp(x, y, s, "#f4f4f2", random.choice([0.1, 3.1])))
# shake marks: three nested arcs either side of her body
def W(x, y): return (FX + (x - 276) * S, FY + (y - 905) * S)
sm = []
for (x, y, sg) in [(118, 720, -1), (104, 820, -1), (420, 760, 1), (432, 860, 1)]:
    px, py = W(x, y)
    for k in range(3):
        off = k * 15
        h = 22 + k * 8
        sm.append(f'M {px + sg*off:.0f} {py - h:.0f} q {sg*(16 + k*4)} {h} 0 {2*h}')
a(f'<path d="{" ".join(sm)}" stroke="#3d4463" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.6"></path>')

open(f'/home/claude/gen9/bird_{BODY}.svg', 'w').write("\n".join(P[MARK:]))
# a puff of down blasted out by the sneeze, between beak and burst
bk = W(400, 690)
for (dx, dy, s) in [(34, -6, 0.75), (62, 16, 0.6), (54, -30, 0.55), (88, -10, 0.5)]:
    a(wisp(bk[0] + dx, bk[1] + dy, s, "#f4f4f2", random.uniform(0, 6.3)))

# ACHOO! burst on the window, pointer aimed at her beak
cx, cy = 708, 222
pts = []
for i in range(20):
    t = math.radians(i * 18 - 90)
    rr = 1.0 if i % 2 == 0 else 0.74
    pts.append((cx + 132 * rr * math.cos(t) * random.uniform(0.94, 1.06), cy + 78 * rr * math.sin(t) * random.uniform(0.94, 1.06)))
a('<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + ' Z" fill="#f2b632"></path>')
a(f'<path d="M {cx-118} {cy+6} L {cx-100} {cy+40} L {bk[0]+44:.0f} {bk[1]-10:.0f} Z" fill="#f2b632"></path>')
a(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="46" fill="#262b40" transform="rotate(-6 {cx} {cy})">ACHOO!</text>')

open('/home/claude/gen9/inner.svg', 'w').write("\n".join(P))
print("ok", len(storm), len(drift))
