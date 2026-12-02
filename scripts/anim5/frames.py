# Timeline for "Tiny bird. Pure dinosaur." (animated): maps time t (s) to the settings of ascene.build().
import math
FPS = 30; DUR = 9.5
TS = 4.2                      # the SKREEE! (the still's moment is 4.6 s, once the hand is gone)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def backout(x, s=1.6): x = max(0.0, min(1.0, x)); x -= 1; return 1 + x * x * ((s + 1) * x + s)
def lerp(a, b, t): return a + (b - a) * t
def keys(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, ease((t - t0) / (t1 - t0)))
    return ks[-1][1]

def params(t):
    p = {}
    p['W'] = keys(t, [(0, 0), (3.0, 0), (3.9, 1), (6.4, 1), (7.3, 0)])
    p['HL'] = keys(t, [(0, 0), (3.1, 0), (4.0, 1), (6.4, 1), (7.3, 0)])
    puff = keys(t, [(0, 0), (3.0, 0), (3.9, 1), (6.4, 1), (7.3, 0)])
    if 7.45 <= t < 8.0: puff += 0.9 * math.sin(math.pi * (t - 7.45) / 0.55)   # a pleased little fluff
    p['PUFF'] = puff
    p['CREST'] = keys(t, [(0, 0), (2.3, 0), (2.5, 1), (6.4, 1), (7.4, 0.15)])
    if 7.45 <= t < 8.0: p['CREST'] += 0.5 * math.sin(math.pi * (t - 7.45) / 0.55)
    p['BEAK'] = keys(t, [(0, 0), (3.2, 0), (3.6, 0.28), (4.08, 0.28), (TS, 1), (5.4, 1), (5.7, 0)])
    p['PUP'] = keys(t, [(0, 0), (2.05, 0), (2.3, 1), (3.9, 1), (4.15, 0)])
    # head jitter while she shrieks (zero at the still's moment, 4.6 s, and after 5.2 s)
    p['JIT'] = 3.0 * math.sin(2 * math.pi * 10 * (t - TS)) * (1 - ease((t - TS) / 1.0)) if TS <= t < 5.2 else 0.0
    if 4.55 <= t <= 4.65: p['JIT'] = 0.0
    if 1.0 <= t < 1.13 or 6.9 <= t < 7.03: e = 'shut'
    elif t >= 7.95: e = 'happy'
    else: e = 'dot'
    p['EYE'] = e
    p['BLUSH'] = keys(t, [(7.95, 0), (8.25, 1)])
    p['LINES'] = 0 if t < TS else min(1, backout((t - TS) / 0.12)) * (1 - ease((t - 5.4) / 0.3))
    p['BURST'] = 0 if t < TS else backout((t - TS) / 0.18) * (1 - ease((t - 5.45) / 0.25))
    p['SH'] = keys(t, [(0, 0), (3.0, 0), (4.0, 1), (6.4, 1), (7.3, 0)])
    # the girl's hand: slides in, creeps toward the box, yanks back at the SKREEE!
    if t < 1.9: h = None
    elif t < TS: h = keys(t, [(1.9, 1290), (3.0, 892), (4.15, 870)])
    else: h = lerp(874, 1300, ease((t - TS - 0.03) / 0.28))
    p['HAND'] = h
    cap = ease((t - 7.9) / 0.8)
    return p, cap
