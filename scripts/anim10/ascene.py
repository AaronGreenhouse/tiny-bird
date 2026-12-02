# "Kitchen timer" animated scene: the still's room (room.svg) plus the bird, the girl and the burst,
# all drawn from per-frame settings. build(STILL) reproduces the still (gen10/inner.svg).
import math, os, random
G = '/home/claude/gen10/'
LEAN, HR, HXo, HYo = 28, -14, 10, 2
exec(open(G + 'birdfn.py').read())
ROOM = open('/home/claude/anim10/room.svg').read()
GIRL_HEAD = open(G + 'girl_head.svg').read()
FX, FY, S = 816, 736, 0.5

STILL = dict(lean=28, hr=-14, hx=10, hy=2, beak=1.0, crest=1.0, shriek=True, eye='dot', bdx=0, bdy=0,
             burst=1.0, gx=-10, gy=1016, face=1, plate=True, lf=10, ln=-14, ft=14, arm=0, ghr=4, gvis=True)

def bird_svg(p):
    B, (HX, HY) = bird(lean=p['lean'], hr=p['hr'], hx=p['hx'], hy=p['hy'], beak=p['beak'],
                       shriek=p['shriek'], crest_up=p['crest'], eye=p['eye'])
    fx, fy = FX + p['bdx'], FY + p['bdy']
    return f'<g transform="translate({fx} {fy}) scale({-S} {S}) translate(-276 -905)">' + B + '</g>', (HX, HY)

def girl_svg(p):
    if not p['gvis']: return ''
    sx = p['face']
    o = [f'<g transform="translate({p["gx"]:.1f} {p["gy"]:.1f}) scale({sx} 1)">']
    o.append(f'<g transform="rotate({p["lf"]:.2f} -10 -343)"><path d="M -36.3 -343.5 L 1.8 -343.5 L -3.6 -10.9 L -27.2 -10.9 Z" fill="#323856"></path>'
             '<path d="M -30.9 -14.5 L -2.1 -14.5 C 13.6 -14.5, 17.1 0, 8.3 0 L -30.9 0 Z" fill="#ad8a46"></path></g>')
    o.append(f'<g transform="rotate({p["ln"]:.2f} 10 -343)"><path d="M -14.5 -343.5 L 38.1 -343.5 L 21.8 -10.9 L -1.8 -10.9 Z" fill="#3d4463"></path>'
             f'<g transform="rotate({p["ft"]:.2f} 4 -10)"><path d="M -3.6 -14.5 L 25.1 -14.5 C 40.8 -14.5, 44.3 0, 35.6 0 L -3.6 0 Z" fill="#c9a45c"></path></g></g>')
    o.append('<path d="M -39.9 -374.3 C -43.6 -352.5, -39.9 -325.3, -29.0 -321.7 L 36.3 -325.3 L 39.9 -374.3 Z" fill="#3d4463"></path>')
    o.append('<rect x="-13.6" y="-654.5" width="27.2" height="41.7" fill="#e2ae8c"></rect>')
    o.append('<path d="M -38.1 -370.7 C -34.5 -416.1, -45.4 -452.4, -45.4 -580.1 C -45.4 -609.2, -30.9 -616.4, -12.7 -616.4 L 12.7 -616.4 C 30.9 -614.6, 39.9 -598.3, 41.7 -571.1 C 41.7 -534.8, 34.5 -425.1, 38.1 -370.7 Z" fill="#6b7fa8"></path>')
    o.append('<path d="M -11.8 -618.3 C -2.7 -605.5, 10.0 -605.5, 15.4 -615.5" stroke="#5b6e96" stroke-width="3.6" fill="none" stroke-linecap="round"></path>')
    o.append('<rect x="-39.9" y="-379.8" width="79.9" height="10.9" rx="4" fill="#c9a45c"></rect>')
    o.append('<rect x="16.3" y="-381.6" width="12.7" height="14.5" rx="3" fill="none" stroke="#e9d9a8" stroke-width="2.7"></rect>')
    o.append(f'<g transform="translate(7.3 -681.8) rotate({p["ghr"]:.2f} 0 0)"><g transform="translate(-440 -300)">' + GIRL_HEAD + '</g></g>')
    if p['plate']:
        PX_, PY_ = 92, -486
        o.append('<path d="M -1.8 -600 L 4 -478 L 70 -470" stroke="#5b6e96" stroke-width="23.6" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>')
        o.append(f'<ellipse cx="{PX_}" cy="{PY_+5}" rx="66" ry="12" fill="#d8cfc0"></ellipse>')
        o.append(f'<ellipse cx="{PX_}" cy="{PY_}" rx="66" ry="12" fill="#fbfaf6"></ellipse>')
        o.append(f'<ellipse cx="{PX_}" cy="{PY_+1}" rx="48" ry="8" fill="#ece6da"></ellipse>')
        mound = [(-46, 2), (-44, -8), (-34, -14), (-24, -20), (-12, -19), (-4, -27), (8, -24), (18, -26), (28, -18), (38, -16), (46, -6), (48, 2)]
        d = f"M {PX_-50} {PY_+2} " + " ".join(f"Q {PX_+x-6} {PY_+y-6} {PX_+x} {PY_+y}" for x, y in mound) + " Z"
        o.append(f'<path d="{d}" fill="#f2c94c"></path>')
        for pts in [[(-34, -6), (-24, -14), (-12, -10), (-20, -4)], [(-2, -20), (10, -20), (16, -12), (2, -10)], [(22, -12), (34, -10), (38, -4), (24, -4)], [(-10, -4), (4, -6), (8, -1), (-6, 0)]]:
            o.append('<path d="M ' + " Q ".join(f"{PX_+x} {PY_+y}" for x, y in pts[:1]) + "".join(f" Q {PX_+(pts[i][0]+pts[i+1][0])/2+2} {PX_ and PY_+(pts[i][1]+pts[i+1][1])/2-3} {PX_+pts[i+1][0]} {PY_+pts[i+1][1]}" for i in range(len(pts)-1)) + ' Z" fill="#f8e39a"></path>')
        for (dx, dy) in [(-6, -26), (20, -20), (-28, -16)]:
            o.append(f'<path d="M {PX_+dx} {PY_+dy} l 4 -3 M {PX_+dx+3} {PY_+dy+2} l 3 -4" stroke="#6f9a6a" stroke-width="2.2" stroke-linecap="round"></path>')
        o.append(f'<ellipse cx="{PX_-22}" cy="{PY_+12}" rx="12" ry="9" fill="#f1c7a5"></ellipse>')
    else:
        # empty-handed: the near arm swings with her stride
        sw = p['arm']
        o.append(f'<g transform="rotate({sw:.2f} -1.8 -600)"><path d="M -1.8 -600 L -7.3 -449.4 L 7.3 -354.4" stroke="#5b6e96" stroke-width="23.6" fill="none" stroke-linecap="round" stroke-linejoin="round"></path>'
                 '<ellipse cx="10.0" cy="-341.7" rx="9.1" ry="13.6" fill="#f1c7a5"></ellipse></g>')
    o.append('</g>')
    return "".join(o)

def burst_svg(p, HX, HY):
    k = p['burst']
    if k <= 0.01: return ''
    def W(x, y): return (FX + p['bdx'] - (x - 276) * S, FY + p['bdy'] + (y - 905) * S)
    bk = W(HX + 100, HY + 10)
    cx, cy = 590, 420
    random.seed(10)
    pts = []
    for i in range(22):
        t = math.radians(i * (360/22) - 90)
        rr = 1.0 if i % 2 == 0 else 0.76
        pts.append((cx + 128 * rr * math.cos(t) * random.uniform(0.94, 1.06), cy + 72 * rr * math.sin(t) * random.uniform(0.94, 1.06)))
    o = [f'<g transform="translate({cx} {cy}) scale({k:.3f}) translate({-cx} {-cy})">']
    o.append('<path d="M ' + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts) + ' Z" fill="#f2b632"></path>')
    o.append('</g>')
    # the pointer stays aimed at her beak; it grows with the burst
    bx, by = cx + 80 * k, cy + 20 * k
    o.append(f'<path d="M {bx:.0f} {by:.0f} L {cx+40*k:.0f} {cy+46*k:.0f} L {cx + (bk[0]+4-cx)*k:.0f} {cy + (bk[1]-12-cy)*k:.0f} Z" fill="#f2b632"></path>')
    o.append(f'<g transform="translate({cx} {cy}) scale({k:.3f}) translate({-cx} {-cy})"><text x="{cx}" y="{cy+14}" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-weight="700" font-size="38" fill="#262b40" transform="rotate(-5 {cx} {cy})">WHEEEP?!</text></g>')
    return "".join(o)

def build(p):
    B, (HX, HY) = bird_svg(p)
    return ROOM + "\n" + B + "\n" + girl_svg(p) + "\n" + burst_svg(p, HX, HY)

if __name__ == '__main__':
    s = build(STILL)
    ref = open(G + 'inner.svg').read()
    print('matches still text:', s.replace('\n', '') == ref.replace('\n', ''), len(s), len(ref))
