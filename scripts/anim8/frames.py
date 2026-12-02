# Timeline for the "Mighty dreams" animation: time (s) -> scene settings and caption opacity.
import math
FPS = 30
DUR = 9.0

# key times (the sound script imports these)
POP = [1.5, 1.75, 2.0]          # trail circles pop, nearest her head first
PUFF = 2.2                      # bubble puffs open (to 2.7)
SWOOP = 2.7                     # eagle swoops in (to 3.45)
FLAP0, BEAT, NBEAT = 3.45, 0.5, 3   # three wingbeats, 3.45 to 4.95
CRY = 5.05                      # head back, beak open (to 5.75)
PEEP = 5.3
WOB = 5.8                       # her wobble (to 6.8)
TAPS = [5.95, 6.2, 6.45, 6.62]  # feet shuffle and re-grip
SETTLE = 6.72
LAND = 7.1                      # eagle reaches the still's pose
CAP0, CAP1 = 7.1, 7.9           # caption fade


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ss(a, b, t):
    u = clamp((t - a) / (b - a)); return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return a + (b - a) * u


def back_out(u, s=2.2):
    u = clamp(u); u -= 1; return 1 + u * u * ((s + 1) * u + s)


def bump(a, b, c, d, t):
    return ss(a, b, t) * (1 - ss(c, d, t))


def params(t):
    p = {}
    # breathing, slow and steady
    p['BR'] = math.sin(2 * math.pi * t / 1.7)

    # z z Z: rise in one by one, vanish at the wobble, come back once she's settled
    for i in range(3):
        a0 = 0.15 + 0.4 * i
        a1 = SETTLE + 0.35 + 0.35 * i
        up = ss(a0, a0 + 0.6, t)
        gone = ss(WOB + 0.05, WOB + 0.2, t)
        back = ss(a1, a1 + 0.6, t)
        if t < WOB:
            a, d = up, 30 * (1 - up)
        else:
            a, d = (1 - gone) + back * gone, (30 * (1 - back)) if gone > 0.99 else 0
        p[f'Z{i}'] = a; p[f'ZD{i}'] = d

    # bubble
    for i, tp in enumerate(POP):
        p[f'T{i}'] = back_out((t - tp) / 0.22) if t >= tp else 0
    p['BS'] = back_out((t - PUFF) / 0.5, 0.9) if t >= PUFF else 0
    p['CX'] = 36 * (1 - ss(PUFF, LAND + 0.4, t))

    # eagle path
    if t < SWOOP:
        ex, ey, eb = -620, 190, -18
    elif t < FLAP0:
        u = 1 - (1 - clamp((t - SWOOP) / (FLAP0 - SWOOP))) ** 2.2
        ex, ey, eb = lerp(-620, -80, u), lerp(190, 34, u), lerp(-18, -5, u)
    elif t < CRY:
        u = ss(FLAP0, CRY, t)
        ex, ey, eb = lerp(-80, -26, u), lerp(34, -12, u), lerp(-5, 0, u)
    else:
        u = ss(WOB + 0.75, LAND, t)
        ex, ey, eb = lerp(-26, 0, u), lerp(-12, 0, u), 0
    # wings: a slight glide dihedral, then three full beats
    wa = 8
    tw = 0
    if FLAP0 <= t < FLAP0 + BEAT * NBEAT:
        u = (t - FLAP0) / BEAT
        env = ss(FLAP0, FLAP0 + 0.12, t) * (1 - ss(FLAP0 + BEAT * NBEAT - 0.15, FLAP0 + BEAT * NBEAT, t))
        ph = 2 * math.pi * u
        wa = 8 + env * 30 * math.cos(ph) - env * 8
        ey += -9 * math.sin(ph) * env                 # body lifts on each downstroke
        tw = 7 * max(0.0, math.sin(ph)) * env         # her real wing twitches along
    # the mighty cry
    cry = bump(CRY, CRY + 0.15, CRY + 0.55, CRY + 0.7, t)
    wa = lerp(wa, 16, cry) if t < WOB else wa
    p['HT'] = -18 * cry
    p['OB'] = cry
    p['PB'] = 0.8 * bump(PEEP - 0.05, PEEP + 0.03, PEEP + 0.14, PEEP + 0.25, t)

    # her wobble: a damped forward sway, the eagle lurches with her
    sw = 0
    if WOB <= t <= WOB + 1.0:
        u = t - WOB
        sw = 12 * math.exp(-3.0 * u) * math.sin(2 * math.pi * u / 0.5)
        eb += 0.9 * sw
        wa = lerp(8, 8 + 14 * math.sin(2 * math.pi * u / 0.25) * math.exp(-3 * u), 1 - ss(WOB + 0.7, WOB + 1.0, t))
        tw = max(tw, 0.6 * abs(sw))
    if t >= WOB + 1.0:
        wa = 8
    wa = lerp(wa, 0, ss(WOB + 0.75, LAND, t))
    p['SW'] = sw
    p['EX'], p['EY'], p['EB'], p['WA'] = ex, ey, eb, wa
    p['TW'] = tw

    # feet shuffle: front foot steps forward and back, back foot steps in between
    f1 = 8 * (ss(TAPS[0] - 0.08, TAPS[0], t) - ss(TAPS[2] - 0.08, TAPS[2], t))
    f2 = -6 * (ss(TAPS[1] - 0.08, TAPS[1], t) - ss(TAPS[3] - 0.08, TAPS[3], t))
    p['F1'], p['F2'] = f1, f2

    # the sleepy smile once she has settled
    p['SM'] = ss(SETTLE, SETTLE + 0.5, t)

    cap = ss(CAP0, CAP1, t)
    return p, cap
