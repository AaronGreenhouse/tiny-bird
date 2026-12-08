# Timeline for "Tiny bird. Living hat." (animated), 9.2 s at 30 fps. params(t) -> (scene settings, caption opacity).
#  0.0-1.6  quiet: she reads, the bird dozes on her head, breathing; the bobble sways a little
#  1.6-2.2  page turn ("fwip"); her head lifts to the top of the new page, the bird sways and re-grips (two taps), the bobble swings
#  2.4-3.4  her head dips as she reads down the page; the bird tips forward and slides toward her forehead
#  3.2-3.95 one sleepy eye opens; two tiny steps back up to the top of her head; the eye closes
#  3.95-4.3 a fluff-up (ruffle)
#  4.3-5.8  without looking up, her far hand comes up behind her head and scratches the bird's forehead; she bows into it (chirr)
#  5.8-6.4  the hand goes back to the book; her head returns to its reading tilt
#  6.3-7.0  a tiny sigh: the bird sinks a little deeper and settles. T_STILL = 7.0 is the still exactly
#  7.2-8.0  the caption fades in; hold to 9.2
import math
FPS, DUR, T_STILL = 30, 9.2, 7.0
def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def hump(t, t0, d): u = (t - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0
def damp(t, t0, amp, f=2.0, dec=3.0): u = t - t0; return amp * math.exp(-dec * u) * math.sin(2 * math.pi * f * u) if u > 0 else 0.0

FLIP0, FLIPD = 1.6, 0.5
STEPS = (3.45, 3.7)
PAT_UP, PAT_DOWN = (4.3, 4.85), (5.75, 6.25)
SCR = (4.9, 5.7)            # scritching
SIGH = 6.35

def params(t):
    q = {}
    # ---- the girl's head ----
    gt = 10.0
    gt = mix(gt, 6.0, ss((t - 1.75) / 0.3))                    # up to the top of the new page
    gt = mix(gt, 17.0, ss((t - 2.4) / 1.0))                    # reading down the page
    gt = mix(gt, 10.0, ss((t - 5.9) / 0.6))                    # back to the still's tilt
    q['GT'] = gt
    # ---- page turn ----
    if FLIP0 <= t <= FLIP0 + FLIPD:
        q['FLIP'] = ss((t - FLIP0) / FLIPD)
    # ---- bird: breathing (period 1.7 s), quiet outside the action ----
    calm = 1 - ss((t - 1.5) / 0.2) * (1 - ss((t - 6.2) / 0.3))
    br = 0.012 * math.sin(2 * math.pi * (t - T_STILL) / 1.7) * calm
    sx = sy = 1.0 + br
    # fluff up
    fl = hump(t, 3.95, 0.4)
    sx += 0.07 * fl; sy += 0.04 * fl
    # sigh: a small exhale and sink, then settle on the still
    sg = hump(t, SIGH, 0.65)
    sy -= 0.03 * sg; sx += 0.01 * sg
    q['SX'], q['SY'] = sx, sy
    q['BY'] = 4 * sg
    # sway and re-grip after the head lift; the bobble follows
    wb = damp(t, 1.85, 7.0, f=1.8, dec=3.2)
    q['WB'] = wb
    # tip forward and slide down toward her forehead as the head dips, then two steps back
    slide = ss((t - 2.5) / 0.9)
    back = ss((t - STEPS[0]) / 0.22) * 0.5 + ss((t - STEPS[1]) / 0.22) * 0.5
    q['BDX'] = 9 * slide * (1 - back)
    bob = sum(-3 * hump(t, s, 0.22) for s in STEPS)
    q['BY'] += bob
    bl = 4.0 + 8 * slide * (1 - back)
    # bow into the scritches
    patk = ss((t - 4.8) / 0.3) * (1 - ss((t - 5.7) / 0.4))
    bl += 3 * patk
    q['BL'] = bl
    q['HR'] = 8.0 + 24 * patk + 4 * slide * (1 - back)
    # sleepy eye open
    if 3.2 < t < 3.95:
        q['EYE'] = ss((t - 3.2) / 0.12) * (1 - ss((t - 3.85) / 0.1))
        if q['EYE'] < 0.05: q.pop('EYE')
    # bobble: tiny idle sway, plus swings with every jolt
    cap = 2.0 * math.sin(2 * math.pi * (t - T_STILL) / 2.3) * (1 - ss((t - 6.4) / 0.6)) if t < T_STILL else 0.0
    cap += -1.6 * wb + damp(t, STEPS[0], 6, 2.2, 3.5) + damp(t, 3.98, 7, 2.0, 3.0) + 2.5 * math.sin(2 * math.pi * 3.2 * t) * hump(t, SCR[0], SCR[1] - SCR[0])
    q['CAP'] = cap if abs(cap) > 1e-6 else 0.0
    # ---- the pat ----
    if PAT_UP[0] < t < PAT_DOWN[1]:
        k = ss((t - PAT_UP[0]) / (PAT_UP[1] - PAT_UP[0])) * (1 - ss((t - PAT_DOWN[0]) / (PAT_DOWN[1] - PAT_DOWN[0])))
        if k > 1e-4:
            q['PAT'] = k
            q['SCR'] = 2 * math.pi * 6.0 * t
    # ---- land exactly on the still ----
    if t >= T_STILL - 1e-9:
        q = {}
        if t > T_STILL:
            b = 0.012 * math.sin(2 * math.pi * (t - T_STILL) / 1.7)
            q = {'SX': 1 + b, 'SY': 1 + b}
    cap_op = ss((t - 7.2) / 0.8)
    return q, cap_op

if __name__ == '__main__':
    import sys; sys.path.insert(0, '/home/claude/anim13'); import ascene
    print('clip matches the still at T_STILL:', ascene.build(params(T_STILL)[0]) == open('/home/claude/gen13/inner.svg').read())
    # continuity just before the still
    print({k: round(v, 3) for k, v in params(T_STILL - 1 / FPS)[0].items()})
