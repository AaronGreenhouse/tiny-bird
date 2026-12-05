# Timeline for "Tiny bird. Stealth master." (animated), 9 s at 30 fps. params(t) -> (scene settings, caption opacity).
#  0.0-1.0  the boy waves (airy swishes); mid-rail, she startles, glances back at him, then snaps her eyes front
#  1.1-2.6  she tiptoes six steps along the handrail to the wall, hood ties fluttering
#  2.6-3.0  she presses her face to the wall (soft "fmp")
#  3.0-3.9  the boy leans in and waves bigger
#  4.0-4.7  the peek: her eye slides back toward him, holds, snaps front ("tik") and she presses harder
#  4.95     the boy gives up and leans back a little: a disappointed "Hmm"
#  5.5-6.55 her tail gives her away, wagging behind the rail
#  6.2-6.9  all settle into the still (T_STILL = 6.9); the caption fades in 7.0-7.8 and holds
#  0.4-6.4  a butterfly flutters past outside the window
import math
FPS, DUR, T_STILL = 30, 9.0, 6.9
WALK0, NSTEP, STEPD = 1.1, 6, 0.25
DX0 = 75.0
TW0 = 5.5                      # tail wag start
HMM = 4.95                     # the boy's disappointed Hmm
def ss(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def mix(a, b, k): return a + (b - a) * k
def hump(t, t0, d): u = (t - t0) / d; return math.sin(math.pi * u) if 0 < u < 1 else 0.0

def wave_amp(t):
    if t < 1.0: return 12 * ss(t / 0.25)
    if t < 2.9: return mix(12, 6, ss((t - 1.0) / 0.4))
    if t < 3.9: return mix(6, 18, ss((t - 2.9) / 0.25))
    if t < 4.9: return mix(18, 5, ss((t - 3.9) / 0.4))
    return mix(5, 0, ss((t - 4.9) / 0.5))                 # he gives up (Hmm)

def params(t):
    p = {}
    # ---- the boy ----
    p['W'] = wave_amp(t) * (0.375 + 0.625 * math.sin(2 * math.pi * 2.2 * t))   # swings mostly outward, never across his face
    p['BL'] = 3 * ss((t - 2.95) / 0.3) * (1 - ss((t - 3.9) / 0.4)) - 1.8 * ss((t - 4.95) / 0.4) * (1 - ss((t - 6.2) / 0.7))
    # ---- the bird ----
    if t < WALK0:
        dx = DX0
    elif t < WALK0 + NSTEP * STEPD:
        k = int((t - WALK0) / STEPD); u = (t - WALK0) / STEPD - k
        dx = DX0 * (1 - (k + ss(u)) / NSTEP)
        lift = 9 * math.sin(math.pi * u)
        p['LIFT0' if k % 2 == 0 else 'LIFT1'] = lift
        p['BOB'] = 3 * math.sin(math.pi * u)
    else:
        dx = 0.0
    p['DX'] = dx
    if 0.55 < t < 0.8: p['BOB'] = 7 * hump(t, 0.55, 0.25)                         # startle
    walk_flutter = ss((t - WALK0) / 0.2) * (1 - ss((t - 2.7) / 0.6))
    p['TI'] = 9 * walk_flutter * math.sin(2 * math.pi * 3.1 * t)
    # eye: glance back at the boy, snap front; later the peek
    eye = 0.0
    if 0.62 < t < 1.05: eye = ss((t - 0.62) / 0.08) * (1 - ss((t - 0.95) / 0.07))
    if 4.0 < t < 4.75: eye = ss((t - 4.0) / 0.35) * (1 - ss((t - 4.65) / 0.06))
    p['EYE'] = eye
    # lean: upright while walking, press into the wall, press harder after the peek
    lean = 6 * ss((t - 2.6) / 0.2) + 1.6 * hump(t, 2.72, 0.3)
    press = ss((t - 4.68) / 0.06) * (1 - ss((t - 6.2) / 0.7))
    lean += 2.2 * press
    p['LEAN'] = lean
    p['SQ'] = 0.045 * press
    # tail tell: three quick wags behind the rail
    if TW0 < t < TW0 + 1.05:
        u = t - TW0
        p['TA'] = 10 * math.sin(2 * math.pi * 3.0 * u) * math.sin(math.pi * u / 1.05) ** 0.6
    # ---- butterfly outside ----
    if 0.4 < t < 6.4:
        u = (t - 0.4) / 6.0
        p['BFV'] = 1.0
        p['BFX'] = 580 - 560 * u + 14 * math.sin(2 * math.pi * 0.6 * t)
        p['BFY'] = 250 - 26 * math.sin(math.pi * u) + 18 * math.sin(2 * math.pi * 0.45 * t + 1) + 6 * math.sin(2 * math.pi * 1.9 * t)
        p['BFF'] = 0.2 + 0.8 * abs(math.cos(2 * math.pi * 4.5 * t))
        p['BFR'] = -10 + 12 * math.sin(2 * math.pi * 0.6 * t)
    if t >= T_STILL:
        p = {}
    cap = ss((t - 7.0) / 0.8)
    return p, cap

if __name__ == '__main__':
    import sys; sys.path.insert(0, '/home/claude/anim12'); import ascene
    p, _ = params(T_STILL - 1e-9)
    print({k: round(v, 3) for k, v in p.items()})
    print('still at T_STILL:', ascene.build(params(T_STILL)[0]) == open('/home/claude/gen12/inner.svg').read())
