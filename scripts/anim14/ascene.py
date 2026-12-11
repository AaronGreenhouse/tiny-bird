# "Tiny bird. Crumb detective." (animated): the still's own code (gen14/scene.py), run once per frame with the
# moving parts read from per-frame settings. build({}) returns the still's SVG text exactly.
#   python3 anim14/ascene.py      -> checks that build({}) matches gen14/inner.svg
import os, math, random, json
SRC = open('/home/claude/gen14/scene.py').read()

def patch(src, old, new):
    assert old in src, old[:70]
    return src.replace(old, new, 1)

S = SRC
# settings come from the frame's dict first
S = patch(S, "E = lambda k, v: type(v)(os.environ.get(k, v))", "E = lambda k, v: type(v)(PRM.get(k, v))")
S = patch(S, "D = os.path.dirname(os.path.abspath(__file__))", "D = None")
# the girl's near foot swings from the knee
S = patch(S, """    a(f'<path d="M {k-4.4*GS:.1f} {seat-4*GS:.1f}""", """    if dx == 0: a(f'<g transform="rotate({PRM.get("GSW", 0):.2f} {k:.1f} {seat-6*GS:.1f})">')
    a(f'<path d="M {k-4.4*GS:.1f} {seat-4*GS:.1f}""")
S = patch(S, """L {k+5*GS:.1f} {GF:.1f} Z" fill="{shoe}"></path>')
""", """L {k+5*GS:.1f} {GF:.1f} Z" fill="{shoe}"></path>')
    if dx == 0: a('</g>')
""")
# feet: each can lift for tippy taps
S = patch(S, """        fx = BBx + dx + E('FDX', 6)
        b(f'<path d="M {BBx+dx*0.5:.1f} {BBy-14:.1f} L {fx:.1f} 898" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
        b(f'<ellipse cx="{fx+4:.1f}" cy="902" rx="17" ry="8" fill="#b9a7a0"></ellipse>')""",
"""        fx = BBx + dx + E('FDX', 6); fl = PRM.get('FL%d' % (0 if dx < 0 else 1), 0)
        b(f'<path d="M {BBx+dx*0.5:.1f} {BBy-14:.1f} L {fx:.1f} {898-fl:.1f}" stroke="#b9a7a0" stroke-width="12" stroke-linecap="round"></path>')
        b(f'<ellipse cx="{fx+4:.1f}" cy="{902-fl:.1f}" rx="17" ry="8" fill="#b9a7a0"></ellipse>')""")
# beak: opens and closes (BOPEN 1 = the still's slightly open beak)
S = patch(S, """    b('<path d="M 356 660 C 366 668""", """    _bo = PRM.get('BOPEN', 1.0)
    b(f'<g transform="rotate({(_bo-1)*14:.2f} 356 664)" opacity="{min(1, 0.4 + _bo):.2f}">')
    b('<path d="M 356 660 C 366 668""")
S = patch(S, """fill="#8a807c"></path>')   # lower beak, dropped open
""", """fill="#8a807c"></path>')   # lower beak, dropped open
    b('</g>')
""")
# the crumbs in the scene don't depend on where the glass is (so their shapes never change between frames)
S = patch(S, "skip = lambda c: (c[0] > 540 and c[1] > 830) or (abs(c[0] - LCX) < LRS + 14 and abs(c[1] - BY) < 40)",
             "skip = lambda c: (c[0] > 540 and c[1] > 830) or (abs(c[0] - 574.1) < LRS + 14 and abs(c[1] - BY) < 40)")
# the glass can be placed anywhere (LCXA, LCYA)
S = patch(S, "LCX, LCY = tip[0] + E('LDX', 14.0), BY - E('LCH', 24.0)",
             "LCX, LCY = PRM.get('LCXA', tip[0] + E('LDX', 14.0)), PRM.get('LCYA', BY - E('LCH', 24.0))")
# what the glass magnifies: the floor right under it (the clue crumb and any crumbs to be eaten)
S = patch(S, """rnd.seed(7); clue = crumb(0, 0, 9)
a(f'<g transform="translate({LCX:.1f} {BY-3:.1f})">{clue}</g>')""",
"""rnd.seed(7); clue = crumb(0, 0, 9)
CLX, CLY = PRM.get('CLX', LCX), PRM.get('CLY', BY - 3)
UNDER = ''
if PRM.get('CLUE', 1):
    UNDER += f'<g transform="translate({CLX:.1f} {CLY:.1f}) rotate({PRM.get("CLR", 0):.1f})">{clue}</g>'
for (i, x, y, r) in PRM.get('XCR', []):      # crumbs she will eat
    rnd.seed(100 + i); UNDER += crumb(x, y, r)
rnd.seed(7)
for (x, y, r, o) in PRM.get('PUFF', []):     # puffs of crumb dust
    UNDER += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#e8cf9a" opacity="{o:.2f}"></circle>'
a(UNDER)""")
S = patch(S, """f'<g transform="translate({LCX:.1f} {LCY+4:.1f}) scale({E('MAG', 4.2)})">{clue}</g>'""",
             """f'<g transform="translate({LCX:.1f} {LCY+4:.1f}) scale({E('MAG', 4.2)}) translate({-LCX:.1f} {-(BY-3):.1f})">{UNDER}</g>'""")
# the frame's falling crumb is drawn last (it passes in front of everything)
S = patch(S, "open(os.path.join(D, 'inner.svg'), 'w').write(\"\\n\".join(P))", "")
S = S.replace("print('bird'", "pass  # print('bird'").replace("print('ok')", "")
CODE = compile(S, 'gen14-anim', 'exec')

def build(p):
    g = {'PRM': p, '__name__': 'anim'}
    exec(CODE, g)
    P = g['P']
    if 'FALL' in p:
        x, y, r, rot = p['FALL']
        g['rnd'].seed(7); P.append(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.1f})">{g["crumb"](0, 0, r)}</g>')
    return "\n".join(P)

def still_inner():
    return open('/home/claude/gen14/inner.svg').read()

if __name__ == '__main__':
    import subprocess
    subprocess.run(['python3', '/home/claude/gen14/scene.py'], check=True, capture_output=True)
    a = build({}); b = still_inner()
    print('build({}) == still:', a == b, len(a), len(b))

def probe(p):
    """Her beak tip and the glass's default centre for a pose (no drawing kept)."""
    g = {'PRM': p, '__name__': 'anim'}
    exec(CODE, g)
    return g['tip'], (g['LCX'], g['LCY']), g['BY']
