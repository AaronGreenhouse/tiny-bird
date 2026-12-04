# "Clean freak" timeline: time (s) -> scene settings and caption opacity.
#  0.0-0.9  lunch: sauce on her beak; the man eats; the sister, eyes lowered to her mug, sips with eyes shut
#  0.9-1.25 she hops to the mess and tips her whole body down, head bowed (no neck: head stays on the shoulders)
#  1.25-4.25 five swipes: the head swings side to side along each streak (lean, head turn and a small foot
#            shuffle solved per frame by wipe_pose); ghost head + swish arcs; sauce fades
#            the sister sips twice, oblivious (eyes shut or on her mug); the man keeps eating
#  1.6-7.0  a butterfly flutters past outside the sliding door
#  4.25-4.6 she pops up tall and hops home; 4.6-4.9 a proud "chirp!" (beak open, crest flick); 4.9 sparkle "ting"
#  4.75-5.05 the chirp makes the man look up: head lifts, fork stops, brow up, "o" mouth; "?" + "Huh?" at 5.15
#  6.05-6.95 right in front of him: hop, one last swipe (the 6th streak), pop up and hop home
#  6.95-7.15 chirp again; 7.15 the sparkle; the sister finally looks up (7.0-7.25); 7.3 = the still exactly
#  7.6-8.4  caption fades in; hold to the end
import math, sys
sys.path.insert(0, '/home/claude/anim11')
import ascene
from ascene import STILL, WIPES, wipe_ends, beak_global
FPS, DUR = 30, 9.6
T_STILL = 7.3

def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def backout(x, s=1.7):
    x = max(0.0, min(1.0, x)); x -= 1; return x * x * ((s + 1) * x + s) + 1

import ascene as _A
HR0 = 50.0                      # head bowed right down, so the side of the beak meets the table
LW0 = 42.0                      # wiping: body tipped down to the table, head stays on the shoulders
_OFF = beak_global(dict(STILL, WIPE=1.0, LW=LW0, HRx=HR0))
_OFF = (_OFF[0] - _A.FX, _OFF[1] - _A.FY)      # beak relative to her feet in the wipe pose

def body_for(i):
    """where her feet go (BXo, BYo) to wipe streak i: the streak's middle sits under her beak"""
    a_, b_ = wipe_ends(i)
    cx, cy = (a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2
    return (cx - _OFF[0] - _A.FX + 6, min(40.0, cy - _OFF[1] - _A.FY))

def wipe_pose(target, body):
    """lean, head turn and a small body shift that put the beak on target; any tiny rest goes to a head nudge"""
    best = None
    for L in [LW0 - 12 + 1.0 * j for j in range(25)]:
        for R in [HR0 - 24 + 2.0 * j for j in range(25)]:
            p = dict(STILL, WIPE=1.0, LW=L, HRx=R, BXo=body[0], BYo=body[1])
            bx, by = beak_global(p)
            for dx in range(-26, 27, 2):
                c = (bx + dx - target[0]) ** 2 + (by - target[1]) ** 2 + 0.1 * (R - HR0) ** 2 + 0.12 * dx * dx + 0.2 * (L - LW0) ** 2
                if best is None or c < best[0]: best = (c, L, R, bx + dx, by, dx)
    _, L, R, bx, by, dx = best
    return dict(LW=L, HRx=R, HXo=-(target[0] - bx) / 0.5, HYo=(target[1] - by) / 0.5, BXo=body[0] + dx, BYo=body[1])

SW0, SWD = 1.25, 0.6           # first swipe start, swipe length
LAST0 = 6.2                    # the last swipe

def swipe_state(i, u, nxt=True):
    """i: wipe index, u: 0..1 through the swipe -> (pose dict, mess progress, ghost dx)"""
    a_, b_ = wipe_ends(i)
    tr = ss(u / 0.72)                                 # travel along the streak, then a beat at the end
    tgt = (mix(a_[0], b_[0], tr), mix(a_[1], b_[1], tr)); body = body_for(i)
    if nxt and i < 4 and u > 0.72:                    # in the beat, shuffle over to the next streak's start
        k = ss((u - 0.72) / 0.28); a2 = wipe_ends(i + 1)[0]; b2 = body_for(i + 1)
        tgt = (mix(b_[0], a2[0], k), mix(b_[1], a2[1], k) - 6 * math.sin(math.pi * k))
        body = (mix(body[0], b2[0], k), mix(body[1], b2[1], k))
    return wipe_pose(tgt, body), tr, -(a_[0] - tgt[0]) / 0.5 if u <= 0.72 else 0.0

def hop(home, there, u):
    """body moving between her spot and a wiping spot with a little hop"""
    return (mix(home[0], there[0], u), mix(home[1], there[1], u) - 14 * math.sin(math.pi * u))

def sip(t):
    k = 0.0
    for (t0, t1) in ((0.3, 2.3), (2.9, 4.8)):
        if t0 <= t <= t1:
            k = max(k, ss((t - t0) / 0.4) * (1 - ss((t - (t1 - 0.4)) / 0.4)))
    return k

def params(t):
    p = dict(STILL)
    # ---- sister ----
    k = sip(t)
    p['SIP'] = k; p['SEYE'] = ss((k - 0.5) / 0.4)
    p['SDOWN'] = 1 - ss((t - 7.0) / 0.25)          # eyes lowered to her mug; she only looks up at the very end
    p['SHT'] = mix(10, -6, k) + 4 * p['SDOWN'] * (1 - k)
    # ---- man ----
    eat = lambda tt: 11 * (1 - math.cos(2 * math.pi * tt / 1.5))     # fork dipping to the plate and back up
    if t < 4.75:
        p['FA'] = eat(t); p['HT'] = 27; p['BROW'] = 0.0; p['MO'] = 0.0; p['CHEW'] = math.sin(2 * math.pi * t * 2.2)
    elif t < 5.05:
        u = ss((t - 4.75) / 0.3)
        p['FA'] = mix(eat(4.75), 0, u) or 1e-9; p['HT'] = mix(27, 20, u); p['BROW'] = u; p['MO'] = 0.0 if u < 0.5 else u; p['CHEW'] = 0
    if 5.15 <= t < T_STILL:
        p['Q'] = backout((t - 5.15) / 0.2, 1.5) * (1 - ss((t - 6.9) / 0.35))
    # ---- a butterfly flutters past outside (behind the glass), gone before the still ----
    if 1.6 < t < 7.0:
        u = (t - 1.6) / 5.4
        p['BFV'] = 1.0
        p['BFX'] = 430 + 540 * u + 18 * math.sin(2 * math.pi * 0.6 * t)
        p['BFY'] = 440 - 120 * math.sin(math.pi * u) + 26 * math.sin(2 * math.pi * 0.45 * t + 1) + 7 * math.sin(2 * math.pi * 1.9 * t)
        p['BFF'] = 0.2 + 0.8 * abs(math.cos(2 * math.pi * 4.5 * t))
        p['BFR'] = 14 * math.sin(2 * math.pi * 0.6 * t)
    # ---- bird ----
    def blend(q, u):     # scale a wipe pose by u (0 = standing at home)
        return dict(WIPE=u, LW=q['LW'], HRx=q['HRx'] * u, HXo=q['HXo'] * u, HYo=q['HYo'] * u)
    if t < 0.9:
        p.update(WIPE=0.0, SAUCE=1.0, SPARK=0.0, MESS=0.0)
        if 0.35 < t < 0.85:   # she looks down at the table, deciding
            p['HRx'] = 10 * math.sin(math.pi * (t - 0.35) / 0.5)
    elif t < SW0:            # hop over to the mess and tip down
        u = ss((t - 0.9) / (SW0 - 0.9)); q = wipe_pose(wipe_ends(0)[0], body_for(0))
        p.update(blend(q, u)); bx, by = hop((0, 0), body_for(0), u); p.update(BXo=bx, BYo=by, SAUCE=1.0, SPARK=0.0, MESS=0.0)
    elif t < SW0 + 5 * SWD:
        i = int((t - SW0) // SWD); u = (t - SW0 - i * SWD) / SWD
        q, prog, gdx = swipe_state(i, u)
        p.update(q); p.update(WIPE=1.0, MESS=i + prog, GHOST=math.sin(math.pi * min(1, u / 0.8)), GDX=gdx,
                 SAUCE=max(0.0, 1 - (i + prog) / 5), SPARK=0.0)
    elif t < 4.6:            # pop up and hop home
        u = ss((t - 4.25) / 0.35); q = wipe_pose(wipe_ends(4)[1], body_for(4))
        p.update(blend(q, 1 - u)); bx, by = hop(body_for(4), (0, 0), u); p.update(BXo=bx, BYo=by, MESS=5.0, SAUCE=0.0, SPARK=0.0)
    elif t < 4.9:     # a proud "chirp!": beak opens, crest flicks up
        u = (t - 4.6) / 0.3; k = math.sin(math.pi * u)
        p.update(MESS=5.0, SPARK=0.0, BK=k, CR=-8 * k, HRx=-6 * k)
    elif t < 6.05:
        p.update(MESS=5.0, SPARK=1.0, SPARKS=backout((t - 4.9) / 0.25, 2.2) if t < 5.15 else 1.0)
        if t < 5.15: p['SPARK'] = min(1.0, (t - 4.9) / 0.1)
    elif t < LAST0:
        u = ss((t - 6.05) / (LAST0 - 6.05)); q = wipe_pose(wipe_ends(5)[0], body_for(5))
        p.update(blend(q, u)); bx, by = hop((0, 0), body_for(5), u); p.update(BXo=bx, BYo=by, MESS=5.0, SPARK=1 - u)
    elif t < LAST0 + 0.45:
        u = (t - LAST0) / 0.45
        q, prog, gdx = swipe_state(5, min(1, u / 0.85))
        p.update(q); p.update(WIPE=1.0, MESS=5 + prog, GHOST=math.sin(math.pi * min(1, u)), GDX=gdx, SPARK=0.0)
    elif t < 6.95:
        u = ss((t - LAST0 - 0.45) / 0.3); q = wipe_pose(wipe_ends(5)[1], body_for(5))
        p.update(blend(q, 1 - u)); bx, by = hop(body_for(5), (0, 0), u); p.update(BXo=bx, BYo=by, SPARK=0.0)
    elif t < 7.15:    # chirp again
        u = (t - 6.95) / 0.2; k = math.sin(math.pi * u)
        p.update(SPARK=0.0, BK=k, CR=-8 * k, HRx=-6 * k)
    elif t < T_STILL:
        p.update(SPARK=min(1.0, (t - 7.15) / 0.06), SPARKS=backout((t - 7.15) / 0.15, 2.2))
    # tiny float noise guards
    for key in ('WIPE', 'HXo', 'HYo', 'HRx', 'BK', 'CR', 'SDOWN', 'BXo', 'BYo'):
        if abs(p[key]) < 1e-4: p[key] = 0.0
    cap = ss((t - 7.6) / 0.8)
    return p, cap

if __name__ == '__main__':
    p, c = params(T_STILL)
    print('still at T_STILL:', p == STILL)
