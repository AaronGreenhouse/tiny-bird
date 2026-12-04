# "Tiny bird. Clean freak." animated scene: build(p) -> the still's SVG elements, with per-frame settings.
# It runs pieces of gen11/scene.py (the still's own script) and redraws the moving parts with parameters.
# build(STILL) reproduces the still.
import os, math, random
G = '/home/claude/gen11/scene.py'
L = open(G).read().split('\n')
def seg(a_, b_): return "\n".join(L[a_-1:b_])
SRC = {'head': seg(1, 104), 'sister': seg(105, 129), 'table': seg(130, 135), 'plate': seg(183, 214)}

STILL = dict(
    SHT=10, SEYE=0.0, SIP=0.0, SDOWN=0.0, BK=0.0, LW=60.0, BXo=0.0, BYo=0.0, BFV=0.0, BFX=0.0, BFY=0.0, BFF=1.0, BFR=0.0,                       # sister: head tilt, eyes shut, mug raised
    HT=20, BROW=1.0, MO=1.0, FA=0.0, CHEW=0.0, Q=0.0,  # man: head tilt, brow raise, "o" mouth, forearm angle, chewing, "?"
    MESS=6.0,                                        # wipes shown (0..6)
    WIPE=0.0, HXo=0.0, HYo=0.0, HRx=0.0, CR=0.0, SAUCE=0.0, GHOST=0.0, GDX=0.0, SPARK=1.0, SPARKS=1.0,
)

def _ns(p):
    ns = {'__file__': G, '__name__': 'anim'}
    ns['E'] = lambda k, d: float(p.get(k, d))
    return ns

# static parts, run once
_base = _ns({}); exec(SRC['head'], _base)
ROOM = list(_base['P'])
_t = _ns({}); _t.update({k: _base[k] for k in ('P', 'a', 'LN', 'math', 'os', 'random')}); _t['P'] = []; _t['a'] = _t['P'].append
exec(SRC['table'], _t); TABLE = list(_t['P'])
_t['P'] = []; _t['a'] = _t['P'].append; exec(SRC['plate'], _t); PLATE = list(_t['P'])
PX, PS = _t['PX'], _t['PS']

def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def cl(x): return max(0.0, min(1.0, x))

def sister(p):
    ns = _ns(p); ns.update({'P': [], 'LN': _base['LN'], 'math': math, 'os': os, 'random': random}); ns['a'] = ns['P'].append
    src = SRC['sister']
    lid = ''
    if p['SDOWN'] > 0.01 and p['SEYE'] < 0.99:
        # eyes lowered to her mug: upper lid down over the top of the eye (girl head frame)
        k = p['SDOWN'] * (1 - p['SEYE'])
        y = 293 + 9 * k
        lid += (f'<path d="M 465 291 L 483 291 L 483 {y:.1f} Q 474 {y+3:.1f} 465 {y:.1f} Z" fill="#f1c7a5"></path>'
                f'<path d="M 465.5 {y:.1f} Q 474 {y+3:.1f} 482.5 {y:.1f}" stroke="#2b2e35" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="{min(1, k*2):.2f}"></path>')
    if p['SEYE'] > 0.01:
        # close her eyes: lid of skin over the eye and a happy-shut curve (girl head frame)
        k = p['SEYE']
        lid += (f'<ellipse cx="474" cy="302" rx="7" ry="{7*k:.2f}" fill="#f1c7a5"></ellipse>'
               f'<path d="M 467 {302+2*k:.1f} Q 474 {302+7*k:.1f} 481 {302+2*k:.1f}" stroke="#2b2e35" stroke-width="2.2" fill="none" stroke-linecap="round" opacity="{k:.2f}"></path>')
    if lid:
        src = src.replace("svg = svg.replace(f'translate({shx:.1f}", "_i = svg.index('translate(-440 -300)'); _j = svg.index('</g>', _i); svg = svg[:_j] + LID + svg[_j:]\nsvg = svg.replace(f'translate({shx:.1f}")
        ns['LID'] = lid
    exec(src, ns)
    return ns['P'], ns

def sister_arm(p, ns):
    o = []; a = o.append
    ss_, TXs, OY, sys_ = ns['ss'], ns['TXs'], ns['OY'], ns['sys_']
    shx_g = TXs + (-4 * ss_); shy_g = OY + sys_ + 20 * ss_
    k = ss(p['SIP'])
    ex, ey = shx_g - 4 + 14 * k, 700 - 8 * k
    hx_, hy_ = mix(shx_g + 50, shx_g + 36, k), mix(704, 616, k)
    a(f'<path d="M {shx_g:.1f} {shy_g:.1f} L {ex:.1f} {ey:.1f} L {hx_:.1f} {hy_:.1f}" stroke="#775a7a" stroke-width="{40*ss_:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
    MGX = shx_g + 50 + 30                      # the mug's resting place
    dx, dy, rot = mix(0, (shx_g + 64) - MGX, k), mix(0, 596 - 689, k), mix(0, -38, k)
    g = f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({rot:.1f} {MGX:.1f} 689)">' if k > 0.001 else '<g>'
    a(g)
    a(f'<path d="M {MGX+20} 674 C {MGX+36} 674, {MGX+36} 698, {MGX+19} 698" stroke="#4f6b5c" stroke-width="6" fill="none"></path>')
    a(f'<path d="M {MGX-22} 664 L {MGX+22} 664 L {MGX+20} 708 C {MGX+19} 714, {MGX-19} 714, {MGX-20} 708 Z" fill="#4f6b5c"></path>')
    a(f'<ellipse cx="{MGX}" cy="664" rx="22" ry="5" fill="#435c4f"></ellipse><ellipse cx="{MGX}" cy="665" rx="18" ry="3.4" fill="#b5835a"></ellipse>')
    a('</g>')
    a(f'<ellipse cx="{hx_+4:.1f}" cy="{hy_-6:.1f}" rx="{20*ss_:.1f}" ry="{22*ss_:.1f}" fill="#7a5c7d"></ellipse>')
    a(f'<path d="M {hx_+14:.1f} {hy_-22:.1f} L {hx_+14:.1f} {hy_+10:.1f}" stroke="#6a4d6d" stroke-width="2.4" stroke-linecap="round"></path>')
    return o

MAN_HEAD = '''<circle cx="0" cy="0" r="54" fill="#d9a27c"></circle>
<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"></path>
<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>
<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"></path>
<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"></path>
<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"></path>
<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"></ellipse>
<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"></path>'''

def man(p):
    o = []; m = o.append
    m('<rect x="322" y="560" width="16" height="404" rx="4" fill="#6b5240"></rect>')
    m('<rect x="322" y="836" width="226" height="16" rx="4" fill="#6b5240"></rect>')
    m('<rect x="526" y="852" width="14" height="112" fill="#5b4636"></rect>')
    m('<rect x="330" y="852" width="14" height="112" fill="#5b4636"></rect>')
    m('<path d="M 350 798 L 498 802 C 520 804, 530 820, 528 842 L 350 842 C 340 842, 338 798, 350 798 Z" fill="#3d4463"></path>')
    m('<path d="M 494 830 L 528 830 L 526 962 L 496 962 Z" fill="#3d4463"></path>')
    m('<path d="M 490 958 L 544 958 C 558 958, 562 976, 550 978 L 490 978 Z" fill="#2b2e35"></path>')
    m('<path d="M 398 560 L 432 560 L 434 600 L 396 600 Z" fill="#d9a27c"></path>')
    m('<path d="M 350 814 L 356 630 C 356 608, 370 596, 390 596 L 414 596 C 436 598, 446 612, 448 634 L 452 740 L 446 814 Z" fill="#4f6b5c"></path>')
    m('<path d="M 392 592 C 402 602, 426 604, 440 594 L 438 600 C 426 610, 404 608, 392 600 Z" fill="#eef1f7"></path>')
    m(f'<g transform="translate(428 524) rotate({p["HT"]:.2f} -10 40)">')
    m(MAN_HEAD)
    b = p['BROW']
    m(f'<path d="M 30 {mix(-16, -22, b):.1f} Q 40 {mix(-23, -31, b):.1f} {mix(51, 52, b):.1f} {mix(-19, -25, b):.1f}" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
    m('<circle cx="43" cy="0" r="3.8" fill="#2b2e35"></circle><circle cx="44.3" cy="-1.3" r="1.2" fill="#ffffff"></circle>')
    if p['MO'] > 0.5:
        m(f'<ellipse cx="47" cy="33" rx="3.6" ry="{4.4*min(1, (p["MO"]-0.5)*2+0.3):.2f}" fill="#8a4f3a"></ellipse>')
    else:   # chewing: a small closed smile that bobs
        c = p['CHEW']
        m(f'<path d="M 41 {31+1.5*c:.1f} Q 46 {34+1.5*c:.1f} 51 {31+1.5*c:.1f}" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"></path>')
    m('</g>')
    if abs(p['FA']) < 1e-6:
        m('<path d="M 398 618 L 410 720 L 516 668" stroke="#435c4f" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
        m('<g transform="translate(26 38) rotate(-14 494 628)">')
        m('<rect x="491" y="560" width="6" height="74" rx="3" fill="#a7abb3"></rect>')
        m('<path d="M 484 540 L 484 566 C 484 572, 504 572, 504 566 L 504 540 L 500 540 L 500 560 L 496 560 L 496 538 L 492 538 L 492 560 L 488 560 L 488 540 Z" fill="#a7abb3"></path>')
        m('</g>')
        m('<ellipse cx="520" cy="666" rx="15" ry="13" fill="#d9a27c"></ellipse>')
    else:
        m('<path d="M 398 618 L 410 720" stroke="#435c4f" stroke-width="30" fill="none" stroke-linecap="round"></path>')
        m(f'<g transform="rotate({p["FA"]:.2f} 410 720)">')
        m('<path d="M 410 720 L 516 668" stroke="#435c4f" stroke-width="30" fill="none" stroke-linecap="round"></path>')
        m('<g transform="translate(26 38) rotate(-14 494 628)">')
        m('<rect x="491" y="560" width="6" height="74" rx="3" fill="#a7abb3"></rect>')
        m('<path d="M 484 540 L 484 566 C 484 572, 504 572, 504 566 L 504 540 L 500 540 L 500 560 L 496 560 L 496 538 L 492 538 L 492 560 L 488 560 L 488 540 Z" fill="#a7abb3"></path>')
        m('</g>')
        m('<ellipse cx="520" cy="666" rx="15" ry="13" fill="#d9a27c"></ellipse>')
        m('</g>')
    return ['<g transform="translate(-150 0)">' + "\n".join(o) + '</g>']

# ---------- the mess ----------
WX, WY = 776, 746
WIPES = [(-8, -12, 96, -6, 12), (10, -2, 104, 5, 13), (-12, 8, 90, -5, 11), (6, 18, 100, 4, 12), (-2, -22, 62, 3, 8), (20, 28, 70, -3, 9)]
def wipe_ends(i):
    dx, dy, L_, bend, w = WIPES[i]; sgn = 1 if i % 2 else -1
    return (WX + dx + sgn * L_ / 2, WY + dy), (WX + dx - sgn * L_ / 2, WY + dy)

def mess(p):
    o = []; a = o.append
    rs = random.Random(7)
    M = p['MESS']
    for i, (dx, dy, L_, bend, w) in enumerate(WIPES):
        sgn = 1 if i % 2 else -1
        x0, y0 = WX + dx + sgn * L_ / 2, WY + dy
        x1, y1 = WX + dx - sgn * L_ / 2, WY + dy + rs.uniform(-3, 3)
        f = cl(M - i)
        part = [f'<ellipse cx="{x0:.1f}" cy="{y0:.1f}" rx="{w*0.55:.1f}" ry="{w*0.42:.1f}" fill="#b23c30" opacity="0.85"></ellipse>']
        n = 5
        for k in range(n):
            off = (k - (n-1)/2) / ((n-1)/2) * w / 2
            frac = rs.uniform(0.55, 1.0)
            ex, ey = x0 + (x1 - x0) * frac, y0 + (y1 - y0) * frac + off * 0.4
            cx_, cy_ = (x0 + ex) / 2, (y0 + ey) / 2 + bend + off
            col = rs.choice(["#c9473a", "#b23c30", "#d0584a"]); sw = rs.uniform(1.8, 3.4); op = rs.uniform(0.55, 0.9)
            if f >= 1: part.append(f'<path d="M {x0:.1f} {y0+off:.1f} Q {cx_:.1f} {cy_:.1f} {ex:.1f} {ey:.1f}" stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" opacity="{op:.2f}"></path>')
            elif f > 0:   # the streak is drawn out as the beak travels along it
                g = min(1, f * 1.15 / frac) if frac else 1
                bx = (1-g)**2 * x0 + 2*(1-g)*g*cx_ + g*g*ex; by_ = (1-g)**2 * (y0+off) + 2*(1-g)*g*cy_ + g*g*ey
                qx = (1-g) * x0 + g * cx_; qy = (1-g) * (y0+off) + g * cy_
                part.append(f'<path d="M {x0:.1f} {y0+off:.1f} Q {qx:.1f} {qy:.1f} {bx:.1f} {by_:.1f}" stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" opacity="{op:.2f}"></path>')
        if f > 0: a("".join(part))
    blobs = [(-40, -6, 4.5), (38, 4, 5), (-34, 18, 3.5), (44, 22, 3)]
    for j, (dx, dy, r) in enumerate(blobs):
        if M >= j + 1.5: a(f'<ellipse cx="{WX+dx}" cy="{WY+dy}" rx="{r}" ry="{r*0.7:.1f}" fill="#a8362c"></ellipse>')
    crumbs = []
    for k in range(9):
        x = WX + rs.uniform(-90, 80); y = WY + rs.uniform(-18, 26); dd = rs.uniform(-2, 2); col = rs.choice(["#ecd081", "#dcbb68", "#f3da92"])
        if M >= 0.5 + k * 0.6: crumbs.append(f'<path d="M {x:.1f} {y:.1f} q 4 -4 9 {dd:.1f}" stroke="{col}" stroke-width="3" fill="none" stroke-linecap="round"></path>')
    for k in range(10):
        x = WX + rs.uniform(-80, 80); y = WY + rs.uniform(-18, 28)
        if M >= 0.3 + k * 0.55: crumbs.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="3.6" height="2.4" fill="#fff8e6"></rect>')
    o += crumbs
    if M >= 2.5: a(f'<ellipse cx="{WX-58}" cy="{WY+14}" rx="6" ry="3" fill="#6f9a6a" transform="rotate(-20 {WX-58} {WY+14})"></ellipse>')
    for i, x in enumerate(range(int(PX + 96*PS), int(WX - 60), 28)):
        y = 754 + (5 if i % 2 else 0)
        for dx, dy in ((10, -5), (11, 4), (-7, 0)):
            a(f'<path d="M {x} {y} L {x+dx} {y+dy}" stroke="#c9473a" stroke-width="3.2" stroke-linecap="round" opacity="0.8"></path>')
    return o

# ---------- the bird ----------
FX, FY, S = 900, 728, 0.5
def head_centre(p):
    k = p['WIPE']; lean = mix(6, p['LW'], k)     # wiping: the whole body tips down to the table, head stays on the shoulders
    th = math.radians(lean)
    hcx = 276 + 34*math.cos(th) + 260*math.sin(th) + p['HXo']
    hcy = 905 + 34*math.sin(th) - 260*math.cos(th) + p['HYo']
    return lean, hcx, hcy

def beak_global(p):
    lean, hcx, hcy = head_centre(p)
    rot = math.radians(mix(-18, 30, p['WIPE']) + p['HRx'])
    vx, vy = 384 - 310, 676 - 645
    bx = hcx + vx*math.cos(rot) - vy*math.sin(rot); by = hcy + vx*math.sin(rot) + vy*math.cos(rot)
    return FX + p['BXo'] - (bx - 276) * S, FY + p['BYo'] + (by - 905) * S

def bird(p):
    k = p['WIPE']; lean, hcx, hcy = head_centre(p)
    hrot = mix(-18, 30, k) + p['HRx']
    B = []; b = B.append
    b(f'<g transform="rotate({lean:.3f} 276 905)">')
    b('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
    b('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
    b('<ellipse cx="294" cy="796" rx="58" ry="98" fill="#a7abb3" transform="rotate(-15 294 796)"></ellipse>')
    b('</g>')
    th = math.radians(lean)
    tx = 276 + (291-276)*math.cos(th) - (664-905)*math.sin(th); ty = 905 + (291-276)*math.sin(th) + (664-905)*math.cos(th)
    nl = math.hypot(hcx - tx, hcy - ty)
    nk = 0                                       # no neck: the head stays on the shoulders
    if nk > 0:
        mx, my = (tx + hcx) / 2, (ty + hcy) / 2; ang = math.degrees(math.atan2(hcy - ty, hcx - tx))
        b(f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{nl/2+34*nk:.1f}" ry="{50*nk:.1f}" fill="#8a8f98" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
        b(f'<ellipse cx="{mx+4:.1f}" cy="{my+16*nk:.1f}" rx="{nl/2+12*nk:.1f}" ry="{30*nk:.1f}" fill="#a7abb3" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
    b(f'<g transform="rotate({lean:.3f} 276 905)">')
    b('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
    b('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
    b('</g>')
    if p['GHOST'] > 0.01:
        b(f'<g transform="translate({hcx-310+p["GDX"]:.1f} {hcy-645:.1f}) rotate({hrot - 8*math.copysign(1, p["GDX"] or 1):.2f} 310 645)" opacity="{0.32*p["GHOST"]:.2f}" fill="#eef1f7">')
        b('<g transform="rotate(-10 310 645)"><path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z"></path><path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z"></path></g>')
        b('<circle cx="310" cy="645" r="62"></circle><path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z"></path></g>')
    if k == 0 and p['HXo'] == 0 and p['HYo'] == 0 and p['HRx'] == 0:
        b(f'<g transform="rotate({lean} 276 905)"><g transform="rotate(-24 310 645)">')   # exactly as the still
    else:
        b(f'<g transform="translate({hcx-310:.2f} {hcy-645:.2f}) rotate({hrot:.2f} 310 645)"><g>')
    b(f'<g transform="rotate({p["CR"]:.2f} 310 645)">')
    b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
    b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
    b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
    b('</g>')
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    b('<ellipse cx="344" cy="664" rx="15" ry="9" fill="#f2a7a0" opacity="0.7"></ellipse>')
    b('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    if p['BK'] > 0.01:   # chirping: beak parted (dark mouth, lower mandible dropped, upper lifted)
        k = p['BK']
        b(f'<path d="M 356 662 L {378+7*k:.1f} {680-8*k:.1f} L {381-12*k:.1f} {683+8*k:.1f} Z" fill="#5a3a3a"></path>')
        b(f'<ellipse cx="{368:.1f}" cy="{682+2*k:.1f}" rx="{6*k:.1f}" ry="{3*k:.1f}" fill="#d98a8a"></ellipse>')
        b(f'<g transform="rotate({30*k:.2f} 358 662)"><path d="M 358 664 C 368 668, 378 674, 382 682 C 372 684, 362 676, 356 668 Z" fill="#8a807d"></path></g>')
        b(f'<g transform="rotate({-20*k:.2f} 358 656)"><path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path></g>')
    else:
        b('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
    if p['SAUCE'] > 0.01:   # sauce smeared on her beak (fades as she wipes)
        b(f'<g opacity="{p["SAUCE"]:.2f}"><path d="M 366 652 C 380 654, 388 664, 384 674 C 376 670, 368 662, 362 658 Z" fill="#c9473a"></path>'
          '<path d="M 372 668 C 378 670, 382 676, 378 682 C 374 678, 370 674, 368 670 Z" fill="#a8362c"></path>'
          '<circle cx="392" cy="672" r="3" fill="#c9473a"></circle></g>')
    b('<path d="M 358 664 Q 352 662 349 655" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
    if p['SAUCE'] < 0.99:
        b(f'<path d="M 372 656 Q 378 657 382 662" stroke="#d9d2cf" stroke-width="3" fill="none" stroke-linecap="round"{"" if p["SAUCE"] <= 0 else f" opacity=\"{1-p['SAUCE']:.2f}\""}></path>')
    b('</g></g>')
    b('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    b('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    o = [f'<g transform="translate({FX + p["BXo"]:g} {FY + p["BYo"]:g}) scale({-S} {S}) translate(-276 -905)">' + "".join(B) + '</g>']
    if p['GHOST'] > 0.01:   # swish arcs either side of her head
        gx, gy = FX + p['BXo'] - (hcx - 276) * S, FY + p['BYo'] + (hcy - 905) * S
        for side in (-1, 1):
            for r in (40, 52):
                x0 = gx + side * r
                o.append(f'<path d="M {x0:.1f} {gy-22:.1f} Q {x0 + side*10:.1f} {gy-4:.1f} {x0:.1f} {gy+14:.1f}" stroke="#3d4463" stroke-width="3.4" fill="none" stroke-linecap="round" opacity="{0.6*p["GHOST"]:.2f}"></path>')
    return o

def spark(x, y, r, c="#fbfaf6"):
    return f'<path d="M {x} {y-r} Q {x+r*0.18} {y-r*0.18} {x+r} {y} Q {x+r*0.18} {y+r*0.18} {x} {y+r} Q {x-r*0.18} {y+r*0.18} {x-r} {y} Q {x-r*0.18} {y-r*0.18} {x} {y-r} Z" fill="{c}"></path>'

def sparkles(p):
    if p['SPARK'] <= 0.01: return []
    def rot(q, ang, cx, cy):
        x0, y0 = q[0]-cx, q[1]-cy; return (cx + x0*math.cos(ang) - y0*math.sin(ang), cy + x0*math.sin(ang) + y0*math.cos(ang))
    q = rot((392, 640), math.radians(-24), 310, 645); q = rot(q, math.radians(6), 276, 905)
    bx, by = FX - (q[0]-276)*S, FY + (q[1]-905)*S
    s = p['SPARK'] * p['SPARKS']
    if abs(s - 1) < 1e-6:
        return [spark(round(bx-6), round(by-10), 11), spark(round(bx-20), round(by+12), 6)]
    return [f'<g opacity="{min(1, p["SPARK"]):.2f}">' + spark(round(bx-6), round(by-10), round(11*s, 2)) + spark(round(bx-20), round(by+12), round(6*s, 2)) + '</g>']

def qmark(p):
    if p['Q'] <= 0.01: return []
    s = p['Q']
    return [f'<g opacity="{min(1, s):.2f}" transform="translate(284 404) scale({0.6 + 0.4*min(1.15, s):.3f})"><text x="0" y="0" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="64" fill="#262b40">?</text></g>']

_GLARE = [i for i, l in enumerate(ROOM) if 'M 470 98 L 520 98' in l][0]

def butterfly(p):
    """a butterfly fluttering past outside the sliding door (drawn behind the glass glare and the door's middle frame)"""
    x, y, f, r = p['BFX'], p['BFY'], p['BFF'], p['BFR']
    w = (f'<path d="M 0 -2 C 6 -20, 24 -22, 22 -8 C 21 -2, 10 2, 0 0 Z" fill="#f2b632"></path>'
         f'<path d="M 0 0 C 10 2, 18 8, 14 16 C 10 20, 2 14, 0 4 Z" fill="#c9673f"></path>'
         f'<circle cx="16" cy="-12" r="2.6" fill="#eef1f7"></circle>')
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale(1.4)" opacity="{min(1, p["BFV"]):.2f}">'
            f'<g transform="scale({f:.3f} 1)">{w}</g><g transform="scale({-f:.3f} 1)">{w}</g>'
            '<ellipse cx="0" cy="2" rx="2.4" ry="10" fill="#3a2a22"></ellipse>'
            '<path d="M -1 -7 Q -4 -15 -8 -17 M 1 -7 Q 4 -15 8 -17" stroke="#3a2a22" stroke-width="1.4" fill="none" stroke-linecap="round"></path></g>')

def build(p=None):
    q = dict(STILL); q.update(p or {})
    sis, ns = sister(q)
    room = ROOM if q['BFV'] <= 0 else ROOM[:_GLARE] + [butterfly(q)] + ROOM[_GLARE:]
    out = room + sis + TABLE + sister_arm(q, ns) + man(q) + PLATE + mess(q) + bird(q) + sparkles(q) + qmark(q)
    return "\n".join(out)

if __name__ == '__main__':
    s = build()
    still = open('/home/claude/gen11/inner.svg').read()
    print('identical text' if s == still else f'text differs ({len(s)} vs {len(still)})')
