# Timeline for "Tiny bird. Big heart." (animated): maps time t (s) to the settings of ascene.build().
import math
FPS = 30; DUR = 9.5
T_END = (round(DUR * FPS) - 1) / FPS   # the last frame, which matches the still
T_TOUCH = 4.2                          # her head meets the girl's forehead
T_HEART = 4.6                          # the heart pops in
BEATS = [(5.8, 0.13), (6.05, 0.09), (6.85, 0.12), (7.1, 0.08), (8.0, 0.06), (8.25, 0.04)]   # (time, size)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def keys(t, ks):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, ease((t - t0) / (t1 - t0)))
    return ks[-1][1]
def bump(t, t0, d):
    return math.sin(math.pi * (t - t0) / d) if t0 <= t < t0 + d else 0.0

def params(t):
    p = {}
    p['RAIN'] = 560 * (t - T_END)                       # 560 px/s; zero offset on the last frame
    # ---- the girl ----
    GR = keys(t, [(0, 12), (2.8, 12), (4.2, 18)])
    GR -= 2.5 * bump(t, 1.05, 0.22) + 2.0 * bump(t, 1.35, 0.2)   # two little sniffles
    p['GR'] = GR
    p['GDY'] = -3 * bump(t, 1.05, 0.22) - 2 * bump(t, 1.35, 0.2) + 1.2 * math.sin(2 * math.pi * t / 3.2) * (1 - ease((t - 7.5) / 1.5))
    p['BROW'] = keys(t, [(0, 1), (4.6, 1), (5.6, 0)])
    p['MOUTH'] = keys(t, [(0, 0), (5.0, 0), (6.0, 1)])
    p['GBLUSH'] = keys(t, [(0, 0.45), (5.0, 0.45), (6.0, 0.6)])
    p['GEYE'] = 'shut' if (0.6 <= t < 0.72 or 5.3 <= t < 5.42) else 'open'
    tears = []
    if 0.3 <= t < 1.75:                                  # first tear: wells up, rolls down, drops away
        sc = ease((t - 0.3) / 0.35)
        cy = keys(t, [(0.3, 308), (0.75, 308), (1.6, 346)])
        tears.append((cy, max(0.05, sc), 1 - ease((t - 1.4) / 0.35)))
    if t >= 2.0:                                         # second tear: rolls to its place in the still
        sc = ease((t - 2.0) / 0.4)
        cy = keys(t, [(2.0, 308), (2.5, 308), (3.1, 319.5)])
        tears.append((cy, max(0.05, sc) if sc < 1 else 1.0, 1.0))
    p['TEARS'] = tears
    # ---- the bird ----
    L = keys(t, [(0, -6), (2.4, -6), (4.0, 10)])
    HX = keys(t, [(0, -27), (2.4, -27), (T_TOUCH, -16)])
    HY = keys(t, [(0, -2), (2.4, -2), (T_TOUCH, -4)])
    HR = keys(t, [(0, 4), (1.3, 4), (1.55, 16), (2.0, 16), (2.4, 6), (T_TOUCH, 40)])   # a curious head tilt, then the bow
    HR += 1.5 * math.sin(2 * math.pi * 0.45 * t) * (1 - ease((t - 1.2) / 0.3))          # idle
    for t0 in (4.65, 5.15):                                                            # two little nuzzles
        HR += 3.5 * bump(t, t0, 0.35); HX -= 2 * bump(t, t0, 0.35)
    L += 0.8 * math.sin(2 * math.pi * t / 2.6) * ease((t - 5.6) / 0.6) * (1 - ease((t - 8.2) / 1.0))   # breathing
    p['L'], p['HX'], p['HY'], p['HR'] = L, HX, HY, HR
    if 0.9 <= t < 1.02 or 3.3 <= t < 3.45: e = 'blink'
    elif t >= 3.45: e = 'happy'
    else: e = 'dot'
    p['EYE'] = e
    p['BLUSH'] = 0.7 * ease((t - 4.4) / 0.6)
    p['CREASE'] = ease((t - 4.4) / 0.6)
    # ---- the heart ----
    if t < T_HEART: p['HEART'] = (0, 0, 0, 0)
    else:
        u = (t - T_HEART) / 0.9
        x = lerp(492, 498, ease(u)); y = lerp(480, 366, ease(u))
        s = 6.0 * lerp(0.12, 1, ease(u)) * (1 + 0.1 * bump(t, T_HEART + 0.75, 0.3))   # grows as it rises, small overshoot
        for tb, k in BEATS: s *= 1 + k * bump(t, tb, 0.2)
        p['HEART'] = (x, y, s, min(1, (t - T_HEART) / 0.12))
        if t >= T_HEART + 1.05 and all(not (tb <= t < tb + 0.2) for tb, _ in BEATS): p['HEART'] = (498, 366, 6.0, 1.0)
    cap = ease((t - 7.3) / 0.8)
    return p, cap
