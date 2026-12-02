# "Tiny bird. Total bliss." animated: the still's scene (gen3/scritch.py) with every moving part driven by a
# settings dict p (see frames.py). build(p) returns the SVG's inner elements for one frame.
# build(STILL) reproduces gen3/inner.svg exactly.
import math
SRC = open('/home/claude/gen3/scritch.py').read().split("open('/home/claude/gen3/inner.svg'")[0]
_ns = {}; exec(SRC, _ns)
BASE = _ns['P']; heart = _ns['heart']
def find(key):
    return next(i for i, e in enumerate(BASE) if key in e)
I_FARARM = find('M 450 400 L 506 460')
I_GEYE = find('<circle cx="474" cy="302"'); I_GLID = I_GEYE + 1
I_SMILE = find('M 474 331 Q 481 337')
I_BIRD = find('translate(422 71.5) scale(0.5)')
I_HAND = find('cx="594" cy="414"')          # palm, then three fingertips
I_HEARTS = I_HAND + 4                         # three hearts, then the girl's closing </g>

# the bird: body and head as in the still, with the head transform, crest, eye, blush and crease as settings
BODY = '''<g transform="rotate({BL:.2f} 276 905)">
<path d="M 232 868 L 128 1060 L 172 1068 L 270 880 Z" fill="#7b8089"></path>
<path d="M 250 872 L 178 1072 L 214 1074 L 284 880 Z" fill="#9ba0a8"></path>
<ellipse cx="260" cy="780" rx="85" ry="120" fill="#8a8f98" transform="rotate(-15 260 780)"></ellipse>
<ellipse cx="292" cy="800" rx="55" ry="95" fill="#a7abb3" transform="rotate(-15 292 800)"></ellipse>
<path d="M 222 690 C 168 740, 168 850, 214 902 C 252 880, 282 800, 272 720 Z" fill="#6e737c"></path>
<path d="M 206 760 C 196 800, 206 842, 220 862 C 236 832, 242 792, 236 760 Z" fill="#f1f1ee"></path>
<ellipse cx="258" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
<ellipse cx="294" cy="902" rx="15" ry="8" fill="#b9a7a0"></ellipse>
</g>'''
CREST = '''<path d="M 292 596 C 260 560, 230 530, 204 515 C 240 530, 276 560, 306 594 Z" fill="#c3c6cb"></path>
<path d="M 300 590 C 280 540, 260 500, 234 470 C 262 495, 292 535, 318 588 Z" fill="#ecece8"></path>
<path d="M 312 588 C 300 540, 290 505, 275 480 C 300 505, 318 545, 330 590 Z" fill="#d4d6d9"></path>'''
EYES = {
    'happy': '<path d="M 318 644 Q 334 628 350 644" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>',
    'dot': '<circle cx="334" cy="638" r="7" fill="#2b2e35"></circle><circle cx="336.5" cy="635.5" r="2.2" fill="#ffffff"></circle>',
    'shut': '<path d="M 320 640 Q 334 646 348 640" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"></path>',
}
STILL = dict(BL=20, TX=76, TY=128, HR=62, CREST=0, EYE='happy', BLUSH=1, HAND=(0, 0), FING=(0, 0, 0),
             HEARTS=[(664, 400, 0.75, 1), (704, 350, 1.05, 1), (752, 290, 1.4, 1)], SMILE=0, GBLINK=False, ELB=(0, 0))

def head_centre(TX, TY):
    # the head centre (310, 645 in the head's frame) in the girl's frame
    return 422 + (310 + TX) * 0.5, 71.5 + (645 + TY) * 0.5
# where the girl's fingertips touch the back of the head, in the head's own frame (from the still)
_c = math.radians(-62); _vx, _vy = -36, -54
CONTACT = (_vx * math.cos(_c) - _vy * math.sin(_c), _vx * math.sin(_c) + _vy * math.cos(_c))
def contact(TX, TY, HR):
    # the still's fingertip offset from the head centre (-36, -54 in the bird's frame: top and back of the head),
    # turned only partly with the head so the hand stays on top of her head when she is upright
    a = math.radians(0.4 * (HR - 62)); cx, cy = head_centre(TX, TY)
    x, y = -36, -54
    return cx + 0.5 * (x * math.cos(a) - y * math.sin(a)), cy + 0.5 * (x * math.sin(a) + y * math.cos(a))
HAND0 = contact(76, 128, 62)                  # = (597, 431), the middle fingertip in the still

def bird(p):
    o = '<g transform="translate(422 71.5) scale(0.5)">\n' + BODY.format(BL=p['BL']) + '\n'
    o += f'<g transform="translate({p["TX"]:.2f} {p["TY"]:.2f}) rotate({p["HR"]:.2f} 310 645)">\n'
    cr = p['CREST']
    o += (f'<g transform="rotate({cr:.2f} 306 596)">' + CREST + '</g>\n') if abs(cr) > 0.01 else CREST + '\n'
    o += '<circle cx="310" cy="645" r="62" fill="#f4f4f2"></circle>\n' + EYES[p['EYE']] + '\n'
    b = p['BLUSH']
    if b > 0.01:
        o += f'<ellipse cx="330" cy="668" rx="13" ry="8" fill="#f2a7a0" opacity="{0.7*b:.2f}"></ellipse>\n'
    o += '<path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"></path>\n'
    if b > 0.01:
        o += f'<path d="M 360 664 Q 352 668 345 660" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"' + (f' opacity="{b:.2f}"' if b < 0.99 else '') + '></path>\n'
    return o + '</g>\n</g>'

def build(p):
    P = list(BASE)
    if p is STILL:
        pass
    hx, hy = p['HAND']                          # offset of the whole hand from the still
    ex, ey = p['ELB']
    P[I_FARARM] = (f'<path d="M 450 400 L {506+ex:.1f} {460+ey:.1f} L {586+hx:.1f} {418+hy:.1f}" stroke="#9a5940" stroke-width="26" '
                   'fill="none" stroke-linecap="round" stroke-linejoin="round"></path>') if (hx, hy, ex, ey) != (0, 0, 0, 0) else BASE[I_FARARM]
    if p['GBLINK']:
        P[I_GEYE] = '<path d="M 469 302 Q 474 305 480 302" stroke="#2b2e35" stroke-width="2.4" fill="none" stroke-linecap="round"></path>'
        P[I_GLID] = ''
    sm = p['SMILE']
    if sm:
        P[I_SMILE] = f'<path d="M {474-sm:.1f} {331-0.3*sm:.1f} Q 481 {337+1.5*sm:.1f} {489+0.6*sm:.1f} {330-0.8*sm:.1f}" stroke="#c0705a" stroke-width="3" fill="none" stroke-linecap="round"></path>'
    P[I_BIRD] = bird(p) if p is not STILL else BASE[I_BIRD]
    if (hx, hy) != (0, 0) or any(p['FING']):
        P[I_HAND] = f'<ellipse cx="{594+hx:.1f}" cy="{414+hy:.1f}" rx="16" ry="12" fill="#f1c7a5"></ellipse>'
        for k, (x, y) in enumerate([(586, 427), (597, 431), (608, 428)]):
            P[I_HAND + 1 + k] = f'<ellipse cx="{x+hx:.1f}" cy="{y+hy+p["FING"][k]:.1f}" rx="5.5" ry="9" fill="#f1c7a5"></ellipse>'
    if p is not STILL:
        hs = []
        for (x, y, s, op) in p['HEARTS']:
            if op <= 0.01 or s <= 0.01: continue
            h = heart(round(x, 1), round(y, 1), s)
            hs.append(h if op >= 0.99 else f'<g opacity="{op:.2f}">{h}</g>')
        P[I_HEARTS:I_HEARTS + 3] = ["\n".join(hs)]
    return "\n".join(e for e in P if e != '')
