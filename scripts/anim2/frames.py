# Timeline for "Tiny bird. Senior reviewer." (animated): maps time t (s) to the settings in ascene.py.
import math
FPS = 30; DUR = 9.0
def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def bump(t, t0, d): u = (t - t0) / d; return math.sin(math.pi * u) if 0 <= u <= 1 else 0.0

LINES = [(0.30, 0.90), (1.15, 2.20), (2.45, 3.40)]   # he types three new lines (start, end)
KEYS = []                                              # keystroke times, about 11 a second with jitter
import random
_r = random.Random(4)
for a, b in LINES:
    t = a
    while t < b:
        KEYS.append(round(t, 3)); t += 1 / 11 * _r.uniform(0.75, 1.3)
CHIRPS = [1.0, 2.3, 3.5]          # her disapproving little "hm" after each line
LEAN = (3.6, 4.25)                # she leans all the way in over his head
HUH = 4.35                        # he notices: head up, brow up, "?" and "Huh?"
PEEP = 4.95                       # her sharp "peep!": beak jab, the bug line lights up
BACK = 5.3                        # he turns back to the screen
CAP = 6.6
L_STEPS = [6, 13, 21, 26]         # her lean after 0, 1, 2, 3 chirps

def params(t):
    p = {}
    # typing progress
    tl = 0.0
    for i, (a, b) in enumerate(LINES):
        if t >= b: tl = i + 1
        elif t >= a: tl = i + (t - a) / (b - a)
    p['TL'] = f'{tl:.3f}'
    typing = any(a <= t < b for a, b in LINES)
    p['BLINK'] = '1' if typing or (t * 2.2) % 1 < 0.6 else '0'
    p['CUR'] = '1' if t >= PEEP + 0.05 else '0'
    ty = 0.0
    for k in KEYS:
        if 0 <= t - k < 0.07: ty = 1.2 * math.sin(math.pi * (t - k) / 0.07)
    p['TY'] = f'{ty:.2f}'
    # highlight: pops in on the peep with a small flare, then settles at the still's 0.28
    if t < PEEP: hl = 0
    else:
        u = (t - PEEP) / 0.12; hl = 0.45 * ease(u) if u < 1 else lerp(0.45, 0.28, ease((t - PEEP - 0.12) / 0.3))
    p['HL'] = f'{hl:.3f}'
    # the man
    up = ease((t - HUH) / 0.18) * (1 - ease((t - BACK) / 0.35))
    p['HT'] = f'{-5 * up:.2f}'; p['EY'] = f'{up:.2f}'; p['BR'] = f'{up:.2f}'
    q = ease((t - HUH) / 0.25) * (1 - ease((t - BACK - 0.1) / 0.3))
    p['QM'] = f'{q:.3f}'
    # the bird: lean steps after each chirp, then the full lean-in
    n = sum(1 for c in CHIRPS if t >= c + 0.15)
    L = L_STEPS[0]
    for i, c in enumerate(CHIRPS):
        L = lerp(L, L_STEPS[i + 1], ease((t - c - 0.15) / 0.35))
    L = lerp(L, 42, ease((t - LEAN[0]) / (LEAN[1] - LEAN[0])))
    nod = sum(bump(t, c, 0.22) for c in CHIRPS)
    bk = sum(0.35 * bump(t, c, 0.16) for c in CHIRPS)
    # the peep: a quick jab forward toward the screen, beak wide
    jab = bump(t, PEEP - 0.04, 0.26)
    L += 5 * jab; bk += 1.0 * bump(t, PEEP - 0.02, 0.24)
    H = -7 - L + 9 * nod - 4 * jab
    p['CR'] = f'{ease((t - PEEP + 0.1) / 0.1) * (1 - ease((t - PEEP - 0.35) / 0.4)) + 0.3 * nod:.3f}'
    p['L'] = f'{L:.2f}'; p['H'] = f'{H:.2f}'; p['BK'] = f'{min(1, bk):.3f}'
    p['DY'] = f'{0.0 if t > LEAN[1] else 1.2 * math.sin(2 * math.pi * t / 1.6) * (1 - ease((t - LEAN[0]) / 0.4)):.2f}'
    cap = ease((t - CAP) / 0.8)
    return p, cap
