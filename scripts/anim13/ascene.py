# Per-frame scene for "Tiny bird. Living hat." (animated). build(Q) returns the inner SVG; build({}) is the still.
# It is gen13/scene.py with the moving parts read from Q instead of the environment.
import math
def mm(A, B):   # 2x3 affine multiply
    a,b,c,d,e,f = A; g,h,i,j,k,l = B
    return (a*g+c*h, b*g+d*h, a*i+c*j, b*i+d*j, a*k+c*l+e, b*k+d*l+f)
def T(x, y): return (1,0,0,1,x,y)
def S(s): return (s,0,0,s,0,0)
def Rot(deg, cx, cy):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    return mm(T(cx, cy), mm((c,s,-s,c,0,0), T(-cx, -cy)))
def ap(M, x, y): return (M[0]*x+M[2]*y+M[4], M[1]*x+M[3]*y+M[5])

def bird_to_local(Q, x, y):
    gt = Q.get('GT', 10)
    M = mm(T(-8, 245), Rot(gt, 440, 345))
    M = mm(M, Rot(-gt, 440, 252)); M = mm(M, T(436 + Q.get('BDX', 0), 272 + Q.get('BY', 0))); M = mm(M, S(0.5)); M = mm(M, T(-276, -905))
    if Q.get('WB'): M = mm(M, Rot(Q['WB'], 276, 905))
    return ap(M, x, y)

def head_to_local(Q, x, y):
    """a point in the bird's head frame (turned by HR, lifted with her breathing) to the girl's local frame"""
    hr = Q.get('HR', 8); hy = -(Q.get('SY', 1.0) - 1) * 250
    x, y = ap(mm(T(0, hy), Rot(hr, 310, 645)), x, y)
    gt = Q.get('GT', 10)
    M = mm(T(-8, 245), Rot(gt, 440, 345))
    M = mm(M, Rot(-gt, 440, 252)); M = mm(M, T(436 + Q.get('BDX', 0), 272 + Q.get('BY', 0))); M = mm(M, S(0.5)); M = mm(M, T(-276, -905))
    if Q.get('WB'): M = mm(M, Rot(Q['WB'], 276, 905))
    return ap(M, x, y)

def lerp(p, q, k): return (p[0] + (q[0]-p[0])*k, p[1] + (q[1]-p[1])*k)
def far_arm(Q):
    """elbow and hand (palm centre) of the far arm. PAT 0 = holding the book; it travels behind her torso and up
    behind her head; PAT 1 = palm just above the bird's forehead, fingertips scratching it."""
    k = Q['PAT']
    book_e, book_h = (470, 716), (580, 672)
    mid_e, mid_h = (420, 720), (400, 640)
    fx, fy = head_to_local(Q, 338, 588)          # her forehead, just in front of the crest
    top_e, top_h = (318, 446), (fx - 4, fy - 14)
    if k < 0.4:
        u = k / 0.4; return lerp(book_e, mid_e, u), lerp(book_h, mid_h, u)
    u = (k - 0.4) / 0.6; u = u*u*(3-2*u)
    return lerp(mid_e, top_e, u), lerp(mid_h, top_h, u)

def flip_page(f):
    """the page she just read lifting off the far page and turning over onto the near half, f 0..1, in the book's frame.
    Drawn between the far page and the near pages, so it covers the far page first and slips behind the cover at the end.
    It narrows to an edge mid-turn and rises a little."""
    c = math.cos(math.pi * f)
    w = 74 * c if f < 0.5 else 42 * -c
    x = 646 - w
    lift = 22 * math.sin(math.pi * f)
    out = (f'<path d="M 646 588 C {(646+x)/2:.1f} {586-lift:.1f}, {x:.1f} {574-lift:.1f}, {x:.1f} {572-lift:.1f} '
           f'L {x:.1f} {678-lift:.1f} C {(646+x)/2:.1f} {690-lift*0.6:.1f}, 646 694, 646 694 Z" fill="#f4efe2"></path>')
    if f < 0.5:      # its printed side still faces her: the same text lines, squeezed with it
        for k in range(6):
            y = 596 + k * 14
            u0, u1 = 0.16, (0.84 if k < 5 else 0.54)
            x0, x1 = x + (646 - x) * u0, x + (646 - x) * u1
            out += f'<path d="M {x0:.1f} {y-8-lift*(1-u0):.1f} L {x1:.1f} {y+2-lift*(1-u1):.1f}" stroke="#b9b1a2" stroke-width="3" stroke-linecap="round"></path>'
    out += f'<path d="M {x:.1f} {572-lift:.1f} L {x:.1f} {678-lift:.1f}" stroke="#d8cfc0" stroke-width="2"></path>'
    return out

def build(Q=None):
    Q = dict(Q or {})
    G = dict(globals()); G['Q'] = Q
    exec(SRC, G)
    return "\n".join(G['P'])

SRC = r'''
exec(open('/home/claude/gen13/room.py').read())
def E(k, d):
    v = Q.get(k)
    return d if v is None or abs(float(v) - float(d)) < 1e-9 else f'{float(v):.3f}'

SK, SKD = "#f1c7a5", "#e2ae8c"
HAIR, HAIRL, HAIRD = "#e8c77a", "#f3dc9a", "#c9a45c"
TOP, TOPD, TOPL = "#6b7fa8", "#5a6d94", "#7b8fb8"   # slate-blue top (matched outfit)
JEANS, JEANSD = "#3d4463", "#323856"
TAN = "#c9a45c"
BAG, BAGL = "#b5694e", "#c47a5c"
BOOK, BOOKD = "#4f6b5c", "#3a5546"
GT = float(E('GT', '10'))        # girl's head tilt (down toward the book)

GX = E('GX', '408')
a(f'<g transform="translate({GX} 985) scale(1.12) translate(-450 -985)">')
# beanbag (from Big heart)
a(f'<path d="M 252 982 C 226 966, 222 914, 240 872 C 254 832, 284 786, 330 766 C 362 752, 392 762, 398 792 C 404 812, 440 826, 486 832 C 536 840, 590 858, 614 892 C 636 924, 630 966, 600 982 C 560 992, 300 992, 252 982 Z" fill="{BAG}"></path>')
a(f'<path d="M 262 900 C 270 846, 300 796, 340 780 C 366 770, 384 782, 386 800 C 352 806, 316 840, 300 900 C 292 930, 270 940, 262 900 Z" fill="{BAGL}"></path>')
a(f'<path d="M 470 846 C 520 846, 572 862, 598 888 C 570 878, 520 866, 470 862 Z" fill="{BAGL}"></path>')
a('<path d="M 300 952 C 330 930, 372 924, 404 934" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a('<path d="M 520 958 C 548 940, 578 936, 600 944" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a('<path d="M 258 860 C 270 868, 278 884, 276 900" stroke="#9a5940" stroke-width="4" fill="none" stroke-linecap="round"></path>')

# far arm (behind everything of hers): from the shoulder to the far side of the book
if not Q.get('PAT'):
    a(f'<path d="M 420 628 L 470 716 L 574 676" stroke="{TOPD}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
    a(f'<ellipse cx="580" cy="672" rx="12" ry="10" fill="{SKD}"></ellipse>')
else:
    (ex, ey), (hx, hy) = far_arm(Q)
    a(f'<path d="M 420 628 L {ex:.1f} {ey:.1f} L {hx:.1f} {hy:.1f}" stroke="{TOPD}" stroke-width="24" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
    a(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="12" ry="10" fill="{SKD}"></ellipse>')

# legs: knees up
a(f'<path d="M 400 812 L 528 700 L 552 858" stroke="{JEANSD}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<path d="M 414 818 L 542 692 L 566 856" stroke="{JEANS}" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<path d="M 540 852 L 594 852 C 608 852, 612 872, 598 874 L 540 874 Z" fill="{TAN}"></path>')

# neck and torso, sitting fairly upright
a(f'<rect x="418" y="560" width="26" height="50" fill="{SKD}"></rect>')
a(f'<path d="M 360 830 L 370 640 C 372 614, 388 600, 410 600 L 436 600 C 458 602, 468 618, 468 640 L 458 800 C 456 824, 444 836, 420 838 Z" fill="{TOP}"></path>')
a(f'<path d="M 370 652 C 366 624, 382 608, 404 610 C 392 622, 388 636, 392 652 Z" fill="{TOPD}"></path>')
# tan belt peeking above the beanbag lip
a(f'<path d="M 362 806 L 458 806 L 457 818 L 361 818 Z" fill="{TAN}"></path>')

# front lip of the beanbag
a(f'<path d="M 292 960 C 286 880, 318 812, 372 800 C 414 792, 446 806, 476 822 C 520 844, 566 862, 596 900 C 610 930, 600 960, 580 970 Z" fill="{BAG}"></path>')
a(f'<path d="M 318 846 C 334 818, 360 806, 388 806 C 420 806, 446 818, 470 832" stroke="{BAGL}" stroke-width="10" fill="none" stroke-linecap="round"></path>')
a('<path d="M 350 900 C 380 884, 420 884, 446 896" stroke="#9a5940" stroke-width="5" fill="none" stroke-linecap="round"></path>')

# the book: open toward her face, spine pointing away (right). We see the far page, inside,
# and the near half's green cover, both fanning back from the spine toward her.
BR = E('BR', '18')
a(f'<g transform="rotate({BR} 640 700)">')
a('<path d="M 646 588 L 572 572 L 572 678 L 646 694 Z" fill="#f4efe2"></path>')            # far page, facing her
a('<path d="M 646 588 C 630 584, 590 576, 572 572 L 570 568 C 590 572, 630 580, 648 584 Z" fill="#e9e2d2"></path>')  # page stack top
for k in range(6):
    y = 596 + k * 14
    a(f'<path d="M 584 {y-8} L {634 if k < 5 else 612} {y+2}" stroke="#b9b1a2" stroke-width="3" stroke-linecap="round"></path>')   # text lines
if Q.get('FLIP') is not None:
    a(flip_page(Q['FLIP']))
a('<path d="M 646 596 L 604 614 L 604 718 L 646 700 Z" fill="#e9e2d2"></path>')              # near pages, edge-on
a(f'<path d="M 650 596 L 610 616 L 610 722 L 650 702 Z" fill="{BOOK}"></path>')              # near cover (outside)
a(f'<path d="M 642 586 L 652 586 L 652 704 L 642 704 Z" fill="{BOOKD}"></path>')             # spine, away from her
for k, w in enumerate([26, 30, 22, 28]):
    a(f'<path d="M 618 {640+k*12} L {618+w*0.8:.0f} {640+k*12-w*0.4:.0f}" stroke="#7d998a" stroke-width="3.5" stroke-linecap="round"></path>')   # blurb, slanted with the cover
a('<path d="M 618 698 L 640 687 L 640 701 L 618 712 Z" fill="#eef1f7"></path>')     # barcode label
for k in range(5):
    x = 621 + k * 4
    a(f'<path d="M {x} {698-(x-618)/2+3:.1f} L {x} {698-(x-618)/2+11:.1f}" stroke="#2b2e35" stroke-width="1.6"></path>')
a('</g>')

# head: the reference head on the sitting body, tilted a little down to read
a(f'<g transform="translate(-8 245) rotate({GT} 440 345)">')
a(f'<circle cx="440" cy="300" r="49" fill="{SK}"></circle>')
a(f'<path d="M 470 258 C 446 238, 404 240, 388 268 C 376 290, 382 318, 376 346 C 370 372, 386 388, 374 412 C 364 434, 380 452, 394 444 C 400 462, 420 462, 424 446 C 436 456, 450 446, 444 430 C 438 410, 430 392, 432 370 C 432 350, 426 330, 430 310 C 436 290, 452 278, 474 276 Z" fill="{HAIR}"></path>')
a(f'<path d="M 398 300 C 392 330, 402 360, 392 390 C 386 410, 396 424, 404 430" stroke="{HAIRD}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 414 286 C 410 316, 420 346, 414 376 C 410 396, 420 410, 426 420" stroke="{HAIRL}" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a(f'<path d="M 404 268 C 420 246, 466 244, 486 272 C 476 268, 466 270, 458 278 C 452 270, 436 272, 426 284 C 420 278, 412 276, 404 280 Z" fill="{HAIR}"></path>')
a(f'<path d="M 430 262 C 448 254, 468 258, 480 270" stroke="{HAIRL}" stroke-width="4" fill="none" stroke-linecap="round"></path>')
a(f'<rect x="404" y="274" width="18" height="7" rx="3.5" fill="{TAN}" transform="rotate(-24 413 277)"></rect>')   # hair clip
a(f'<path d="M 486 294 C 496 302, 500 312, 494 318 C 491 321, 486 321, 483 318 Z" fill="{SK}"></path>')
a(f'<path d="M 462 285 Q 472 280 484 284" stroke="{HAIRD}" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
# eye lowered to the page
a('<circle cx="475" cy="304" r="4.5" fill="#4f8ed0"></circle><circle cx="476.5" cy="306" r="2.2" fill="#2b2e35"></circle><circle cx="477" cy="304.6" r="1.1" fill="#ffffff"></circle>')
a(f'<path d="M 468 301 Q 474 298 481 301 L 481 302.5 Q 474 300 468 302.5 Z" fill="{SK}"></path>')
a('<path d="M 468 301 Q 474 298.5 481 301" stroke="#2b2e35" stroke-width="2.2" fill="none" stroke-linecap="round"></path>')
a('<ellipse cx="466" cy="318" rx="8" ry="4.5" fill="#f2a7a0" opacity="0.55"></ellipse>')
a('<path d="M 475 331 Q 481 335 488 331" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"></path>')

# the cockatiel, standing tall on top of her head (counter-rotated so she stays upright)
BL = E('BL', '4')     # body lean (negative = chest out, leaning back)
HR = E('HR', '8')    # head angle (negative = beak up)
a(f'<g transform="rotate({-GT} 440 252) translate({436 + Q.get('BDX', 0):g} {272 + Q.get('BY', 0):g}) scale(0.5) translate(-276 -905)">')
if Q.get('WB'): a(f'<g transform="rotate({Q["WB"]:.3f} 276 905)">')
SX, SY = Q.get('SX', 1.0), Q.get('SY', 1.0)
a(f'<g transform="rotate({BL} 276 905)">')
if SX != 1 or SY != 1: a(f'<g transform="translate(276 905) scale({SX:.4f} {SY:.4f}) translate(-276 -905)">')
TL = E('TL', '30')     # tail lifted back over her hair
a(f'<g transform="rotate({TL} 262 874)">')
a('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
a('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
a('</g>')
a('<ellipse cx="262" cy="790" rx="98" ry="112" fill="#8a8f98" transform="rotate(-12 262 790)"></ellipse>')
a('<ellipse cx="300" cy="806" rx="64" ry="90" fill="#a7abb3" transform="rotate(-12 300 806)"></ellipse>')
a('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
a('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
a('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
a('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
if SX != 1 or SY != 1: a('</g>')
a('</g>')
HYo = -(SY - 1) * 250
if HYo: a(f'<g transform="translate(0 {HYo:.2f})">')
a(f'<g transform="rotate({HR} 310 645)">')
# relaxed crest, swept back
a('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
a('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
a('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
a('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
# nightcap: slate-blue and cream stripes, slumped back over the back of her head, bobble drooping behind
a('<defs><clipPath id="capClip"><path d="M 300 584 C 262 556, 200 566, 168 608 C 148 638, 150 678, 160 702 C 176 674, 202 652, 248 642 Z"></path></clipPath></defs>')
if Q.get('CAP'): a(f'<g transform="rotate({Q["CAP"]:.3f} 272 612)">')
a('<path d="M 300 584 C 262 556, 200 566, 168 608 C 148 638, 150 678, 160 702 C 176 674, 202 652, 248 642 Z" fill="#6b7fa8"></path>')
a('<g clip-path="url(#capClip)" stroke="#eef1f7" stroke-width="12" fill="none"><path d="M 236 560 C 236 590, 224 620, 206 650"></path><path d="M 194 590 C 196 620, 186 650, 170 676"></path></g>')
a('<path d="M 244 646 C 248 618, 268 594, 302 582" stroke="#eef1f7" stroke-width="16" fill="none" stroke-linecap="round"></path>')
a('<circle cx="158" cy="708" r="15" fill="#eef1f7"></circle>')
if Q.get('CAP'): a('</g>')
a('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
a('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
a('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
# content: happy closed eye, blush, smile crease at the beak
if Q.get('EYE'):
    a('<circle cx="334" cy="641" r="6.5" fill="#2b2e35"></circle><circle cx="336" cy="638.5" r="2" fill="#ffffff"></circle>')
    lid = 641 - 7 + 9 * (1 - Q['EYE'])      # heavy sleepy lid
    a(f'<path d="M 324 630 L 344 630 L 344 {lid:.1f} Q 334 {lid-4:.1f} 324 {lid:.1f} Z" fill="#f4f4f2"></path>')
    a(f'<path d="M 324 {lid:.1f} Q 334 {lid-4:.1f} 344 {lid:.1f}" stroke="#2b2e35" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
else:
    a('<path d="M 318 644 Q 334 628 350 644" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>')
a('<ellipse cx="330" cy="668" rx="13" ry="8" fill="#f2a7a0" opacity="0.7"></ellipse>')
a('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
a('<path d="M 360 664 Q 352 668 345 660" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
a('</g>')
if HYo: a('</g>')
if Q.get('WB'): a('</g>')
a('</g>')
# a few blonde waves curling over her toes: feet nestled in the hair
a(f'<path d="M 402 290 C 404 270, 418 264, 428 272 C 434 262, 450 262, 456 272 C 464 264, 478 270, 480 290 Z" fill="{HAIR}"></path>')
a(f'<path d="M 414 276 C 420 270, 426 270, 430 276 M 446 272 C 452 268, 458 270, 462 276" stroke="{HAIRL}" stroke-width="4" fill="none" stroke-linecap="round"></path>')
a('</g>')

if Q.get('PAT') and Q['PAT'] > 0.9:
    # the scratching hand, seen from the back of the hand: palm over her forehead, fingertips working in the feathers
    (ex, ey), (hx, hy) = far_arm(Q)
    w = Q.get('SCR', 0.0)
    a(f'<ellipse cx="{hx:.1f}" cy="{hy:.1f}" rx="17" ry="12" fill="{SKD}" transform="rotate(-20 {hx:.1f} {hy:.1f})"></ellipse>')
    for i, dx in enumerate((-9, 1, 11)):
        wig = 3.5 * math.sin(w + i * 1.9)
        a(f'<ellipse cx="{hx+dx+wig*0.4:.1f}" cy="{hy+13+wig:.1f}" rx="5.5" ry="10" fill="{SK}" transform="rotate(-12 {hx+dx:.1f} {hy+11:.1f})"></ellipse>')
    a(f'<ellipse cx="{hx+2:.1f}" cy="{hy-2:.1f}" rx="16" ry="11" fill="{SK}" transform="rotate(-20 {hx+2:.1f} {hy-2:.1f})"></ellipse>')
# near arm: shoulder, elbow down by her side, hand holding the near edge of the book
a(f'<path d="M 428 628 L 452 730 L 572 704" stroke="{TOPL}" stroke-width="28" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
a(f'<ellipse cx="582" cy="700" rx="15" ry="11" fill="{SK}"></ellipse>')
a(f'<ellipse cx="592" cy="690" rx="5" ry="10" fill="{SK}" transform="rotate(-10 592 690)"></ellipse>')
a('</g>')



'''

if __name__ == '__main__':
    ok = build({}) == open('/home/claude/gen13/inner.svg').read()
    print('build({}) matches the still:', ok)
