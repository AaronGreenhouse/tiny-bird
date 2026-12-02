# Timeline for "Tiny bird. Total bliss." (animated): maps time t (s) to the settings of ascene.build().
import math
from ascene import contact, HAND0, head_centre
FPS = 30; DUR = 9.0
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def eout(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def backout(x, s=1.6): x = max(0.0, min(1.0, x)); x -= 1; return 1 + x * x * ((s + 1) * x + s)
def lerp(a, b, t): return a + (b - a) * t
def keys(t, ks, f=ease):
    if t <= ks[0][0]: return ks[0][1]
    for (t0, v0), (t1, v1) in zip(ks, ks[1:]):
        if t <= t1: return lerp(v0, v1, f((t - t0) / (t1 - t0)))
    return ks[-1][1]

# head poses: UP = alert, sitting on her leaning body; still = the deep bliss bow
UP = (88, 30, 4)
STILLH = (76, 128, 62)
T_PAUSE = 3.6        # the hand lifts away
BUMPS = (4.45, 4.85) # she bumps her head up into the hand
T_BACK = 5.15        # the hand comes back
HEART_T = [(5.75, 0.9), (6.15, 0.9), (6.55, 0.95)]
TARGET = [(664, 400, 0.75), (704, 350, 1.05), (752, 290, 1.4)]

def params(t):
    p = {}
    # how far she has melted into the bow (0 = alert, 1 = the still)
    bow = keys(t, [(0, 0.32), (2.7, 0.8), (T_PAUSE, 0.84), (T_PAUSE + 0.12, 0.08), (T_BACK, 0.1), (T_BACK + 0.35, 0.3), (7.3, 1.0)])

    TX, TY, HR = (lerp(a, b, bow) for a, b in zip(UP, STILLH))
    # head bumps up into the lifted hand
    bump = 0.0
    for tb in BUMPS:
        if tb <= t < tb + 0.26: bump = max(bump, math.sin(math.pi * (t - tb) / 0.26))
    TY -= 44 * bump; TX += 6 * bump; HR -= 8 * bump
    # leaning into the scritches: the head follows the scratching hand a little
    sa = keys(t, [(0, 1), (T_PAUSE - 0.1, 1), (T_PAUSE, 0), (T_BACK + 0.2, 0), (T_BACK + 0.4, 1), (7.5, 1), (DUR, 0.4)])
    w = 2 * math.pi * 3.2 * t
    HR += 1.6 * sa * math.sin(w - 0.6)
    p['TX'], p['TY'], p['HR'] = TX, TY, HR
    p['SA'] = sa
    p['BL'] = 20 + 3 * bump
    p['CREST'] = keys(t, [(T_PAUSE, 0), (T_PAUSE + 0.1, 16), (T_BACK, 12), (T_BACK + 0.4, 0)], f=eout) if t >= T_PAUSE else 0
    # the girl's hand: on the back of her head, scratching; lifted away for the pause
    cx, cy = contact(TX, TY + 44 * bump, HR)     # the hand stays put during bumps; she bumps into it
    lift = keys(t, [(T_PAUSE - 0.1, 0), (T_PAUSE + 0.15, 1), (T_BACK, 1), (T_BACK + 0.3, 0)])
    sx, sy = 3.2 * sa * math.sin(w), 2.2 * sa * math.cos(w)
    hx = cx - HAND0[0] + sx - 6 * lift
    hy = cy - HAND0[1] + sy - 20 * lift - 6 * bump * lift
    p['HAND'] = (hx, hy)
    p['ELB'] = (0.45 * hx, 0.35 * hy)
    p['FING'] = tuple(2.2 * sa * math.sin(w + k * 2.1) for k in range(3))
    # eye: open, drifting shut, happy arch; snaps open at the pause; closes again when the scritches resume
    if t < 0.85: e = 'dot'
    elif t < 1.5: e = 'shut'
    elif t < T_PAUSE + 0.08: e = 'happy'
    elif 4.2 <= t < 4.3: e = 'shut'                 # one blink
    elif t < T_BACK + 0.45: e = 'dot'
    elif t < T_BACK + 0.9: e = 'shut'
    else: e = 'happy'
    p['EYE'] = e
    p['BLUSH'] = keys(t, [(1.4, 0), (2.0, 1), (T_PAUSE, 1), (T_PAUSE + 0.12, 0), (T_BACK + 0.8, 0), (T_BACK + 1.3, 1)])
    # the girl: smiles a little wider at the head bumps; one blink
    p['SMILE'] = keys(t, [(4.4, 0), (4.7, 3), (6.4, 3), (7.2, 0)])
    p['GBLINK'] = 2.1 <= t < 2.22 or 6.8 <= t < 6.92
    # hearts
    hc = head_centre(TX, TY)
    src = (hc[0] + 16, hc[1] - 20)
    H = []
    # the first heart: rises at 2.6 s and fades when the hand lifts
    if 2.55 <= t < T_PAUSE + 0.35:
        u = eout((t - 2.55) / 1.0)
        x, y = lerp(src[0], 676, u) + 4 * math.sin(2 * math.pi * 1.2 * (t - 2.55)), lerp(src[1], 372, u)
        op = 1 - ease((t - T_PAUSE) / 0.3)
        H.append((x, y, lerp(0.25, 0.7, u), op))
    for (t0, d), (X, Y, S) in zip(HEART_T, TARGET):
        if t < t0: continue
        u = (t - t0) / d
        if u < 1:
            e2 = eout(u)
            x = lerp(src[0], X, e2) + 5 * math.sin(math.pi * u * 2) * (1 - u)
            y = lerp(src[1], Y, e2)
            H.append((x, y, S * lerp(0.3, 1, backout(u)), min(1, u * 5)))
        else:
            H.append((X, Y + 2.5 * math.sin(2 * math.pi * 0.7 * (t - t0 - d)), S, 1))
    p['HEARTS'] = H
    cap = ease((t - 7.5) / 0.8)
    return p, cap
