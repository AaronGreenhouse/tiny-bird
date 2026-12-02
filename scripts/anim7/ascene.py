# Tiny bird #7, "Quality control": home office, day.
# The cockatiel, in her reading glasses, stands on the man's half-shredded printout with a scrap in her beak,
# surrounded by colourful paper confetti. He sits with his pen paused mid-air over a neat, untouched stack.
# ANIMATION VERSION: the still's scene with per-frame settings (see frames.py). Builds the list P (svg lines).
import os, math, random
D = os.path.dirname(os.path.abspath(__file__))
E = lambda k, d: float(os.environ.get(k, d))
BX, BY = E('BX', 770), E('BY', 726)      # bird's feet
L = E('L', 14)                           # body lean toward the man (deg)
H = E('H', -6)                          # head turn (deg, negative lifts the face)
HT = E('HT', 12)                         # man's head tilt down toward her
SEED = int(E('SEED', 7))
import json
BR = E('BR', 1)        # man's brow: 0 calm, 1 raised (the still)
MK = E('MK', 6)        # his edits drawn so far (0..6, fractional = the current one part-drawn)
PDX, PDY = E('PDX', 0), E('PDY', 0)   # pen hand offset from the still's pose
TORN = E('TORN', 1)    # 1 = her page's corner is torn off
SC = E('SC', 1)        # size of the scrap in her beak (0 = gone)
SM = E('SM', 1)
HDX, HDY = E('HDX', 0), E('HDY', 0)   # her head dipped down/forward (neck stretch), ref units        # her pleased look (blush and beak crease), 0..1
QM = E('QM', 0)        # the '?' over his head, 0..1
FALL = json.loads(os.environ.get('FALL', '[]'))    # falling shreds [x, y, rot, size]
LAND = json.loads(os.environ.get('LAND', '[]'))    # landed shreds
def lerp(a, b, t): return a + (b - a) * t

out = []; a = out.append
ZX, ZY, ZS = E('ZX', 280), E('ZY', 340), E('ZS', 720)   # the part of the room shown (x, y, size)
room = open(os.path.join(D, 'room_zoom.svg')).read()
screen = open(os.path.join(D, 'screen.svg')).read()
a(f'<g transform="scale({1080/ZS:.5f}) translate({-ZX} {-ZY})">')
a(room)  # floor, skirting, sun patch, chair

# ---- the man: legs, torso, head (from drawings.md), turned slightly down toward the bird ----
a('<path d="M 350 798 L 498 802 C 520 804, 530 820, 528 842 L 350 842 C 340 842, 338 798, 350 798 Z" fill="#3d4463"></path>')
a('<path d="M 494 830 L 528 830 L 526 962 L 496 962 Z" fill="#3d4463"></path>')
a('<path d="M 490 958 L 544 958 C 558 958, 562 976, 550 978 L 490 978 Z" fill="#2b2e35"></path>')
a('<path d="M 398 560 L 432 560 L 434 600 L 396 600 Z" fill="#d9a27c"></path>')
a('<path d="M 350 814 L 356 630 C 356 608, 370 596, 390 596 L 414 596 C 436 598, 446 612, 448 634 L 452 740 L 446 814 Z" fill="#4f6b5c"></path>')
a('<path d="M 392 592 C 402 602, 426 604, 440 594 L 438 600 C 426 610, 404 608, 392 600 Z" fill="#eef1f7"></path>')
a(f'<g transform="rotate({HT} 418 578)"><g transform="translate(428 524)">')
a('<circle cx="0" cy="0" r="54" fill="#d9a27c"></circle>')
a('<path d="M 47 -14 C 56 -6, 64 6, 60 13 C 57 17, 51 17, 47 15 Z" fill="#d9a27c"></path>')
a('<path d="M 51 13 C 54 15, 57 15, 59 12" stroke="#b9805c" stroke-width="2.5" fill="none" stroke-linecap="round"></path>')
a('<path d="M 46 -24 C 40 -56, -10 -68, -42 -48 C -62 -32, -62 14, -50 36 C -44 46, -30 46, -24 36 C -20 20, -18 6, -14 -8 C -6 -22, 18 -26, 46 -24 Z" fill="#3a2a22"></path>')
a('<path d="M -40 -44 Q -49 -60 -43 -69 Q -33 -63 -24 -58 Q -24 -74 -12 -81 Q -5 -71 -2 -62 Q 8 -76 22 -77 Q 21 -67 20 -58 Q 34 -64 44 -61 Q 43 -51 40 -44 Q 48 -40 50 -38 Q 46 -32 40 -30 Z" fill="#3a2a22"></path>')
a('<path d="M -54 -24 Q -66 -29 -70 -23 Q -65 -13 -60 -6 Q -69 4 -66 11 Q -58 14 -54 16 Z" fill="#3a2a22"></path>')
a('<ellipse cx="0" cy="6" rx="9" ry="13" fill="#c98f6a"></ellipse>')
a('<path d="M 2 0 C -3 4, -3 10, 2 13" stroke="#a86f50" stroke-width="2" fill="none" stroke-linecap="round"></path>')
# brow raised a little higher than usual: mild surprise, still calm
a(f'<path d="M {lerp(30,29,BR):.1f} {lerp(-16,-21,BR):.1f} Q 40 {lerp(-23,-30,BR):.1f} {lerp(51,52,BR):.1f} {lerp(-19,-24,BR):.1f}" stroke="#3a2a22" stroke-width="3.5" fill="none" stroke-linecap="round"></path>')
a('<circle cx="42" cy="-2" r="3.5" fill="#2b2e35"></circle>')
a('<path d="M 39 32 Q 45 35 51 32" stroke="#a86f50" stroke-width="3" fill="none" stroke-linecap="round"></path>')
a('</g></g>')
# upper arm (sleeve), elbow down near the desk
a('<path d="M 388 602 C 408 598, 422 610, 424 630 L 432 696 L 406 704 L 378 632 C 375 616, 378 604, 388 602 Z" fill="#435c4f"></path>')

# ---- desk, seen a little from above so the papers lie on it ----
a('<path d="M 486 676 L 1080 676 L 1080 744 L 470 744 Z" fill="#6b5240"></path>')   # top surface
a('<rect x="470" y="744" width="610" height="16" fill="#5b4636"></rect>')            # front edge
a('<rect x="476" y="760" width="604" height="50" fill="#4a3a30"></rect>')            # body
a('<rect x="482" y="810" width="16" height="176" fill="#4a3a30"></rect>')
a('<rect x="1050" y="810" width="16" height="176" fill="#4a3a30"></rect>')

# ---- computer (reference group), smaller, pushed to the back right of the desk ----
a('<g transform="translate(796 686) scale(0.6) translate(-590 -715)">')
a('<path d="M 760 668 L 820 668 L 832 712 L 748 712 Z" fill="#a7abb3"></path>')
a('<rect x="736" y="708" width="108" height="7" rx="3" fill="#c9d1ea"></rect>')
a('<rect x="590" y="380" width="400" height="290" rx="12" fill="#eef1f7"></rect>')
a('<path d="M 590 620 L 990 620 L 990 658 C 990 665, 984 670, 977 670 L 603 670 C 596 670, 590 665, 590 658 Z" fill="#6b7fa8"></path>')
a(screen)
a('</g>')
# keyboard pushed aside, at the back of the desk
a('<path d="M 900 694 L 1010 694 L 1016 706 L 894 706 Z" fill="#eef1f7"></path>')
a('<path d="M 894 706 L 1016 706 L 1016 710 L 894 710 Z" fill="#c9d1ea"></path>')

# ---- the neat, untouched stack of pages in front of the man ----
def sheet(x, y, w=118, d=40, sk=10, fill='#fbfaf6'):
    return f'<path d="M {x+sk} {y} L {x+sk+w} {y} L {x+w} {y+d} L {x} {y+d} Z" fill="{fill}"></path>'
for i in range(6):
    yy = 700 - i * 3
    a(sheet(486 + (i % 2), yy + 3, fill='#d8cfc0'))   # sheet edges
    a(sheet(486 + (i % 2), yy))
# printed text lines, oriented for the man: the top of each page points away from him (to the right),
# so the lines run across the desk's depth, starting on his left (the back edge)
def lines(x, y, w, d, sk, us, lens, head=True, hl=None):
    P = lambda u, v: (x + sk * (1 - v) + u * w, y + v * d)
    o = []
    if head:
        (x0, y0), (x1, y1) = P(0.9, 0.2), P(0.9, 0.55)
        o.append(f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="#3d4463" stroke-width="3.4" stroke-linecap="round"></path>')
    for u, L in zip(us, lens):
        (x0, y0), (x1, y1) = P(u, 0.14), P(u, 0.14 + 0.72 * L)
        o.append(f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="#9aa3b8" stroke-width="2.6" stroke-linecap="round"></path>')
    if hl:
        u, v0, v1 = hl
        (x0, y0), (x1, y1) = P(u, v0), P(u, v1)
        o.append(f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="#f2b632" stroke-width="5" stroke-linecap="round" opacity="0.75"></path>')
    return o

# ---- his red-pen edits ----
RED = '#d0453a'
def edits(x, y, w, d, sk, items, prog=None):
    P = lambda u, v: (x + sk * (1 - v) + u * w, y + v * d)
    ang = math.degrees(math.atan2(d, -sk))
    o = []
    for idx, it in enumerate(items):
        pr = 1 if prog is None else max(0, min(1, prog - idx))
        if pr <= 0: continue
        n0 = len(o)
        k = it[0]
        if k == 'strike':           # a line struck through
            _, u, v0, v1 = it
            (x0, y0), (x1, y1) = P(u + 0.004, v0), P(u + 0.004, v1)
            o.append(f'<path d="M {x0:.1f} {y0:.1f} L {x1:.1f} {y1:.1f}" stroke="{RED}" stroke-width="2.4" stroke-linecap="round"></path>')
        elif k == 'circle':         # a word circled
            _, u, v = it
            cx, cy = P(u, v)
            o.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="7" ry="3.6" fill="none" stroke="{RED}" stroke-width="1.8" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})"></ellipse>')
        elif k == 'caret':          # an insertion mark in the margin
            _, u = it
            (ax, ay), (bx, by), (cx, cy) = P(u + 0.03, 0.02), P(u, 0.1), P(u - 0.03, 0.02)
            o.append(f'<path d="M {ax:.1f} {ay:.1f} L {bx:.1f} {by:.1f} L {cx:.1f} {cy:.1f}" stroke="{RED}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
        elif k == 'squiggle':       # a wavy underline
            _, u, v0, v1 = it
            pts = []
            n = 6
            for i in range(n + 1):
                vv = v0 + (v1 - v0) * i / n
                px, py = P(u - 0.022 + (0.012 if i % 2 else -0.012), vv)
                pts.append(f'{px:.1f} {py:.1f}')
            o.append(f'<path d="M {" L ".join(pts)}" stroke="{RED}" stroke-width="1.8" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
        elif k == 'tick':           # a check mark
            _, u, v = it
            (ax, ay), (bx, by), (cx, cy) = P(u + 0.02, v - 0.05), P(u - 0.01, v), P(u + 0.06, v + 0.1)
            o.append(f'<path d="M {ax:.1f} {ay:.1f} L {bx:.1f} {by:.1f} L {cx:.1f} {cy:.1f}" stroke="{RED}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
        if pr < 1:
            o[n0] = o[n0].replace('></', f' pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="{1-pr:.3f}"></', 1)
    return o
US = [0.8 - 0.06 * i for i in range(12)]
LENS = [1, 0.9, 1, 0.75, 1, 0.95, 0.6, 1, 0.85, 1, 0.9, 0.5]
for o in lines(486, 685, 118, 40, 10, US, LENS): a(o)
for o in edits(486, 685, 118, 40, 10, [('tick', 0.9, 0.7), ('strike', 0.74, 0.3, 0.62), ('caret', 0.68),
                                        ('circle', 0.62, 0.5), ('squiggle', 0.56, 0.2, 0.6), ('strike', 0.5, 0.14, 0.45)], MK): a(o)

# ---- the half-shredded sheet under the bird ----
# left part intact with printed lines, right part bitten away in ragged scallops, with a couple of holes
TEAR = "L 655 724 L 662 721 L 664 714 L 672 713 L 676 706 L 686 705 L 690 699 L 700 700 L 705 695 Z" if TORN else "L 668 696 Z"
a(f'<path d="M 712 696 L 806 696 L 812 732 C 806 738, 800 734, 796 742 C 788 750, 780 740, 772 746 '
  'C 766 736, 756 734, 750 742 C 744 750, 734 748, 732 738 C 726 728, 714 730, 710 740 C 704 750, 694 750, 690 742 '
  f'C 684 734, 674 736, 670 744 C 664 734, 652 738, 650 730 {TEAR}" fill="#fbfaf6"></path>')
a(f'<clipPath id="qcSheet"><path d="M 712 696 L 806 696 L 812 732 L 650 732 {TEAR}"></path></clipPath>')
a('<g clip-path="url(#qcSheet)">')
for o in lines(650, 696, 156, 48, 18, [0.8 - 0.055 * i for i in range(14)], LENS + [1, 0.8]): a(o)
SU = [0.8 - 0.055 * i for i in range(14)]
for o in edits(650, 696, 156, 48, 18, [('strike', SU[0], 0.2, 0.7), ('caret', SU[1]), ('circle', SU[2], 0.45), ('squiggle', SU[3], 0.2, 0.7),
    ('strike', SU[4], 0.14, 0.6), ('circle', SU[5], 0.3), ('strike', SU[6], 0.3, 0.8), ('caret', SU[7]), ('squiggle', SU[8], 0.14, 0.62),
    ('circle', SU[9], 0.55), ('strike', SU[10], 0.14, 0.7), ('caret', SU[11]), ('circle', SU[11], 0.35), ('strike', SU[12], 0.2, 0.75),
    ('squiggle', SU[13], 0.14, 0.5), ('tick', 0.06, 0.82)]): a(o)
a('</g>')

# ---- the half-eaten sticky-note pad (the source of the colour) ----
a('<path d="M 860 714 L 910 714 L 906 736 L 854 736 Z" fill="#d8b878"></path>')
a('<path d="M 860 710 L 910 710 C 906 716, 912 720, 906 724 C 902 728, 908 732, 902 734 L 854 734 Z" fill="#f2b632"></path>')

# ---- confetti: small paper bits, colourful (never grey), on the desk and drifting down ----
random.seed(SEED)
COLS = ['#c9673f', '#f2b632', '#6b7fa8', '#4f6b5c', '#8c6b8f', '#8fc7ee', '#e0525a', '#fbfaf6', '#f2b632', '#fbfaf6']
def bit(cx, cy, s, ang, col):
    w, h = s, s * random.uniform(0.45, 0.8)
    pts = [(-w/2, -h/2), (w/2, -h/2 + random.uniform(-1.5, 1.5)), (w/2 - random.uniform(0, 2), h/2), (-w/2, h/2)]
    r = math.radians(ang)
    P = ' '.join(f'{cx + px*math.cos(r) - py*math.sin(r):.1f},{cy + px*math.sin(r) + py*math.cos(r):.1f}' for px, py in pts)
    return f'<polygon points="{P}" fill="{col}"></polygon>'
desk_bits = []
tries = 0
while len(desk_bits) < 48 and tries < 2000:
    tries += 1
    x = random.uniform(636, 905); y = random.uniform(688, 742)
    if 800 < x < 880 and y < 712: continue          # keep the computer stand clear
    if 650 < x < 812 and 696 < y < 726 and random.random() < 0.75: continue   # sheet stays readable
    desk_bits.append((x, y))
for x, y in desk_bits:
    a(bit(x, y, random.uniform(8, 13), random.uniform(-25, 25), random.choice(COLS)))
# a few bits tumbling off the front edge of the desk and lying on the floor (clear of the caption)
for (x, y) in [(520, 1010), (560, 1030), (600, 1016), (544, 1046), (616, 1050)]:   # the animation keeps only the bits already on the floor
    a(bit(x, y, random.uniform(8, 12), random.uniform(-60, 60), random.choice(COLS)))

# ---- shreds of the scrap she chews: white paper with a red fleck ----
def shred(x, y, rot, sz):
    w, h = 9 * sz, 6 * sz
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">'
            f'<path d="M {-w/2:.1f} {-h/2:.1f} L {w/2:.1f} {-h/2+1:.1f} L {w/2-1:.1f} {h/2:.1f} L {-w/2+1:.1f} {h/2-1:.1f} Z" fill="#fbfaf6"></path>'
            f'<path d="M {-w/3:.1f} 0 L {w/4:.1f} {-h/6:.1f}" stroke="{RED}" stroke-width="1.6" stroke-linecap="round"></path></g>')
for x, y, r, z in LAND: a(shred(x, y, r, z))

# ---- the man's forearm, raised, pen paused mid-air over the stack ----
a(f'<path d="M 420 694 L {546+PDX:.1f} {650+PDY:.1f}" stroke="#435c4f" stroke-width="22" fill="none" stroke-linecap="round"></path>')
a(f'<g transform="translate({PDX:.1f} {PDY:.1f})">')
a('<path d="M 546 618 L 574 670" stroke="#c9473a" stroke-width="5" stroke-linecap="round"></path>')   # pen, top end sticking up behind the hand
a('<path d="M 570 663 L 576 674" stroke="#a8362c" stroke-width="3.5" stroke-linecap="round"></path>')  # nib
a('<ellipse cx="554" cy="648" rx="14" ry="12" fill="#d9a27c"></ellipse>')                               # fist
a('<path d="M 552 640 C 560 640, 566 648, 568 660" stroke="#d9a27c" stroke-width="7" fill="none" stroke-linecap="round"></path>')  # index finger along the pen
a('<ellipse cx="558" cy="638" rx="6" ry="4.5" fill="#d9a27c" transform="rotate(30 558 638)"></ellipse>')  # thumb on the far side
a('<path d="M 548 656 C 552 660, 558 660, 562 656" stroke="#b9805c" stroke-width="2" fill="none" stroke-linecap="round"></path>')  # curled fingers
a('</g>')

# ---- the cockatiel: reference drawing at 50%, mirrored to face the man, in reading glasses ----
a(f'<g transform="translate({BX} {BY}) scale(-0.5 0.5) translate(-276 -905)">')
a(f'<g transform="rotate({L} 276 905)">')
a('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
a('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
a('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
a('<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>')
a('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
a('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
a('</g>')
# feet stay flat on the paper
a('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
a('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
a(f'<g transform="rotate({L} 276 905)"><g transform="translate({HDX:.1f} {HDY:.1f}) rotate({H - L} 310 645)">')
a('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
a('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
a('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
a('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
# pleased: blush and the upturned crease at the beak corner
a(f'<ellipse cx="330" cy="676" rx="15" ry="9" fill="#f2a7a0" opacity="{0.7*SM:.2f}"></ellipse>')
# diligent: dot eye under a gently raised brow, tiny reading glasses
a('<circle cx="342" cy="642" r="12" fill="#2b2e35"></circle>')
a('<circle cx="346" cy="637" r="4" fill="#ffffff"></circle>')
a('<path d="M 318 610 Q 334 598 354 604" stroke="#8a8f98" stroke-width="7" fill="none" stroke-linecap="round"></path>')
a('<circle cx="342" cy="642" r="23" fill="#c9d1ea" opacity="0.3"></circle>')
a('<circle cx="342" cy="642" r="23" stroke="#2b2e35" stroke-width="5" fill="none"></circle>')
a('<path d="M 319 638 L 278 626" stroke="#2b2e35" stroke-width="4" stroke-linecap="round"></path>')
# the scrap in her beak: the torn-off corner of her page, hanging below the beak, with his red marks on it
if SC > 0.01:
    a(f'<g transform="translate(372 668) scale({SC:.3f}) translate(-372 -668)">')
    a('<path d="M 366 664 L 420 670 C 424 680, 418 688, 424 696 C 418 704, 424 712, 416 720 C 408 716, 402 724, 394 718 '
      'C 386 724, 380 716, 372 720 C 368 708, 362 700, 364 690 Z" fill="#fbfaf6" transform="rotate(-8 390 690)"></path>')
    a('<rect x="372" y="684" width="38" height="5" rx="2.5" fill="#9aa3b8" transform="rotate(-6 390 690)"></rect>')
    a('<rect x="372" y="698" width="30" height="5" rx="2.5" fill="#9aa3b8" transform="rotate(-6 390 690)"></rect>')
    a('<g transform="rotate(-6 390 690)">')
    a(f'<path d="M 368 686 L 414 682" stroke="{RED}" stroke-width="4.5" stroke-linecap="round"></path>')
    a(f'<ellipse cx="387" cy="700" rx="17" ry="8" fill="none" stroke="{RED}" stroke-width="3.5"></ellipse>')
    a(f'<path d="M 404 712 L 410 702 L 416 712" stroke="{RED}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
    a('</g>')
    a('</g>')
a('<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>')
a(f'<path d="M 358 663 Q 350 665 345 656" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="{SM:.2f}"></path>')
a('</g></g>')
a('</g>')
for x, y, r, z in FALL: a(shred(x, y, r, z))
if QM > 0.01:
    sc = 0.6 + 0.4 * QM + 0.12 * math.sin(math.pi * min(1, QM))
    a(f'<g transform="translate(486 452) scale({sc:.3f})" opacity="{min(1, QM*1.4):.2f}"><text x="0" y="0" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="40" fill="#262b40">?</text></g>')
a('</g>')

P = out
if __name__ == '__main__':
    open(os.path.join(D, 'inner.svg'), 'w').write('\n'.join(out))
    print('wrote inner.svg')
