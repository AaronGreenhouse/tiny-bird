# Timeline for "Tiny bird. Fluff factory." (animated): maps time t (s) to the settings of ascene.build().
import math
FPS = 30; DUR = 9.8
TS = 6.75                     # the sneeze
LAND_T0, LAND_T1 = 4.85, 5.95 # the feather that floats down onto her beak
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def eout(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def backout(x, s=1.4): x = max(0.0, min(1.0, x)); x -= 1; return 1 + x * x * ((s + 1) * x + s)
def lerp(a, b, t): return a + (b - a) * t
def keys(t, ks):
    # piecewise smooth interpolation through (time, value) keys
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, ease((t - t0) / (t1 - t0)))
    return ks[-1][1]
FX, FY, S = 422, 420, 0.8
def beak_tip(HR, HXo, HYo):
    # where the beak tip (396, 676 in the head's frame) is on screen
    a = math.radians(HR); x, y = 396 - 318, 676 - 662
    lx, ly = 318 + x * math.cos(a) - y * math.sin(a) + HXo, 662 + x * math.sin(a) + y * math.cos(a) + HYo
    return FX + (lx - 276) * S, FY + (ly - 905) * S

def params(t):
    p = {'t': t}
    # puff up, shake, sleek down
    p['PUFF'] = keys(t, [(1.5, 0), (2.4, 1), (4.0, 1), (4.8, 0.3)])
    p['CREST'] = keys(t, [(1.5, 0), (2.4, 14), (4.0, 14), (4.8, 3), (6.05, 3), (6.3, 10), (6.4, 8), (6.65, 16), (TS, 16), (TS + 0.07, 0)])
    # head: idle, look up at the falling feather, ah... ah... ACHOO!, recover, sniff
    HR = keys(t, [(0, 0), (5.25, 0), (5.6, -10), (5.95, -3), (6.1, -3), (6.3, -12), (6.4, -9), (6.65, -18), (TS, -18), (TS + 0.07, 16), (7.65, 16), (7.95, 0)])
    if t < 1.5: HR += 1.5 * math.sin(2 * math.pi * 0.4 * t)
    for ts in (8.25, 8.47):                       # two little sniffs
        if ts <= t < ts + 0.14: HR -= 4 * math.sin(math.pi * (t - ts) / 0.14)
    HXo = keys(t, [(TS, 0), (TS + 0.07, 14), (7.65, 14), (7.95, 0)])
    HYo = keys(t, [(TS, 0), (TS + 0.07, 2), (7.65, 2), (7.95, 0)])
    p['BEAK'] = keys(t, [(6.1, 0), (6.3, 0.3), (6.4, 0.15), (6.65, 0.45), (TS, 0.45), (TS + 0.05, 1), (7.65, 1), (7.9, 0)])
    # the big shake
    env = ease((t - 2.5) / 0.15) * (1 - ease((t - 3.85) / 0.25))
    w = 2 * math.pi * 6 * (t - 2.5)
    rot, sx = 7 * env * math.sin(w), 5 * env * math.sin(w + 1)
    HR += 6 * env * math.sin(w + 0.8)
    ghost = env
    # the sneeze shudder
    if t >= TS:
        e2 = math.exp(-(t - TS) / 0.45); w2 = 2 * math.pi * 8 * (t - TS)
        rot += 4 * e2 * math.sin(w2); sx += 3 * e2 * math.sin(w2 + 1)
        ghost = max(ghost, 1 - ease((t - 7.15) / 0.4))
    p['ROT'], p['SX'], p['GHOST'], p['ARC'], p['GOFF'] = rot, sx, ghost, ghost, 1.0
    p['HR'], p['HXo'], p['HYo'] = HR, HXo, HYo
    # eye
    if 0.9 <= t < 1.02 or 7.8 <= t < 7.95: e = 'shut'
    elif 2.5 <= t < 4.1: e = 'shut'
    elif 4.1 <= t < 5.3 or t >= 8.85: e = 'happy'
    elif 6.1 <= t < TS: e = 'squint'
    elif TS <= t < 7.8: e = 'chev'
    elif 5.97 <= t < 6.05: e = 'shut'           # surprised blink as it lands
    else: e = 'dot'
    p['EYE'] = e
    p['BLUSH'] = keys(t, [(4.15, 0), (4.4, 1), (5.2, 1), (5.45, 0), (8.85, 0), (9.1, 1)])
    # the feather onto her beak, stuck there, then blown off by the sneeze
    p['STUCK'] = LAND_T1 <= t < TS
    if LAND_T0 <= t < LAND_T1:
        u = (t - LAND_T0) / (LAND_T1 - LAND_T0)
        tx, ty = beak_tip(HR, HXo, HYo); sx0, sy0 = 590, 96
        x = lerp(sx0, tx, ease(u)) + 18 * math.sin(2 * math.pi * 1.1 * (t - LAND_T0)) * (1 - u)
        y = lerp(sy0, ty, u)
        p['LAND'] = (x, y, 0.4 * math.sin(2 * math.pi * 1.1 * (t - LAND_T0)) + 2.6)
    elif t >= TS:
        u = t - TS; tx, ty = beak_tip(-18, 0, 0); g = eout(u / 0.5)
        p['LAND'] = (tx + 150 * g + 10 * max(0, u - 0.5), ty + 70 * g + 16 * max(0, u - 0.5), 2.6 + 4 * g)
    else:
        p['LAND'] = None
    p['BURST'] = 0 if t < TS else backout((t - TS) / 0.18) * (1 - ease((t - 7.75) / 0.2))
    cap = ease((t - 7.9) / 0.8)
    return p, cap
