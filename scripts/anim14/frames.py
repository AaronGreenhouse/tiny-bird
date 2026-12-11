# Timeline for "Tiny bird. Crumb detective." (animated): params(t) -> (settings for ascene.build, caption opacity).
#   python3 anim14/frames.py     -> prints the key times and checks that the frame at T_STILL is the still's settings
import math, sys
sys.path.insert(0, '/home/claude/anim14')
FPS, DUR = 30, 9.5
T_STILL = 7.0
BY = 822.0
STILL = dict(BX=290, LEAN=52, HR=6, LIFT=34, CRB=-20)
DIP = dict(LEAN=66, HR=22, LIFT=20)       # beak down to the floor
LENS_STILL = (573.64, 798.0)
TIPDX = 248                               # beak tip at the bottom of a peck, from her feet anchor (BX)

def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def seg(t, a, b): return sm((t - a) / (b - a))

# three pecks: (lens arrives, hold until, pull back until, dip bottom, back up, step until), BX at that crumb
PECKS = [dict(t0=1.25, hold=1.72, pull=1.84, dip=1.93, up=2.06, step=2.38, bx=150, y=BY - 5),
         dict(t0=2.38, hold=2.70, pull=2.80, dip=2.88, up=2.99, step=3.28, bx=190, y=BY - 1),
         dict(t0=3.28, hold=3.52, pull=3.61, dip=3.68, up=3.78, step=4.05, bx=230, y=BY - 7)]
for k, pk in enumerate(PECKS):
    pk['x'] = pk['bx'] + TIPDX + 4
FALL0, FALL1, BOUNCE = 4.05, 4.48, 4.66          # the crumb drops past the girl's knee and lands
FALL_FROM = (712.0, 300.0)
LAND = (LENS_STILL[0], BY - 3)
REACT0, REACT1 = 4.5, 5.05                       # crest flicks up, head lifts, glass swings toward it
SCUT0, SCUT1 = 5.05, 6.45                        # tippy taps over to it
SETTLE1 = T_STILL
CAP0, CAP1 = 7.35, 8.15
TAPS = [SCUT0 + 0.11 * i for i in range(int((SCUT1 - SCUT0) / 0.11) + 1)]
STEP_TAPS = []
for pk in PECKS:
    STEP_TAPS += [pk['up'] + 0.06, pk['up'] + 0.16]

def params(t):
    p = {}
    p['GSW'] = 7.0 * math.sin(2 * math.pi * t / 1.75)            # the girl's foot swinging (0 at T_STILL)
    if t >= T_STILL:
        # hold on the still; a slow breath and one crest twitch
        br = math.sin(2 * math.pi * (t - T_STILL) / 1.6)
        p['LIFT'] = 34 + 1.2 * br
        if 8.3 <= t <= 8.7: p['CRB'] = -20 + 8 * math.sin(math.pi * (t - 8.3) / 0.4)
        cap = seg(t, CAP0, CAP1)
        return p, round(cap, 3)
    # eaten crumbs and dust so far
    eaten = [k for k, pk in enumerate(PECKS) if t >= pk['dip']]
    p['NDUST'] = 40 + 10 * len(eaten)
    p['XCR'] = [(k, pk['x'], pk['y'], 8.5) for k, pk in enumerate(PECKS) if k not in eaten]
    # puffs of dust where a crumb was eaten
    puffs = []
    for k in eaten:
        pk = PECKS[k]; u = (t - pk['dip']) / 0.4
        if u < 1:
            for j in range(7):
                a = math.radians(-160 + j * 23)
                puffs.append((pk['x'] + math.cos(a) * (6 + 22 * u), pk['y'] - 2 + math.sin(a) * (4 + 16 * u), 2.6 + 2 * u, 0.9 * (1 - u)))
    p['PUFF'] = puffs
    # the clue crumb: falls, bounces, then lies under the glass
    if t < FALL0:
        p['CLUE'] = 0
    elif t < FALL1:
        u = (t - FALL0) / (FALL1 - FALL0)
        p['CLUE'] = 0
        p['FALL'] = (lerp(FALL_FROM[0], LAND[0] + 10, u), lerp(FALL_FROM[1], LAND[1], u * u), 9, 400 * u)
    elif t < BOUNCE:
        u = (t - FALL1) / (BOUNCE - FALL1)
        p['CLX'] = lerp(LAND[0] + 10, LAND[0], u); p['CLY'] = LAND[1] - 14 * math.sin(math.pi * u); p['CLR'] = 400 + 40 * u
    else:
        p['CLR'] = 0
    # her body and the glass
    bx, lean, hr, lift, crb = 110.0, STILL['LEAN'], STILL['HR'], STILL['LIFT'], STILL['CRB']
    bopen = 0.0
    tipx = lambda b: b + 270
    lens = (tipx(110) + 14 + 40 * math.sin(2 * math.pi * t / 1.3), LENS_STILL[1])    # sweeping the floor
    fl0 = fl1 = 0.0
    if t < PECKS[0]['t0']:
        bx = lerp(110, 150, seg(t, 0.55, 1.2))
        lens = (tipx(bx) + 14 + 36 * math.sin(2 * math.pi * t / 1.25), LENS_STILL[1] + 3 * math.sin(2 * math.pi * t / 0.62))
        if 0.55 <= t <= 1.2:
            ph = (t - 0.55) / 0.1; fl0 = 7 * max(0, math.sin(math.pi * ph)) if int(ph) % 2 == 0 else 0; fl1 = 7 * max(0, math.sin(math.pi * ph)) if int(ph) % 2 == 1 else 0
    for k, pk in enumerate(PECKS):
        if pk['t0'] <= t < pk['step'] + (0 if k < 2 else 10):
            bx = pk['bx']
            over = (pk['x'], LENS_STILL[1] - 2)
            back = (pk['x'] - 64, LENS_STILL[1] - 16)
            prev = lens if k == 0 else (PECKS[k-1]['x'] + 40, LENS_STILL[1])
            if t < pk['hold']:
                u = seg(t, pk['t0'], pk['t0'] + 0.2)
                lens = (lerp(prev[0], over[0], u), lerp(prev[1], over[1], u))
            elif t < pk['pull']:
                u = seg(t, pk['hold'], pk['pull']); lens = (lerp(over[0], back[0], u), lerp(over[1], back[1], u))
            else:
                lens = back
            if pk['pull'] <= t < pk['up']:
                u = seg(t, pk['pull'], pk['dip']) if t < pk['dip'] else 1 - seg(t, pk['dip'], pk['up'])
                lean = lerp(lean, DIP['LEAN'], u); hr = lerp(hr, DIP['HR'], u); lift = lerp(lift, DIP['LIFT'], u)
                bopen = math.sin(math.pi * min(1, (t - pk['pull']) / (pk['up'] - pk['pull'])))
            if t >= pk['up'] and k < 2:
                u = seg(t, pk['up'], pk['step']); bx = lerp(pk['bx'], PECKS[k+1]['bx'], u)
                lens = (lerp(back[0], pk['x'] + 40, u), lerp(back[1], LENS_STILL[1], u))
                ph = (t - pk['up']) / 0.1
                if int(ph) % 2 == 0: fl0 = 7 * math.sin(math.pi * (ph % 1))
                else: fl1 = 7 * math.sin(math.pi * (ph % 1))
            if k == 2 and t >= pk['up']:
                u = seg(t, pk['up'], pk['up'] + 0.25)
                lens = (lerp(back[0], pk['x'], u), lerp(back[1], LENS_STILL[1], u))
    if t >= PECKS[2]['up']:
        bx = 230
        rest = (PECKS[2]['x'], LENS_STILL[1])
        if t < REACT0:
            lens = (lerp(PECKS[2]['x'] - 64, rest[0], seg(t, PECKS[2]['up'], PECKS[2]['up'] + 0.25)), lerp(LENS_STILL[1] - 16, rest[1], seg(t, PECKS[2]['up'], PECKS[2]['up'] + 0.25)))
        else:
            # the crest flicks up and the head lifts toward the sound; the glass swings toward the crumb
            u = seg(t, REACT0, REACT0 + 0.12) - seg(t, REACT0 + 0.3, REACT1)
            crb = STILL['CRB'] + 30 * u
            hr = STILL['HR'] - 14 * u; lean = STILL['LEAN'] - 8 * u
            v = seg(t, REACT0 + 0.08, REACT1 + 0.3)
            lens = (lerp(rest[0], rest[0] + 28, v), lerp(rest[1], rest[1] - 10, v))
            if t >= SCUT0:
                w = seg(t, SCUT0, SCUT1)
                bx = lerp(230, STILL['BX'], w)
                lens = (lerp(rest[0] + 28, LENS_STILL[0] - 6, w), lerp(rest[1] - 10, LENS_STILL[1] - 6, w))
                lean = STILL['LEAN'] - 4 * math.sin(math.pi * w)
                if t < SCUT1:
                    ph = (t - SCUT0) / 0.11
                    if int(ph) % 2 == 0: fl0 = 8 * math.sin(math.pi * (ph % 1))
                    else: fl1 = 8 * math.sin(math.pi * (ph % 1))
                    lift += 2 * abs(math.sin(math.pi * ph))
            if t >= SCUT1:
                w = seg(t, SCUT1, SETTLE1 - 0.05)
                lens = (lerp(LENS_STILL[0] - 6, LENS_STILL[0], w), lerp(LENS_STILL[1] - 6, LENS_STILL[1], w))
                bopen = seg(t, 6.6, 6.95)
    p.update(BX=round(bx, 2), LEAN=round(lean, 3), HR=round(hr, 3), LIFT=round(lift, 3), CRB=round(crb, 3), BOPEN=round(bopen, 3),
             LCXA=round(lens[0], 2), LCYA=round(lens[1], 2), FL0=round(fl0, 2), FL1=round(fl1, 2))
    return p, 0.0

if __name__ == '__main__':
    p, c = params(T_STILL)
    print('frame at T_STILL:', p, c)
    p2, _ = params(T_STILL - 1 / FPS)
    print('frame before:', {k: v for k, v in p2.items() if k not in ('XCR', 'PUFF')})
