# "Tiny bird. Mighty dreams." (revisited) animated scene, adapted from anim1 to the gen8 office.
# build(p) returns the inner SVG for one frame. With p = {} it reproduces the still exactly
# (the static room is cut straight out of gen8/inner.svg, the still of canonical image #8).
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_still = open(os.path.join(HERE, 'still_inner.svg')).read()
ROOM = _still[:_still.index('<g transform="translate(664.0 236.0)')]     # defs, floor, window, shelf, lamp glow, chair, desk, computer, mug, lamp
DREAM_T = 'translate(664 236) scale(0.72) translate(-700 -320)'   # the dream's place in the revisited office
BIRD_T = 'translate(99.4 -15) scale(0.6)'                          # her place: feet on the office chair at (265, 528)

RING = '''<circle cx="1000" cy="320" r="55"></circle><circle cx="960" cy="430" r="58"></circle><circle cx="850" cy="511" r="60"></circle>
<circle cx="700" cy="540" r="58"></circle><circle cx="550" cy="511" r="60"></circle><circle cx="440" cy="430" r="55"></circle>
<circle cx="400" cy="320" r="55"></circle><circle cx="440" cy="210" r="58"></circle><circle cx="550" cy="129" r="60"></circle>
<circle cx="700" cy="100" r="58"></circle><circle cx="850" cy="129" r="60"></circle><circle cx="960" cy="210" r="56"></circle>'''
TRAIL = [(333, 320, 6), (357, 292, 9.5), (389, 260, 14)]   # nearest her head first

SKY = '''<rect x="380" y="90" width="640" height="470" fill="url(#dawn)"></rect>
<circle cx="840" cy="420" r="52" fill="#fff0c9"></circle>
<path d="M 380 470 L 470 380 L 520 420 L 610 330 L 700 430 L 760 390 L 850 460 L 920 360 L 1020 450 L 1020 560 L 380 560 Z" fill="#7d8aa6"></path>
<path d="M 470 380 L 500 405 L 487 410 L 470 398 L 452 412 Z M 610 330 L 650 375 L 630 372 L 612 360 L 590 372 L 575 368 Z M 920 360 L 955 392 L 935 390 L 920 380 L 902 392 L 890 388 Z" fill="#ffffff"></path>
<path d="M 380 520 L 480 450 L 560 500 L 660 440 L 760 510 L 860 455 L 1020 530 L 1020 560 L 380 560 Z" fill="#4d5a78"></path>'''
CLOUD1 = '<path d="M 520 170 C 540 150, 580 150, 595 168 C 615 160, 640 172, 635 188 L 515 188 Z" fill="#ffffff" opacity="0.85"></path>'
CLOUD2 = '<path d="M 860 200 C 875 185, 905 185, 915 200 C 930 195, 948 205, 944 216 L 856 216 Z" fill="#ffffff" opacity="0.85"></path>'

WING_L = '''<path d="M 680 285 C 620 250, 540 220, 450 215 L 470 232 L 445 240 L 475 252 L 452 262 L 485 270 L 466 282 C 540 290, 610 305, 675 318 Z" fill="#3d2a1e"></path>
<path d="M 600 270 C 560 258, 520 250, 490 248" stroke="#5a412f" stroke-width="3" fill="none" stroke-linecap="round"></path>
<path d="M 664 292 C 632 270, 600 256, 566 250 C 596 266, 628 282, 658 304 Z" fill="#f1f1ee"></path>'''
WING_R = '''<path d="M 720 285 C 780 250, 860 220, 950 215 L 930 232 L 955 240 L 925 252 L 948 262 L 915 270 L 934 282 C 860 290, 790 305, 725 318 Z" fill="#3d2a1e"></path>
<path d="M 800 270 C 840 258, 880 250, 910 248" stroke="#5a412f" stroke-width="3" fill="none" stroke-linecap="round"></path>
<path d="M 736 292 C 768 270, 800 256, 834 250 C 804 266, 772 282, 742 304 Z" fill="#f1f1ee"></path>'''
E_TAIL = '''<path d="M 690 400 L 668 486 L 686 489 L 702 404 Z" fill="#7b8089"></path>
<path d="M 702 402 L 704 492 L 721 490 L 714 400 Z" fill="#9ba0a8"></path>
<path d="M 682 355 L 718 355 L 736 410 L 700 422 L 664 410 Z" fill="#fafafa"></path>'''
E_BODY = '''<ellipse cx="700" cy="315" rx="33" ry="60" fill="#3d2a1e"></ellipse>
<path d="M 685 370 L 680 388 M 692 372 L 690 390 M 708 372 L 710 390 M 715 370 L 720 388" stroke="#f2b632" stroke-width="5" stroke-linecap="round"></path>'''
CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>'''
E_NECK = '<ellipse cx="700" cy="278" rx="31" ry="22" fill="#ffffff"></ellipse>'
E_HEAD_CIRCLE = '<circle cx="700" cy="252" r="30" fill="#ffffff"></circle>'
E_BEAK = '<path d="M 722 246 C 746 243, 760 257, 753 274 C 747 267, 739 265, 726 267 Z" fill="#f2b632"></path>'
E_JAW = '<path d="M 726 264 C 736 266, 744 270, 750 276 C 742 279, 732 277, 724 272 Z" fill="#d99a22"></path>'
E_MOUTH = '<path d="M 724 262 L 752 270 L 726 272 Z" fill="#5a2a1e"></path>'
E_EYE = '''<circle cx="713" cy="245" r="4.5" fill="#2b1d12"></circle>
<path d="M 704 237 L 722 240" stroke="#9a8f8c" stroke-width="3" stroke-linecap="round"></path>'''

B_TAIL = '''<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>'''
B_BODY = '''<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>'''
B_WING = '''<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>'''
B_HEAD = '''<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>
<path d="M 314 640 Q 330 652 346 640" stroke="#2b2e35" stroke-width="4" fill="none" stroke-linecap="round"></path>'''
B_BEAK = '<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>'
B_JAW = '<path d="M 358 664 C 366 668, 373 674, 377 682 C 369 681, 361 674, 356 668 Z" fill="#857a77"></path>'
B_MOUTH = '<path d="M 356 660 L 384 672 L 360 670 Z" fill="#5a4a48"></path>'
B_SMILE = '''<ellipse cx="340" cy="670" rx="14" ry="8" fill="#f2a7a0" opacity="{a:.3f}"></ellipse>
<path d="M 357 663 Q 350 662 346 654" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round" opacity="{b:.3f}"></path>'''
ZZZ = [(199, 336, 24, 'z'), (157, 258, 31, 'z'), (99, 210, 40, 'Z')]


def g(v, k, d=0.0):
    return float(v.get(k, d))


def build(p=None):
    p = p or {}
    o = [ROOM]
    # ---- the bubble: trail circles pop one by one, then the big bubble puffs open ----
    o.append('<g fill="#eef1f7">')
    for i, (x, y, r) in enumerate(TRAIL):
        s = g(p, f'T{i}', 1)
        if s > 0.001:
            o.append(f'<circle cx="{x}" cy="{y}" r="{r * s:.2f}"></circle>')
    o.append('</g>')
    bs = g(p, 'BS', 1)
    if bs > 0.001:
        o.append(f'<g transform="{DREAM_T}"><g transform="translate(700 320) scale({bs:.4f}) translate(-700 -320)">')
        o.append(f'<g fill="#eef1f7">{RING}</g>')
        o.append('<g clip-path="url(#dream)">')
        o.append(SKY)
        cx = g(p, 'CX')
        o.append(f'<g transform="translate({cx:.2f} 0)">{CLOUD1}</g><g transform="translate({cx * 0.6:.2f} 0)">{CLOUD2}</g>')
        # the eagle
        ex, ey, eb = g(p, 'EX'), g(p, 'EY'), g(p, 'EB')
        wl = g(p, 'WA')            # wing angle, + = tips up
        ht, ob = g(p, 'HT'), g(p, 'OB')   # head tilt (- = thrown back), beak open 0..1
        o.append(f'<g transform="translate({ex:.2f} {ey:.2f}) rotate({eb:.2f} 700 300)">')
        o.append(f'<g transform="rotate({wl:.2f} 684 296)">{WING_L}</g>')
        o.append(f'<g transform="rotate({-wl:.2f} 716 296)">{WING_R}</g>')
        o.append(E_TAIL + E_BODY)
        o.append(f'<g transform="rotate({ht:.2f} 700 272)">')
        o.append(f'<g transform="translate(700 252) scale(0.72) translate(-310 -645)">{CREST}</g>')
        o.append(E_NECK + E_HEAD_CIRCLE)
        if ob > 0.01:
            o.append(E_MOUTH)
            o.append(f'<g transform="rotate({26 * ob:.2f} 724 266)">{E_JAW}</g>')
            o.append(f'<g transform="rotate({-10 * ob:.2f} 724 256)">{E_BEAK}</g>')
        else:
            o.append(E_BEAK)
        o.append(E_EYE + '</g></g>')
        o.append('</g></g></g>')
    # ---- the real cockatiel ----
    sw = g(p, 'SW')                      # sway around her feet, + = forward
    br = g(p, 'BR')                      # breathing, -1..1
    tw = g(p, 'TW')                      # wing twitch in degrees
    f1, f2 = g(p, 'F1'), g(p, 'F2')      # feet shuffle offsets
    pb = g(p, 'PB')                      # her beak parting (peep), 0..1
    sm = g(p, 'SM')                      # sleepy smile, 0..1
    o.append(f'<g transform="{BIRD_T}"><g transform="rotate({sw:.2f} 276 905)">')
    sy = 1 + 0.012 * br
    o.append(f'<g transform="translate(260 905) scale({1 + 0.006 * br:.5f} {sy:.5f}) translate(-260 -905)">')
    o.append(B_TAIL + B_BODY)
    o.append(f'<g transform="rotate({tw:.2f} 246 704)">{B_WING}</g>')
    o.append(CREST + B_HEAD)
    if pb > 0.01:
        o.append(B_MOUTH)
        o.append(f'<g transform="rotate({14 * pb:.2f} 358 662)">{B_JAW}</g>')
        o.append(f'<g transform="rotate({-5 * pb:.2f} 360 654)">{B_BEAK}</g>')
    else:
        o.append(B_BEAK)
    if sm > 0.01:
        o.append(B_SMILE.format(a=0.7 * sm, b=sm))
    o.append('</g>')
    o.append(f'<ellipse cx="{258 + f2:.2f}" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    o.append(f'<ellipse cx="{294 + f1:.2f}" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>')
    o.append('</g></g>')
    # ---- z z Z ----
    o.append('<g fill="#c9d1ea" font-family="Space Grotesk, sans-serif" font-weight="700">')
    for i, (x, y, fs, ch) in enumerate(ZZZ):
        a = g(p, f'Z{i}', 1)
        if a > 0.001:
            dy = 0.6 * g(p, f'ZD{i}')
            o.append(f'<text x="{x + dy:.2f}" y="{y + dy:.2f}" font-size="{fs}" opacity="{a:.3f}">{ch}</text>')
    o.append('</g>')
    return '\n'.join(o)


if __name__ == '__main__':
    open(os.path.join(HERE, 'inner.svg'), 'w').write(build())
