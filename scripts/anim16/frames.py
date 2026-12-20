# Timeline for "Tiny bird. Flock leader." (animated). params(t) -> (state for ascene.build, caption opacity).
# The real bird and the dream bird share one pecking track (the dream echoes her exactly, as in "Mighty dreams");
# each family member pecks on their own tempo. Flock calls go back and forth, then her "chir-RUP!" lifts every head
# but the older brother's, and everyone settles into the still.
import math, random
FPS, DUR = 30, 9.5
STILL_T = 8.1                     # from here on the frame is the still
CAP0, CAP1 = 7.9, 8.7

def sm(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def win(t, a, b, e=0.15):
    """1 inside [a, b], eased in and out over e seconds"""
    return sm((t - a + e) / e) * (1 - sm((t - b) / e)) if a - e < t < b + e else 0.0
def dip(t, t0):
    """one peck: 0.1 s down, 0.08 s at the bottom, 0.16 s back up -> 1 at the bottom"""
    x = t - t0
    if x < 0 or x > 0.34: return 0.0
    if x < 0.10: return sm(x / 0.10)
    if x < 0.18: return 1.0
    return 1 - sm((x - 0.18) / 0.16)
def backout(x, s=0.9):
    x = min(1, max(0, x)) - 1; return 1 + x*x*((s+1)*x + s)

# ---- her (real and dream) ----
HER_PECKS = [0.25, 0.8, 1.35, 1.9, 2.5, 3.05, 3.6, 4.8, 5.15, 6.15, 6.5]
FINAL_PECK = 7.82                 # ends at the bottom at 7.92 and stays there (the still)
HER_UP = [(4.15, 4.6, 1.2), (5.42, 5.9, 1.2), (6.78, 7.45, 1.4)]      # answers to the man, the girl; the payoff
ANSWERS = [4.3, 5.58]             # her "peep!"s
CHIRUP = 6.92                     # "chir-RUP!" (two notes, 0.15 s + 0.1 s)
REST = 0.7
def her(t):
    if t >= FINAL_PECK + 0.1: return 0.0
    base = REST
    for a, b, lv in HER_UP: base += (lv - REST) * win(t, a, b)
    if t > 7.45: base = REST * (1 - 0) if t < FINAL_PECK else base
    d = max([dip(t, p) for p in HER_PECKS] + [0])
    if t >= FINAL_PECK: d = sm((t - FINAL_PECK) / 0.10)
    return base * (1 - d)
def her_beak(t):
    b = 0.0
    for ta in ANSWERS: b = max(b, win(t, ta, ta + 0.16, 0.05))
    b = max(b, win(t, CHIRUP, CHIRUP + 0.14, 0.05), 0.8 * win(t, CHIRUP + 0.2, CHIRUP + 0.3, 0.04))
    return b
def her_marks(t):
    m = 0.0
    for ta in ANSWERS + [CHIRUP]: m = max(m, win(t, ta + 0.05, ta + 0.35, 0.08))
    return m
def her_crest(t):
    x = t - CHIRUP
    return -14 * math.exp(-4 * x) * math.cos(9 * x) if 0 <= x < 1.0 else 0.0
def her_hop(t):
    x = t - CHIRUP
    return 7 * math.sin(math.pi * x / 0.3) if 0 <= x < 0.3 else 0.0

# ---- the family: their own tempos ----
CALLS = {'man': [3.85], 'girl': [5.12], 'mother': [6.0], 'boy': [6.3]}     # each call: mouth opens for 0.28 s
LOOK = {'sister': [(2.7, 3.4)], 'mother': [(4.6, 5.0)], 'man': [(5.6, 6.0)], 'boy': [(3.1, 3.5)]}
TEMPO = {'elder': (0.52, 0.10), 'man': (0.95, 0.30), 'mother': (1.12, 0.55), 'girl': (0.8, 0.12),
         'sister': (1.25, 0.70), 'boy': (0.68, 0.40)}
PAY_LOOK = 7.04                   # everyone but the older brother looks up at her
SETTLE = {'man': 7.62, 'mother': 7.7, 'girl': 7.58, 'sister': 7.74, 'boy': 7.66, 'elder': 7.8}
ORDER = ['man', 'mother', 'girl', 'sister', 'boy']
rng = random.Random(16)
PECKS = {}
for n, (per, ph) in TEMPO.items():
    ts, x = [], ph
    while x < 7.5:
        ts.append(round(x, 3)); x += per * rng.uniform(0.85, 1.2)
    up = [(c - 0.2, c + 0.45) for c in CALLS.get(n, [])] + LOOK.get(n, [])
    if n != 'elder': up.append((PAY_LOOK - 0.15, 7.45))
    PECKS[n] = [p for p in ts if not any(a - 0.35 < p < b + 0.05 for a, b in up) and p < SETTLE[n] - 0.35]
def member(n, t):
    if t >= SETTLE[n] + 0.1: return dict(u=0)
    base = REST
    for c in CALLS.get(n, []): base += (1.0 - REST) * win(t, c - 0.12, c + 0.4)
    for a, b in LOOK.get(n, []): base += (1.0 - REST) * win(t, a, b)
    if n != 'elder':
        k = ORDER.index(n) * 0.04
        base += (1.25 - REST) * win(t, PAY_LOOK + k, 7.42 + k, 0.1)
    base = min(base, 1.25)
    d = max([dip(t, p) for p in PECKS[n]] + [0])
    if t >= SETTLE[n]: d = sm((t - SETTLE[n]) / 0.10)
    mouth = max([win(t, c, c + 0.28, 0.05) for c in CALLS.get(n, [])] + [0])
    marks = max([win(t, c + 0.05, c + 0.4, 0.08) for c in CALLS.get(n, [])] + [0])
    return dict(u=base * (1 - d), mouth=mouth, marks=marks)

# ---- chips she flicks up with each real peck ----
CHIPS = ["#c9a45c", "#a8823e", "#8a6a48", "#d8b878", "#b88a5a", "#7a5a3e"]
FLICKS = []
for i, p in enumerate(HER_PECKS):
    for j in range(2 if i % 2 == 0 else 1):
        FLICKS.append((p + 0.13, 392 + rng.uniform(-8, 14), rng.uniform(-60, 90), rng.uniform(-260, -170), rng.uniform(-400, 400), rng.choice(CHIPS)))
def chips(t):
    out = []
    for t0, x0, vx, vy, w, col in FLICKS:
        x = t - t0
        if 0 <= x < 0.55:
            y = 672 + vy * x + 0.5 * 1100 * x * x
            if y < 690: out.append((x0 + vx * x, y, w * x, col))
    return out

def params(t):
    if t >= STILL_T:
        st = dict(ru=0, kick=True, trail=3, bub=1.0, f={n: dict(u=0) for n in TEMPO} | {'bird': dict(u=0)})
    else:
        u = her(t)
        st = dict(ru=u, rbeak=her_beak(t), rcrest=her_crest(t), rhop=her_hop(t), rmarks=her_marks(t),
                  kick=t >= FINAL_PECK + 0.1, chips=chips(t),
                  trail=sum(t >= x for x in (1.2, 1.38, 1.56)), bub=backout((t - 1.72) / 0.6) if t > 1.72 else 0.0,
                  f={n: member(n, t) for n in TEMPO})
        st['f']['bird'] = dict(u=u, beak=her_beak(t), crest=her_crest(t), hop=her_hop(t) * 0.6, marks=her_marks(t))
    cap = sm((t - CAP0) / (CAP1 - CAP0))
    return st, cap
