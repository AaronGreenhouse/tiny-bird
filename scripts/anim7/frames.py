# Timeline for "Tiny bird. Chief inspector." (animated): maps time t (s) to the scene settings in ascene.py.
import math, json
FPS = 30; DUR = 8.0
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

# ---- track 1: the man's red-pen edits on his page (stack top sheet) ----
def SP(u, v): return (486 + 10 * (1 - v) + 118 * u, 685 + 40 * v)
def poly(pts, p):
    # point at fraction p along a polyline
    segs = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    lens = [math.dist(a, b) for a, b in segs]; tot = sum(lens); d = p * tot
    for (a, b), l in zip(segs, lens):
        if d <= l or l == lens[-1]:
            f = 0 if l == 0 else min(1, d / l); return (lerp(a[0], b[0], f), lerp(a[1], b[1], f))
        d -= l
    return pts[-1]
def circ(u, v, n=14):
    cx, cy = SP(u, v); ang = math.atan2(40, -10)
    return [(cx + 7 * math.cos(2 * math.pi * k / n) * math.cos(ang) - 3.6 * math.sin(2 * math.pi * k / n) * math.sin(ang),
             cy + 7 * math.cos(2 * math.pi * k / n) * math.sin(ang) + 3.6 * math.sin(2 * math.pi * k / n) * math.cos(ang)) for k in range(n + 1)]
PATHS = [
    [SP(0.92, 0.65), SP(0.89, 0.7), SP(0.96, 0.8)],                       # tick
    [SP(0.744, 0.3), SP(0.744, 0.62)],                                     # strike
    [SP(0.71, 0.02), SP(0.68, 0.1), SP(0.65, 0.02)],                       # caret
    circ(0.62, 0.5),                                                        # circle
    [SP(0.538 + (0.012 if i % 2 else -0.012), 0.2 + 0.4 * i / 6) for i in range(7)],  # squiggle
    [SP(0.504, 0.14), SP(0.504, 0.45)],                                    # strike
]
W0, SLOT, DRAW = 0.2, 0.5, 0.33
NIB0 = (576, 674)          # the nib in the still's pose
def man(t):
    p = {}
    if t < W0 + 6 * SLOT:
        k = min(5, int((t - W0) // SLOT)) if t >= W0 else -1
        if k < 0:
            nib = PATHS[0][0]; mk = 0; lift = 6 * (1 - ease(t / W0))
        else:
            f = (t - W0 - k * SLOT)
            if f < DRAW:
                pr = f / DRAW; nib = poly(PATHS[k], pr); mk = k + pr; lift = 0
            else:
                g = ease((f - DRAW) / (SLOT - DRAW)); mk = k + 1
                a = PATHS[k][-1]; b = PATHS[k + 1][0] if k < 5 else PATHS[k][-1]
                nib = (lerp(a[0], b[0], g), lerp(a[1], b[1], g)); lift = 7 * math.sin(math.pi * g)
        nib = (nib[0], nib[1] - lift)
        p['MK'] = f'{mk:.3f}'; p['PDX'] = f'{nib[0] - NIB0[0]:.2f}'; p['PDY'] = f'{nib[1] - NIB0[1]:.2f}'
        p['HT'] = '22'; p['BR'] = '0'
    else:
        last = PATHS[5][-1]; g = ease((t - (W0 + 6 * SLOT)) / 0.4)
        p['MK'] = '6'; p['PDX'] = f'{(last[0] - NIB0[0]) * (1 - g):.2f}'; p['PDY'] = f'{(last[1] - NIB0[1]) * (1 - g):.2f}'
        h = ease((t - 3.35) / 0.45)
        p['HT'] = f'{lerp(22, 12, h):.2f}'; p['BR'] = f'{h:.2f}'
    p['QM'] = f'{ease((t - 3.65) / 0.35):.3f}'
    return p

# ---- track 2: the bird tears off the corner and chews it to shreds ----
SHRED_T = [1.95 + 0.3 * k for k in range(7)]          # a shred drops at each of these times
GULP = 4.6                                            # she gulps down the last small piece while he watches
LANDS = [(668, 735, 30), (700, 742, -40), (652, 726, 65), (684, 728, -15), (716, 736, 50), (640, 740, -70), (694, 716, 20), (676, 722, 110)]
START = (688, 640)                                    # just under her beak
def shred_at(k, t):
    t0 = SHRED_T[k]; dur = 0.45
    u = (t - t0) / dur
    if u < 0: return None, False
    lx, ly, lr = LANDS[k]
    if u >= 1: return [lx, ly, lr, 1.0], True
    sway = 4 * math.sin(u * math.pi * 1.5)
    x = lerp(START[0], lx, u) + sway * (1 - u)
    y = lerp(START[1], ly, u * u)
    return [round(x, 1), round(y, 1), round(lr + 360 * (1 - u), 1), 1.0], False
def bird(t):
    p = {}
    L, H, hd = 14, -6, 0.0
    if 0.6 <= t < 1.1:
        g = ease((t - 0.6) / 0.5); L, H, hd = lerp(14, 36, g), lerp(-6, 58, g), g
    elif 1.1 <= t < 1.28:
        L, H, hd = 36, 58, 1
    elif 1.28 <= t < 1.55:
        g = ease((t - 1.28) / 0.27); L, H, hd = lerp(36, 6, g), lerp(58, -14, g), 1 - g
    elif 1.55 <= t < 1.8:
        g = ease((t - 1.55) / 0.25); L, H = lerp(6, 14, g), lerp(-14, -6, g)
    p['HDX'] = f'{30 * hd:.1f}'; p['HDY'] = f'{70 * hd:.1f}'
    torn = t >= 1.33
    # chewing: quick nibbles, about 6 a second
    if 1.85 <= t < 3.8:
        H += 6 * abs(math.sin((t - 1.85) * 6 * math.pi))
    sc = 0.0
    if torn:
        bites = sum(1 for s in SHRED_T if t >= s)
        if t < SHRED_T[0]: sc = 1.0
        else:
            s_last = max(s for s in SHRED_T if t >= s)
            prev = 1 - 0.55 * (bites - 1) / 7; now = 1 - 0.55 * bites / 7
            sc = lerp(prev, now, ease((t - s_last) / 0.08))
        if t >= GULP: sc = 0.45 * (1 - ease((t - GULP) / 0.12))
    # the gulp: a quick upward flick of the head
    if GULP <= t < GULP + 0.3:
        H -= 14 * math.sin(math.pi * (t - GULP) / 0.3)
    # sits up, pleased, as the last shred floats down
    g = ease((t - 4.8) / 0.5); L = lerp(L, 10, g) if t >= 4.8 else L
    p['L'] = f'{L:.2f}'; p['H'] = f'{H:.2f}'; p['TORN'] = '1' if torn else '0'; p['SC'] = f'{sc:.3f}'
    p['SM'] = f'{ease((t - 4.8) / 0.4):.3f}'
    fall, land = [], []
    for k in range(7):
        s, landed = shred_at(k, t)
        if s: (land if landed else fall).append(s)
    p['FALL'] = json.dumps(fall); p['LAND'] = json.dumps(land)
    return p

def params(t):
    p = {}; p.update(man(t)); p.update(bird(t))
    cap = ease((t - 5.6) / 0.8)
    return p, cap
