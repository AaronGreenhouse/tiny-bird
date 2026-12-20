# Timeline for "Tiny bird. Fluffy potato." (animated). params(t) -> (pose dict for ascene.build, caption opacity).
# The girl hums with her back turned; the bird wakes, hops out, plucks a fried wedge from the pan, hops back in and
# fluffs up into a potato; the girl turns and reaches in by feel, the bird's contented chirr makes her look: "?",
# "Huh?" (the still, at T_STILL); then the bird slurps the wedge down in front of her and the caption fades in.
import math
FPS, DUR = 30, 9.6
T_STILL = 6.9

def sm(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, u): return a + (b - a) * u
def seg(t, a, b): return sm((t - a) / (b - a))

# key times (also used by audio.py)
EYE_OPEN, CREST_UP, TURN1 = 1.0, 1.08, 1.55
HOP1 = (1.75, 2.2)
LEAN_IN, PLUCK, LEAN_OUT = (2.28, 2.56), 2.58, (2.62, 2.9)
TURN2 = 2.98
HOP2 = (3.08, 3.52)
WRIG = (3.56, 4.3)
EYES_SHUT = 4.42
G_TURN = 4.85
G_REACH = (5.0, 5.85)
CHIRR1 = 6.0
G_LOOK = 6.18
Q_POP = 6.5
SLURP = (7.1, 7.7); CRUNCHES = [7.14, 7.34, 7.54]
GULP = 7.76
CHIRR2 = 7.98
CAP = (8.15, 8.95)

# the girl's arm: hanging at her side (lineup arm, her own frame) and the still's reach
S_ = 49 * 1.3 / 54; H_ = 731 * 1.3; GX, FLOOR = 196, 1190
HANG = dict(ELX=GX - 8 * S_, ELY=FLOOR - 0.615 * H_, HX=GX + 8 * S_ - 6, HY=FLOOR - 0.485 * H_ + 6, HA=0)
REACH = dict(ELX=276, ELY=550, HX=412, HY=456, HA=45)

BOWL = (604, 600); PERCH = (724, 662)        # feet in the bowl (still) and on the worktop by the pan

def params(t):
    p = {}
    # ---------------- the girl ----------------
    if t < G_TURN:
        p.update(GFACE=-1, GEXP='hum', GT=round(2 + 3 * math.sin(2 * math.pi * 1.1 * t), 2), Q=0, **HANG)
    else:
        p['GFACE'] = 1
        u = seg(t, *G_REACH)
        for k in REACH:
            p[k] = REACH[k] if u >= 1 else lerp(HANG[k], REACH[k], u)
        if t < G_LOOK:
            p.update(GEXP='hum', GT=round(lerp(-2, 2, seg(t, G_TURN, G_REACH[1])), 2), Q=0)
        else:
            p.update(GEXP='surprise', GT=round(lerp(2, 6, seg(t, G_LOOK, G_LOOK + 0.2)), 2))
            q = (t - Q_POP) / 0.16
            p['Q'] = 0 if q <= 0 else (1.0 if q >= 1 else round(q, 3))
    # ---------------- the bird ----------------
    breath = lambda: 44 + 1.6 * math.sin(2 * math.pi * (t - T_STILL) / 1.7)
    if t < EYE_OPEN:
        p.update(EYE='happy', FRY=0, EXTRA=1, HD=round(breath(), 2))
    elif t < TURN1:
        u = seg(t, CREST_UP, CREST_UP + 0.18); v = seg(t, EYE_OPEN + 0.1, TURN1)
        p.update(EYE='open', FRY=0, EXTRA=1, CR=round(lerp(-8, 12, u), 2), HD=round(lerp(44, 22, v), 2),
                 PUFF=round(lerp(1, 0.6, v), 3), HTILT=round(lerp(-6, 0, v), 2))
    elif t < HOP2[0]:
        p.update(EYE='open', FACE=1 if t < TURN2 else -1, CR=0, HTILT=0)
        u = seg(t, *HOP1); r = min(1.0, max(0.0, (t - HOP1[0]) / (HOP1[1] - HOP1[0])))
        p['FX'] = lerp(BOWL[0], PERCH[0], u); p['FY'] = lerp(BOWL[1], PERCH[1], u) - 90 * math.sin(math.pi * r)
        p.update(PUFF=round(lerp(0.6, 0, u), 3), HD=round(lerp(22, 0, u), 2), TR=round(lerp(88, 40, u), 2), TS=round(lerp(1.15, 1, u), 3),
                 LAYER='front' if r > 0.3 else 'in', FEET=1 if r > 0.3 else 0, TUCK=round(math.sin(math.pi * r), 3) if r < 1 else 0,
                 CR=round(lerp(12, 0, u), 2))
        lean = 40 * seg(t, *LEAN_IN) * (1 - seg(t, *LEAN_OUT))
        p.update(LEAN=round(lean, 2), HR=round(lean * 25 / 40, 2))
        got = t >= PLUCK
        p.update(EXTRA=0 if got else 1, FRY=1.0 if got else 0)
    else:
        p.update(FRY=1.0, EXTRA=0, FACE=-1)
        r = min(1.0, (t - HOP2[0]) / (HOP2[1] - HOP2[0])); u = seg(t, *HOP2)
        p['FX'] = lerp(PERCH[0], BOWL[0], u); p['FY'] = lerp(PERCH[1], BOWL[1], u) - 90 * math.sin(math.pi * r)
        if r < 1:
            p.update(EYE='open', PUFF=0, HD=0, TR=40, TS=1, CR=0, HTILT=0, LAYER='front' if r < 0.7 else 'in',
                     FEET=1 if r < 0.7 else 0, TUCK=round(math.sin(math.pi * r), 3))
        else:
            w = seg(t, *WRIG)
            if w < 1:
                d = t - WRIG[0]
                p.update(EYE='open', PUFF=round(w, 3), HD=round(44 * w, 2), TR=round(lerp(40, 88, w), 2), TS=round(lerp(1, 1.15, w), 3),
                         CR=round(-8 * w, 2), HTILT=round(-6 * w, 2), WIG=round(6 * math.sin(2 * math.pi * 4 * d) * (1 - w), 2))
            else:
                p['EYE'] = 'open' if t < EYES_SHUT - 0.1 else ('half' if t < EYES_SHUT else 'happy')
                if t > EYES_SHUT and abs(t - T_STILL) > 1e-9:
                    p['HD'] = round(breath(), 2)
                    if t > T_STILL - 1e-9 and t < GULP + 0.3:
                        pass
                # slurping the wedge after the still
                if t >= SLURP[0]:
                    f = 1 - seg(t, *SLURP)
                    p['FRY'] = 0 if t >= SLURP[1] else round(f, 3)
                    p['HR'] = round(sum(-4 * math.exp(-((t - c) / 0.06) ** 2) for c in CRUNCHES), 2)
                if t >= GULP:
                    p['HD'] = round(breath() + 5 * math.exp(-((t - GULP - 0.05) / 0.07) ** 2), 2)
    # steam drifts, back in place at the still
    st = (t - T_STILL) * 0.8
    p['STEAM'] = 0.0 if abs(st) < 1e-9 else st
    cap = seg(t, *CAP)
    if abs(t - T_STILL) < 1e-9:
        return {}, cap
    return p, round(cap, 3)
