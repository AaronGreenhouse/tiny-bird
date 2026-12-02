# "Kitchen timer" timeline: time (s) -> scene settings and caption opacity.
#  0.0-1.6  the girl gets up and walks out to the left; the bird nibbles her millet (3 dips)
#  1.6-2.4  she's gone: the bird looks up and toward the doorway; a small questioning "peep?"
#  2.6 3.6 4.6  the clock ticks; each tick winds her up a notch (crest, lean), anxious peeps
#  5.35-5.6 a breath in, then WHEEEP?! at 5.6: the burst pops, the still's pose
#  5.3-6.1  the girl walks back in with her eggs; 6.1 = the still exactly
#  6.45-6.8 instantly calm: beak shut, burst gone, crest down; 7.0 one innocent nibble;
#  7.6-8.2  a happy blink and a contented chirr; the girl glances down at her
#  8.0-8.8  caption fades in; hold to the end
import math
from ascene import STILL
FPS, DUR = 30, 9.8
T_STILL = 6.1

def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def backout(x, s=1.7):
    x = max(0.0, min(1.0, x)); x -= 1; return x * x * ((s + 1) * x + s) + 1

CALM = dict(lean=4, hr=0, hx=0, hy=0, beak=0.0, crest=0.0)
NIB = dict(lean=40, hr=62, hx=-18, hy=54, beak=0.2, crest=0.0)
LOOK = dict(lean=6, hr=-8, hx=4, hy=0, beak=0.0, crest=0.15)
CALL = {k: STILL[k] for k in CALM}
KEYS = ['lean', 'hr', 'hx', 'hy', 'beak', 'crest']

def blend(a, b, k): return {key: mix(a[key], b[key], k) for key in KEYS}

def nibble(t, t0):
    # a quick dip to the millet and back: down 0.12 s, up 0.2 s
    if t < t0 or t > t0 + 0.32: return 0.0
    u = t - t0
    return ss(u / 0.12) if u < 0.12 else 1 - ss((u - 0.12) / 0.2)

def bird_pose(t):
    p = dict(CALM)
    if t < 1.6:
        k = max(nibble(t, 0.3), nibble(t, 0.75), nibble(t, 1.2))
        p = blend(CALM, NIB, k)
    elif t < 2.6:
        p = blend(CALM, LOOK, ss((t - 1.6) / 0.35))
        if 2.15 < t < 2.45:   # head tilt with the questioning peep
            p['hr'] += -10 * math.sin(math.pi * (t - 2.15) / 0.3); p['beak'] = 0.25 * math.sin(math.pi * (t - 2.15) / 0.3)
    elif t < 5.35:
        n = 1 + int((t - 2.6) // 1.0)                 # ticks so far: 1, 2, 3
        tgt = dict(LOOK); tgt['lean'] = 6 + 5.5 * n; tgt['crest'] = 0.15 + 0.25 * n; tgt['hr'] = -8 - 1.5 * n; tgt['hx'] = 4 + 1.5 * n
        prv = dict(LOOK); prv['lean'] = 6 + 5.5 * (n - 1); prv['crest'] = 0.15 + 0.25 * (n - 1); prv['hr'] = -8 - 1.5 * (n - 1); prv['hx'] = 4 + 1.5 * (n - 1)
        u = (t - 2.6) % 1.0
        p = blend(prv, tgt, ss(u / 0.12))
        p['lean'] += 3 * math.exp(-u * 14) * math.sin(u * 40)   # a little jolt on the tick
        if n >= 2 and 0.05 < u < 0.25:                          # anxious peeps on ticks 2 and 3
            p['beak'] = 0.3 * math.sin(math.pi * (u - 0.05) / 0.2)
    elif t < 5.6:   # breath in: draw back a touch, crest up
        pre = dict(LOOK); pre['lean'] = 22.5; pre['crest'] = 0.9; pre['hr'] = -12.5; pre['hx'] = 8.5
        inh = dict(pre); inh['lean'] = 16; inh['hr'] = -4; inh['beak'] = 0.15; inh['crest'] = 1.0
        p = blend(pre, inh, ss((t - 5.35) / 0.25))
    elif t < 6.45:
        inh = dict(LOOK); inh['lean'] = 16; inh['hr'] = -4; inh['beak'] = 0.15; inh['crest'] = 1.0; inh['hx'] = 8.5
        p = blend(inh, CALL, backout((t - 5.6) / 0.14, 1.2))
    elif t < 6.9:
        calm2 = dict(CALM); calm2['crest'] = 0.1
        p = blend(CALL, calm2, ss((t - 6.45) / 0.3))
    else:
        calm2 = dict(CALM); calm2['crest'] = 0.1
        k = nibble(t, 7.05)
        p = blend(calm2, NIB, k)
    p['shriek'] = 5.62 <= t < 6.5
    p['eye'] = 'arch' if 7.6 <= t < 8.25 else 'dot'
    # the scream buzz: a small head shake, zero at the still's moment
    p['bdx'] = 0; p['bdy'] = 0
    if 5.7 <= t < 6.45: p['hx'] += 1.6 * math.sin(2 * math.pi * 18 * (t - T_STILL))
    # burst: pops with an overshoot at 5.6, shrinks away at 6.45
    if 5.6 <= t < 6.45: p['burst'] = backout((t - 5.6) / 0.18, 2.2)
    elif 6.45 <= t < 6.65: p['burst'] = 1 - ss((t - 6.45) / 0.2)
    else: p['burst'] = 0.0
    return p

def girl_pose(t):
    g = dict(gx=-10, gy=1016, face=1, plate=True, lf=10, ln=-14, ft=14, arm=0, ghr=4, gvis=True)
    if t < 1.7:   # leaving, empty-handed, facing left
        u = max(0.0, t - 0.05)
        start = ss(t / 0.35)
        phi = 2 * math.pi * 1.05 * u
        g.update(face=-1, plate=False, gx=150 - 300 * (u / 1.65) ** 1.1, ghr=0)
        g['lf'] = 13 * math.sin(phi) * start; g['ln'] = -13 * math.sin(phi) * start; g['ft'] = 12 * max(0, math.sin(phi)) * start
        g['arm'] = 16 * math.sin(phi) * start
        g['gy'] = 1016 - 3 * abs(math.cos(phi)) * start
        return g
    if t < 5.3:
        g['gvis'] = False; return g
    # back in with the eggs: constant pace through the still's moment, then slowing to a stop
    v = 160.0
    if t <= T_STILL + 0.5:
        x = -10 + v * (t - T_STILL); amp = 1.0
    else:
        u = min(1.0, (t - T_STILL - 0.5) / 0.9)
        x = -10 + v * 0.5 + v * 0.9 * (u - u * u / 2); amp = 1 - ss(u)
    phi = math.pi / 2 + 2 * math.pi * 1.05 * (t - T_STILL)
    g['gx'] = x
    lf = 12 * math.sin(phi); ln = -12 * math.sin(phi); ft = 14 * max(0, math.sin(phi))
    near = max(0.0, 1 - abs(t - T_STILL) / 0.25)      # lock to the still's exact legs at 6.1
    g['lf'] = mix(lf * amp, 10, near); g['ln'] = mix(ln * amp, -14, near); g['ft'] = mix(ft * amp, 14, near)
    g['gy'] = 1016 - 3 * abs(math.cos(phi)) * amp * (1 - near)
    g['ghr'] = 4 + 5 * ss((t - 7.3) / 0.5)          # she glances down at the bird
    return g

def params(t):
    p = bird_pose(t); p.update(girl_pose(t))
    cap = ss((t - 8.0) / 0.8)
    return p, cap

if __name__ == '__main__':
    p, c = params(T_STILL)
    bad = {k: (p[k], STILL[k]) for k in STILL if (abs(p[k] - STILL[k]) > 1e-6 if isinstance(STILL[k], (int, float)) and not isinstance(STILL[k], bool) else p[k] != STILL[k])}
    print('at', T_STILL, 'differs from STILL:', bad)
