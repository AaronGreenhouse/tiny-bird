# "Tiny bird. Flock leader." (animated): builds one frame's SVG from per-frame settings.
# Executes gen16/scene.py once (with markers) to reuse the still's exact drawing, then redraws only what moves:
# the real bird, the chips she kicks up, the dream bubble (trail circles, opening) and each flock member.
import math, re
SRC = open('/home/claude/gen16/scene.py').read()
for key, mark in [("# ---------- the real bird", 'bird'), ("# chips kicked up", 'kick'), ("# ---------- dream bubble", 'bubble'),
                  ("# trail from her head", 'trail'), ("a('<g clip-path=\"url(#dream)\">')", 'dream'), ("FK = float", 'flock')]:
    assert SRC.count(key) == 1, key
    SRC = SRC.replace(key, f"a('<!--M:{mark}-->')\n" + key)
SRC = SRC.replace("open(os.path.join(HERE, 'inner.svg'), 'w').write('\\n'.join(P))", "")
NS = {'__file__': '/home/claude/gen16/scene.py'}
exec(SRC, NS)
P = NS['P']
def seg(a, b):
    i = P.index(f'<!--M:{a}-->'); j = P.index(f'<!--M:{b}-->') if b else len(P)
    return P[i+1:j]
ROOM = '\n'.join(P[:P.index('<!--M:bird-->')])
KICK = seg('kick', 'bubble')                 # the still's three kicked-up chips
BUB = seg('bubble', 'trail')                 # defs, '<g fill=#eef1f7>', ring circles, ellipse
TRAIL = seg('trail', 'dream')                # trail circles..., '</g>'
DREAM_BG = seg('dream', 'flock')             # '<g clip-path>', sky, sun, fence, shrubs, lawn, tufts
STILL_FLOCK = '\n'.join(seg('flock', None))
CX, CY, RX, RY = NS['CX'], NS['CY'], NS['RX'], NS['RY']
rot, TAIL, BODY, FEET, CREST, CROWN = NS['rot'], NS['TAIL'], NS['BODY'], NS['FEET'], NS['CREST'], NS['CROWN']
FLOCK = NS['flock']; hs = NS['hs']; FK = NS['FK']
BS, FX, FY, LEAN0, HR0, HO0 = NS['BS'], NS['FX'], NS['FY'], NS['LEAN'], NS['HR'], NS['HO']

def face(beak=0.0):
    """her happy face; beak 0..1 opens it (upper beak up 20°, lower beak down 30°, dark mouth, pink tongue)"""
    s = ['<circle cx="310" cy="645" r="62" fill="#f4f4f2"/>',
         '<path d="M 318 644 Q 334 628 350 644" stroke="#2b2e35" stroke-width="5" fill="none" stroke-linecap="round"/>',
         '<ellipse cx="330" cy="668" rx="13" ry="8" fill="#f2a7a0" opacity="0.7"/>']
    if beak > 0.01:
        s.append(f'<path d="M 357 656 L {380+6*beak:.1f} {664+4*beak:.1f} L {372:.1f} {680+16*beak:.1f} Z" fill="#4a2f35"/>')
        s.append(f'<ellipse cx="366" cy="{672+6*beak:.1f}" rx="7" ry="4" fill="#d98b95"/>')
        s.append(f'<g transform="rotate({30*beak:.1f} 358 662)"><path d="M 357 662 C 368 668, 378 676, 376 686 C 368 680, 360 672, 352 666 Z" fill="#8a807c"/></g>')
    s.append(f'<g transform="rotate({-20*beak:.1f} 358 656)"><path d="M 364 648 C 386 650, 394 668, 378 682 C 370 673, 362 665, 357 660 Z" fill="#9a8f8c"/></g>')
    if beak < 0.3:
        s.append('<path d="M 360 664 Q 352 668 345 660" stroke="#6e6460" stroke-width="3.5" fill="none" stroke-linecap="round"/>')
    return ''.join(s)

def call_marks(x, y, k, mirror):
    """two small pale sound arcs in front of a calling mouth (local frame of the head group)"""
    if k <= 0.01: return ''
    d = -1 if mirror else 1
    return (f'<g opacity="{min(1,k):.2f}" stroke="#ffffff" stroke-width="3.2" fill="none" stroke-linecap="round">'
            f'<path d="M {x+10*d} {y-10} q {7*d} 10 0 20"/><path d="M {x+20*d} {y-17} q {11*d} 17 0 34"/></g>')

def pecker(fx, fy, s, lean, head, headrot, mirror=False, head_svg=None, head_scale=1.0, crown=False,
           beak=0.0, crest=0.0, hop=0.0, mouth=0.0, marks=0.0):
    hx, hy = rot(310, 645, lean)
    ox, oy = rot(276+head[0], 905+head[1], lean); hx += ox-276; hy += oy-905
    m = 'scale(-1 1) ' if mirror else ''
    g = [f'<g transform="translate({fx:.1f} {fy-hop:.1f}) {m}scale({s:.3f}) translate(-276 -905)">']
    g.append(f'<g transform="rotate({lean} 276 905)">{TAIL}{BODY}</g>')
    g.append(FEET)
    if head_svg is None:
        cr = f'<g transform="rotate({crest:.1f} 306 594)">{CREST}</g>' if crest else CREST
        g.append(f'<g transform="translate({hx-310:.1f} {hy-645:.1f}) rotate({headrot} 310 645)">{cr}{face(beak)}'
                 f'{(f"<g transform=\"rotate({crest*0.5:.1f} 300 600)\">{CROWN}</g>" if crest else CROWN) if crown else ""}'
                 f'{call_marks(392, 668, marks, False)}</g>')
    else:
        mo = ''
        if mouth > 0.01:
            mo = (f'<ellipse cx="44" cy="{33+2*mouth:.1f}" rx="{5+3*mouth:.1f}" ry="{2+6*mouth:.1f}" fill="#7a3b35"/>')
        g.append(f'<g transform="translate({hx:.1f} {hy:.1f}) rotate({headrot}) scale({head_scale:.3f})">{head_svg}{mo}'
                 f'{call_marks(52, 33, marks, False)}</g>')
    g.append('</g>')
    return ''.join(g)

# head positions/angles for "pecking down" (u = 0, the still) and "head up" (u = 1)
def real_pose(u):
    return LEAN0 - 26*u, HR0 - 30*u, (HO0[0] - 10*u, HO0[1] - 46*u)
def dream_pose(lean, hr, u):
    return lean - 24*u, hr - 30*u

def build(st):
    """st: dict with
       ru, rbeak, rcrest, rhop, rmarks      real bird head lift, beak, crest, hop, call marks
       chips: list of (x, y, ang, color) flying chips; kick: bool (the still's three chips)
       trail: number of trail circles shown (0..3); bub: bubble scale (0..1)
       f: {name: dict(u, mouth, marks, beak, crest, hop)} per flock member"""
    out = [ROOM]
    lean, hr, ho = real_pose(st['ru'])
    out.append(pecker(FX, FY, BS, lean, ho, hr, crest=st.get('rcrest', 0), beak=st.get('rbeak', 0),
                      hop=st.get('rhop', 0), marks=st.get('rmarks', 0)))
    if st.get('kick'): out += KICK
    for (x, y, ang, col) in st.get('chips', []):
        out.append(f'<rect x="{x-7:.1f}" y="{y-3:.1f}" width="14" height="6" rx="2" fill="{col}" transform="rotate({ang:.0f} {x:.1f} {y:.1f})"/>')
    k = st['bub']
    # trail circles: TRAIL holds '<g fill>'? no: the fill group opened in BUB and closes at the end of TRAIL
    ring_open = [e for e in BUB if not e.startswith('<circle') and not e.startswith('<ellipse')]
    ring = [e for e in BUB if e.startswith('<circle') or e.startswith('<ellipse')]
    trail = [e for e in TRAIL if e.startswith('<circle')]
    out += [e for e in ring_open]               # defs + '<g fill="#eef1f7">'
    if k > 0.001:
        out.append(f'<g transform="translate({CX} {CY}) scale({k:.4f}) translate({-CX} {-CY})">' + ''.join(ring) + '</g>')
    # the trail circles follow her head when she lifts it (the smallest one most)
    def headpos(u):
        ln, hr_, ho = real_pose(u)
        hx, hy = rot(310, 645, ln); ox, oy = rot(276+ho[0], 905+ho[1], ln)
        return FX + (hx + ox - 276 - 276)*BS, FY - st.get('rhop', 0) + (hy + oy - 905 - 905)*BS
    (x1, y1), (x0, y0) = headpos(st['ru']), headpos(0)
    dx, dy = x1 - x0, y1 - y0
    for i, e in enumerate(trail[:st['trail']]):
        f = (1.0, 0.6, 0.25)[i]
        out.append(e if abs(dx) + abs(dy) < 1e-6 else f'<g transform="translate({dx*f:.1f} {dy*f:.1f})">{e}</g>')
    out.append('</g>')
    if k > 0.001:
        out.append(f'<g transform="translate({CX} {CY}) scale({k:.4f}) translate({-CX} {-CY})">')
        out += DREAM_BG
        out.append(f'<g transform="translate({CX} {CY+120}) scale({FK}) translate({-CX} {-(CY+150)})">')
        for name, head, r, x, y, s, lean, hrr, mir in FLOCK:
            f = st['f'][name]
            ln, hd = dream_pose(lean, hrr, f['u'])
            if head is None:
                out.append(pecker(x, y, s, ln, (30, 60 - 46*f['u']), hd, mir, crown=True, beak=f.get('beak', 0),
                                  crest=f.get('crest', 0), hop=f.get('hop', 0), marks=f.get('marks', 0)))
            else:
                out.append(pecker(x, y, s, ln, (40, 66 - 40*f['u']), hd, mir, head_svg=head, head_scale=hs(r),
                                  mouth=f.get('mouth', 0), marks=f.get('marks', 0), hop=f.get('hop', 0)))
        out.append('</g></g>')          # flock scale group, dream clip group
        out.append('</g>')              # bubble scale group
    return '\n'.join(x for x in out if x)

STILL = dict(ru=0, kick=True, trail=3, bub=1.0, f={n[0]: dict(u=0) for n in FLOCK})
