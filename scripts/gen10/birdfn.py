import math
def bird(lean=LEAN, hr=HR, hx=HXo, hy=HYo, beak=1.0, shriek=True, crest_up=1.0, eye='dot'):
    B = []; b = B.append
    b(f'<g transform="rotate({lean} 276 905)">')
    b('<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>')
    b('<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>')
    b('<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>')
    b('<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>')
    # neck stretched toward the head
    b(f'</g>')
    # neck: a grey bridge from shoulders to the thrust head
    hcx, hcy = 310 + hx, 645 + hy
    # where the head sits after the body lean: rotate the head centre with the body, then thrust
    th = math.radians(lean)
    vx, vy = 310 - 276, 645 - 905
    rx_, ry_ = 276 + vx*math.cos(th) - vy*math.sin(th), 905 + vx*math.sin(th) + vy*math.cos(th)
    HX, HY = rx_ + hx, ry_ + hy
    b(f'<g transform="rotate({lean} 276 905)">')
    b('<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>')
    b('<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>')
    b('</g>')
    b('<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    b('<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    # neck: grey, from the top of the leaning body up into the head
    tx, ty = 276 + (291-276)*math.cos(th) - (664-905)*math.sin(th), 905 + (291-276)*math.sin(th) + (664-905)*math.cos(th)
    mx, my = (tx + HX) / 2, (ty + HY) / 2 + 8
    ang = math.degrees(math.atan2(HY - ty, HX - tx))
    nl = math.hypot(HX - tx, HY - ty)
    b(f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{nl/2+30:.1f}" ry="46" fill="#8a8f98" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
    b(f'<ellipse cx="{mx+6:.1f}" cy="{my+14:.1f}" rx="{nl/2+10:.1f}" ry="30" fill="#a7abb3" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})"></ellipse>')
    # head group, centred on (310, 645) in its own frame
    b(f'<g transform="translate({HX-310:.1f} {HY-645:.1f}) rotate({hr} 310 645)">')
    # crest straight up (alarm): the three feathers turned upright and a little longer
    cr = 28 * crest_up
    b(f'<g transform="rotate({cr:.1f} 310 645) translate(310 645) scale({1+0.12*crest_up:.3f}) translate(-310 -645)">')
    b('<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>')
    b('<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>')
    b('<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>')
    b('</g>')
    b('<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>')
    # beak, opened by `beak` (0 closed .. 1 wide): the reference beak, split at the gape
    o = beak
    if o > 0.05:
        b(f'<path d="M 354 654 L {376+2*o:.1f} {664+2*o:.1f} L {380+2*o:.1f} {680+18*o:.1f} L 352 {672+8*o:.1f} Z" fill="#4a2f35"></path>')
        b(f'<ellipse cx="{368+4*o:.1f}" cy="{676+8*o:.1f}" rx="{12*o:.1f}" ry="{5*o:.1f}" fill="#c98a8a"></ellipse>')
    b(f'<g transform="rotate({20*o:.1f} 356 668)"><path d="M 352 668 C 366 674, 380 682, 390 688 C 380 696, 364 690, 350 680 Z" fill="#8a807c"></path></g>')
    b(f'<g transform="rotate({-14*o:.1f} 358 652)"><path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path></g>')
    # eye: wide-awake dot with a highlight, under a raised curved brow
    if eye == 'dot':
        b('<circle cx="330" cy="636" r="7" fill="#2b2e35"></circle><circle cx="332.5" cy="633.5" r="2.2" fill="#ffffff"></circle>')
        b('<path d="M 316 616 Q 330 606 344 614" stroke="#c3c6cb" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    else:  # happy closed eye (arch)
        b('<path d="M 318 640 Q 330 626 342 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>')
    if shriek:
        L = []
        for ang, r0, r1 in [(-60, 88, 120), (-25, 94, 132), (12, 100, 140), (45, 92, 126), (150, 86, 114), (185, 88, 118), (215, 86, 112)]:
            t = math.radians(ang)
            L.append(f'M {310+r0*math.cos(t):.0f} {645+r0*math.sin(t):.0f} L {310+r1*math.cos(t):.0f} {645+r1*math.sin(t):.0f}')
        b(f'<path d="{" ".join(L)}" stroke="#f2b632" stroke-width="11" stroke-linecap="round" fill="none"></path>')
    b('</g>')
    return "".join(B), (HX, HY)

