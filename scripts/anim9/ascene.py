# "Tiny bird. Fluff factory." animated: the still's scene (gen9/scene.py, BODY=A), with every moving part
# driven by a settings dict p (see frames.py). build(p) returns the SVG's inner elements for one frame.
# The feathers use the still's random sequence, so their colours, shapes and resting places match the still.
import math, random
FX, FY, S = 422, 420, 0.8
TS = 6.75                                    # the sneeze
ROOM = open('/home/claude/anim9/room.svg').read()
def W(x, y): return (FX + (x - 276) * S, FY + (y - 905) * S)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def eout(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def lerp(a, b, t): return a + (b - a) * t

FL = ["#f4f4f2", "#f4f4f2", "#ecece8", "#d4d6d9", "#c3c6cb", "#a7abb3", "#8a8f98"]
QUILL = {"#f4f4f2": "#c3c6cb", "#ecece8": "#c3c6cb", "#d4d6d9": "#a7abb3", "#c3c6cb": "#8a8f98", "#a7abb3": "#7b8089", "#8a8f98": "#6e737c"}
def wisp(x, y, s, col, rot, cu, op=1.0):
    # a tiny feather (as in the still), with its curl cu fixed in advance
    L = 30 * s; W_ = 7.5 * s; c = cu * L; q = QUILL.get(col, "#a7abb3")
    o = f'<g transform="translate({x:.1f} {y:.1f}) rotate({math.degrees(rot):.0f})"' + (f' opacity="{op:.2f}"' if op < 1 else '') + '>'
    o += (f'<path d="M {0.12*L:.1f} 0 C {0.3*L:.1f} {-W_:.1f}, {0.75*L:.1f} {-W_+c*0.3:.1f}, {L:.1f} {c*0.2:.1f} '
          f'C {0.85*L:.1f} {0.7*W_+c*0.2:.1f}, {0.7*L:.1f} {0.8*W_:.1f}, {0.6*L:.1f} {0.9*W_:.1f} '
          f'L {0.5*L:.1f} {0.45*W_:.1f} C {0.45*L:.1f} {0.9*W_:.1f}, {0.25*L:.1f} {0.9*W_:.1f}, {0.12*L:.1f} 0 Z" fill="{col}"></path>')
    o += f'<path d="M 0 0 Q {0.5*L:.1f} {c*0.15:.1f} {0.92*L:.1f} {c*0.18:.1f}" stroke="{q}" stroke-width="{1.4*s:.1f}" fill="none" stroke-linecap="round"></path>'
    o += (f'<path d="M {0.14*L:.1f} 0 q {-0.08*L:.1f} {-0.22*L:.1f} {-0.2*L:.1f} {-0.26*L:.1f} M {0.14*L:.1f} 0 q {-0.12*L:.1f} {0.04*L:.1f} {-0.24*L:.1f} {0.16*L:.1f} '
          f'M {0.2*L:.1f} 0 q {-0.02*L:.1f} {0.2*L:.1f} {-0.12*L:.1f} {0.3*L:.1f}" stroke="{col}" stroke-width="{1.8*s:.1f}" fill="none" stroke-linecap="round"></path>')
    return o + '</g>'

# ---------- the still's feathers, same random sequence as gen9/scene.py ----------
random.seed(9)
BX, BY = FX - 10, FY - 150
def ok(x, y):
    if x > 560 and y > 760: return False
    if 540 < x < 860 and 120 < y < 330: return False
    if x < 20 or x > 1060 or y < 90: return False
    return True
storm = []; tries = 0
while len(storm) < 62 and tries < 5000:
    tries += 1
    ang = random.uniform(0, 2 * math.pi); r = random.uniform(160, 340)
    x, y = BX + r * math.cos(ang) * 1.15, BY + r * math.sin(ang) * 0.95
    if not ok(x, y): continue
    if any((x - u) ** 2 + (y - v) ** 2 < 56 ** 2 for u, v, _ in storm): continue
    storm.append((x, y, random.uniform(0.8, 1.15) * (1.1 if r < 240 else 0.9)))
drift = []; tries = 0
while len(drift) < 12 and tries < 5000:
    tries += 1
    x, y = random.uniform(110, 720), random.uniform(600, 940)
    if not ok(x, y): continue
    if any((x - u) ** 2 + (y - v) ** 2 < 80 ** 2 for u, v, _ in drift): continue
    drift.append((x, y, random.uniform(0.75, 1.0)))
AIR = []
for i, (x, y, s) in enumerate(storm + drift):
    col = random.choice(FL); rot = random.uniform(0, 6.3); cu = random.uniform(-0.25, 0.25)
    AIR.append(dict(x=x, y=y, s=s, col=col, rot=rot, cu=cu, low=i >= len(storm)))
SETTLED = []
for (x, y, s) in [(300, 936, 1.0), (420, 934, 0.9), (540, 938, 1.0),
                  (200, 1002, 1.1), (340, 1012, 1.0), (570, 1004, 1.1), (660, 1034, 1.0), (130, 1042, 1.0), (470, 1046, 1.05)]:
    col = random.choice(FL[:5]); rot = random.choice([0.2, 3.0, -0.3, 3.4]); cu = random.uniform(-0.25, 0.25)
    SETTLED.append(dict(x=x, y=y, s=s, col=col, rot=rot, cu=cu))
random.seed(21)
def poke_spec(cx, cy, rx, ry, rot, col, angs, k, sz):
    o = []
    for t0 in angs:
        t = t0 + random.uniform(-4, 4); s = random.uniform(*sz); jr = random.uniform(-0.35, 0.35); cu = random.uniform(-0.25, 0.25)
        o.append((cx, cy, rx, ry, rot, col, t, k, s, jr, cu))
    return o
POKES = poke_spec(262, 782, 96, 128, -15, "#8a8f98", [150, 200, 238, 20], 0.86, (1.4, 1.7)) + \
        poke_spec(294, 802, 62, 100, -15, "#a7abb3", [-20, 30], 0.86, (1.2, 1.4))
WINGCU = random.uniform(-0.25, 0.25)
TOP = []
for (x, y, s) in [(300, 482, 1.0), (520, 480, 1.05)]:
    rot = random.choice([0.1, 3.1]); cu = random.uniform(-0.25, 0.25); TOP.append(dict(x=x, y=y, s=s, col="#f4f4f2", rot=rot, cu=cu))
BK = W(400, 690)
BLAST = []
for (dx, dy, s) in [(34, -6, 0.75), (62, 16, 0.6), (54, -30, 0.55), (88, -10, 0.5)]:
    BLAST.append(dict(x=BK[0] + dx, y=BK[1] + dy, s=s, rot=random.uniform(0, 6.3), cu=random.uniform(-0.25, 0.25)))
cx, cy = 708, 222; BURST = []
for i in range(20):
    t = math.radians(i * 18 - 90); rr = 1.0 if i % 2 == 0 else 0.74
    BURST.append((cx + 132 * rr * math.cos(t) * random.uniform(0.94, 1.06), cy + 78 * rr * math.sin(t) * random.uniform(0.94, 1.06)))

# ---------- motion plan for each feather (its own random stream) ----------
mr = random.Random(99)
HEAD = W(318, 662)
for f in AIR + SETTLED + TOP:
    f['te'] = 2.6 + 1.25 * mr.random()                 # when the shake throws it out
    f['fl'] = 0.45 + 0.2 * mr.random()                 # flight time
    f['ph'] = mr.uniform(0, 6.3); f['sw'] = mr.uniform(5, 10); f['fr'] = mr.uniform(0.35, 0.6)
for f in AIR:
    f['v'] = (26 if f['low'] else 11) + 7 * mr.random()   # drift speed, px/s
    if f['x'] > 540: f['v'] *= 0.6
    dx, dy = f['x'] - HEAD[0], f['y'] - HEAD[1]; d = math.hypot(dx, dy) or 1
    f['kick'] = (dx / d * 46 * math.exp(-d / 170), dy / d * 46 * math.exp(-d / 170))
# the fallers that end up settled land one after another during the drift
for k, f in enumerate(SETTLED):
    f['tl'] = 4.9 + 0.3 * k + 0.12 * mr.random()
for k, f in enumerate(TOP):
    f['tl'] = 4.5 + 0.55 * k

def src_of(f, tx, ty):
    # leaves from her body's edge, in the direction of where it is going
    dx, dy = tx - BX, ty - BY; d = math.hypot(dx, dy) or 1
    return BX + 46 * dx / d, BY + 60 * dy / d

def air_free(f, t):
    # its free drifting path, which passes through the still's position at the sneeze
    sway = f['sw'] * (math.sin(2 * math.pi * f['fr'] * t + f['ph']) - math.sin(2 * math.pi * f['fr'] * TS + f['ph']))
    if t <= TS: y = f['y'] - f['v'] * (TS - t)
    else: y = f['y'] + 0.6 * f['v'] * (t - TS)
    x = f['x'] + sway
    if t > TS:
        g = 1 - math.exp(-7 * (t - TS)); x += f['kick'][0] * g; y += f['kick'][1] * g
    if f['x'] > 560: y = min(y, 752)
    return x, min(y, 1046), f['rot'] + 0.25 * math.sin(2 * math.pi * f['fr'] * t + f['ph'])

def fall_free(f, t):
    # a faller: drifts down to its resting place and lies still once it lands
    if t >= f['tl']: return f['x'], f['y'], f['rot']
    t1 = f['te'] + f['fl']; v = 120 if f['y'] > 900 else 70
    h = v * (f['tl'] - t)
    damp = min(1, (f['tl'] - t) / 0.6)
    return (f['x'] + f['sw'] * 1.6 * math.sin(2 * math.pi * f['fr'] * t + f['ph']) * damp, f['y'] - h,
            f['rot'] + 0.5 * math.sin(2 * math.pi * f['fr'] * t + f['ph']) * damp)

def moving(f, t, free):
    if t < f['te']: return None
    t1 = f['te'] + f['fl']
    if t < t1:
        tx, ty, tr = free(f, t1); sx, sy = src_of(f, tx, ty); g = eout((t - f['te']) / f['fl'])
        return lerp(sx, tx, g), lerp(sy, ty, g), tr + 3 * (1 - g), f['s'] * lerp(0.55, 1, g)
    x, y, r = free(f, t); return x, y, r, f['s']

# ---------- the bird ----------
TAIL = ('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>'
        '<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
REFWING = ('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>'
           '<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
CREST = ('<path d="M 300 612 C 268 576, 238 546, 212 531 C 248 546, 284 576, 314 610 Z" fill="#c3c6cb"></path>'
         '<path d="M 308 606 C 288 556, 268 516, 242 486 C 270 511, 300 551, 326 604 Z" fill="#ecece8"></path>'
         '<path d="M 320 604 C 308 556, 298 521, 283 496 C 308 521, 326 561, 338 606 Z" fill="#d4d6d9"></path>')
UP_OPEN = [372, 660, 394, 660, 404, 680, 392, 694, 382, 686, 372, 678, 364, 672]
UP_SHUT = [372, 664, 394, 666, 402, 684, 386, 698, 378, 689, 370, 681, 365, 676]
STUCK = ('<path d="M 396 676 q 6 -9 13 -10 M 396 676 q 9 -2 14 3 M 396 676 q 4 7 11 10 M 396 676 q -2 -8 1 -14" stroke="#f4f4f2" stroke-width="2.4" fill="none" stroke-linecap="round"></path>'
         '<circle cx="396" cy="676" r="3.6" fill="#f4f4f2"></circle>')
def pokes(puff):
    o = []
    for (cx_, cy_, rx, ry, rot, col, t0, k, s, jr, cu) in POKES:
        ca, sa = math.cos(math.radians(rot)), math.sin(math.radians(rot)); t = math.radians(t0)
        kk = k + 0.12 * puff
        ex, ey = rx * kk * math.cos(t), ry * kk * math.sin(t)
        px, py = cx_ + ex * ca - ey * sa, cy_ + ex * sa + ey * ca
        nx, ny = math.cos(t) / rx, math.sin(t) / ry; nx, ny = nx * ca - ny * sa, nx * sa + ny * ca
        o.append(wisp(px, py, s * (1 + 0.15 * puff), col, math.atan2(ny, nx) + jr, cu))
    return "".join(o)

def eye(mode):
    if mode == 'dot':
        return '<circle cx="338" cy="654" r="6.5" fill="#2b2e35"></circle><circle cx="340.5" cy="651.5" r="2" fill="#ffffff"></circle>'
    if mode == 'shut':
        return '<path d="M 324 652 Q 338 662 352 652" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>'
    if mode == 'happy':
        return '<path d="M 325 660 Q 338 644 351 660" stroke="#2b2e35" stroke-width="4.5" fill="none" stroke-linecap="round"></path>'
    if mode == 'squint':     # the "ah... ah..." tickle: eye half-closed, lid pressing down
        return ('<path d="M 326 656 Q 338 652 350 657" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>'
                '<path d="M 328 662 Q 338 664 348 661" stroke="#2b2e35" stroke-width="2.5" fill="none" stroke-linecap="round" opacity="0.6"></path>')
    return '<path d="M 322 646 L 346 658 L 322 670" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'  # sneeze chevron

def head(p):
    o = [f'<g transform="translate({p["HXo"]:.2f} {p["HYo"]:.2f}) rotate({p["HR"]:.2f} 318 662)">']
    o.append(f'<g transform="rotate({p["CREST"]:.2f} 316 612)">{CREST}</g>')
    o.append('<circle cx="318" cy="662" r="64" fill="#f4f4f2"></circle>')
    bo = p['BEAK']
    if bo > 0.02:
        o.append(f'<g transform="rotate({-(1 - bo) * 30:.1f} 358 676)">'
                 '<path d="M 364 670 L 388 692 L 382 702 L 358 680 Z" fill="#4a2f35"></path>'
                 '<path d="M 356 678 C 366 690, 376 698, 386 702 C 378 710, 362 700, 352 686 Z" fill="#8a807c"></path></g>')
    u = [lerp(a_, b_, bo) for a_, b_ in zip(UP_SHUT, UP_OPEN)]
    o.append(f'<path d="M {u[0]:.1f} {u[1]:.1f} C {u[2]:.1f} {u[3]:.1f}, {u[4]:.1f} {u[5]:.1f}, {u[6]:.1f} {u[7]:.1f} '
             f'C {u[8]:.1f} {u[9]:.1f}, {u[10]:.1f} {u[11]:.1f}, {u[12]:.1f} {u[13]:.1f} Z" fill="#9a8f8c"></path>')
    if p['BLUSH'] > 0.01:
        o.append(f'<ellipse cx="350" cy="682" rx="12" ry="7.5" fill="#f2a7a0" opacity="{0.7*p["BLUSH"]:.2f}"></ellipse>')
        o.append(f'<path d="M 361 686 q 7 -1 10 -8" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="{p["BLUSH"]:.2f}"></path>')
    if p['STUCK']: o.append(STUCK)
    o.append(eye(p['EYE']))
    o.append('</g>')
    return "".join(o)

def bird(p):
    pf = p['PUFF']; sx, sy = 1 + 0.10 * pf, 1 + 0.05 * pf
    o = [TAIL, f'<g transform="translate(270 900) scale({sx:.4f} {sy:.4f}) translate(-270 -900)">', pokes(pf),
         '<ellipse cx="262" cy="782" rx="96" ry="128" fill="#8a8f98" transform="rotate(-15 262 782)"></ellipse>',
         '<ellipse cx="294" cy="802" rx="62" ry="100" fill="#a7abb3" transform="rotate(-15 294 802)"></ellipse>',
         REFWING, wisp(180, 870, 1.3 * (1 + 0.15 * pf), "#6e737c", 2.2, WINGCU), '</g>',
         '<ellipse cx="258" cy="906" rx="15" ry="8" fill="#b9a7a0"></ellipse><ellipse cx="294" cy="906" rx="15" ry="8" fill="#b9a7a0"></ellipse>',
         head(p)]
    return "".join(o)

def build(p):
    t = p['t']; P = [ROOM]; a = P.append
    # airborne feathers, behind her (they come out from behind her outline)
    for f in AIR:
        m = moving(f, t, air_free)
        if m: a(wisp(m[0], m[1], m[3], f['col'], m[2], f['cu']))
    for f in SETTLED:
        m = moving(f, t, fall_free)
        if m: a(wisp(m[0], m[1], m[3], f['col'], m[2], f['cu']))
    # ghosts and the bird
    pf = p['PUFF']; g = p['GHOST']
    if g > 0.01:
        GH = (f'<g transform="translate(270 900) scale({1+0.10*pf:.4f} {1+0.05*pf:.4f}) translate(-270 -900)"><ellipse cx="262" cy="782" rx="106" ry="138" transform="rotate(-15 262 782)"></ellipse></g>'
              f'<g transform="translate({p["HXo"]*0.5:.1f} {p["HYo"]*0.5:.1f})"><circle cx="332" cy="664" r="72"></circle>'
              f'<path d="M 316 606 C 304 556, 290 516, 264 486 C 296 516, 326 556, 344 610 Z" transform="rotate({p["CREST"]:.1f} 316 612)"></path></g>')
        for dx, rot in [(-30, -7), (30, 7)]:
            a(f'<g transform="translate({FX + dx * p["GOFF"]:.1f} {FY}) scale({S}) translate(-276 -905) rotate({rot * p["GOFF"]:.1f} 276 905)" fill="#eef1f7" opacity="{0.38*g:.3f}">' + GH + '</g>')
    a(f'<g transform="translate({FX + p["SX"]:.2f} {FY}) scale({S}) translate(-276 -905) rotate({p["ROT"]:.2f} 276 905)">' + bird(p) + '</g>')
    a('<rect x="270" y="486" width="300" height="20" rx="6" fill="#6b7fa8"></rect>')     # cage top again, over her tail
    for k, f in enumerate(TOP):
        m = moving(f, t, fall_free)
        if not m: continue
        x, y, r, s = m
        if t > TS and t >= f['tl']:                       # the sneeze makes them hop
            h = max(0.0, math.sin(math.pi * min(1, (t - TS - 0.04 * k) / 0.7))) if t - TS - 0.04 * k > 0 else 0
            y -= 34 * h * (1 if k else 0.8); r += 0.6 * h
        a(wisp(x, y, s, f['col'], r, f['cu']))
    # shake arcs
    if p['ARC'] > 0.01:
        sm = []
        for (x, y, sg) in [(118, 720, -1), (104, 820, -1), (420, 760, 1), (432, 860, 1)]:
            px, py = W(x, y)
            for k in range(3):
                off = k * 15; h = 22 + k * 8
                sm.append(f'M {px + sg*off:.0f} {py - h:.0f} q {sg*(16 + k*4)} {h} 0 {2*h}')
        a(f'<path d="{" ".join(sm)}" stroke="#3d4463" stroke-width="5" fill="none" stroke-linecap="round" opacity="{0.6*p["ARC"]:.3f}"></path>')
    # the feather that floats down onto her beak, and is blown off by the sneeze
    if p['LAND'] is not None:
        x, y, r = p['LAND']; a(wisp(x, y, 0.75, "#f4f4f2", r, 0.1))
    # the sneeze's blast of down
    if t >= TS:
        u = t - TS; g = eout(u / 0.35)
        for f in BLAST:
            dx, dy = f['x'] - BK[0], f['y'] - BK[1]
            x = BK[0] + dx * g + dx * 0.35 * max(0, u - 0.35); y = BK[1] + dy * g + 14 * max(0, u - 0.35)
            a(wisp(x, y, f['s'], "#f4f4f2", f['rot'] + 2 * (1 - g), f['cu']))
    # ACHOO! burst
    bs = p['BURST']
    if bs > 0.01:
        a(f'<g transform="translate({cx} {cy}) scale({bs:.3f}) translate({-cx} {-cy})">')
        a('<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in BURST) + ' Z" fill="#f2b632"></path>')
        a(f'<path d="M {cx-118} {cy+6} L {cx-100} {cy+40} L {BK[0]+44:.0f} {BK[1]-10:.0f} Z" fill="#f2b632"></path>')
        a(f'<text x="{cx}" y="{cy+16}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="46" fill="#262b40" transform="rotate(-6 {cx} {cy})">ACHOO!</text>')
        a('</g>')
    return "\n".join(P)
