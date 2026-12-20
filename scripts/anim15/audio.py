# Sound for "Tiny bird. Fluffy potato." (animated): the pan sizzling on the counter, the girl humming a little tune
# with her back turned, the bird's quiet "prrp?", a wing whoosh for each hop, toe taps, a "tik" as she plucks a
# wedge, a soft landing in the potatoes and a feather rustle as she fluffs up, a sleeve rustle as the girl turns and
# reaches, the bird's contented chirr (which gives her away), "Huh?", three crunches, a gulp and a last happy chirr.
# Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim15')
from frames import (DUR, CREST_UP, TURN1, HOP1, PLUCK, TURN2, HOP2, WRIG, G_TURN, G_REACH, CHIRR1, Q_POP,
                    CRUNCHES, GULP, CHIRR2)
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(15)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def reson(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], x)

# ---- kitchen room tone ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02

# ---- the pan sizzling: a steady hiss of fine crackle plus sparse little pops ----
hiss = bp(rng.standard_normal(len(out)), 2500, 9000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 0.37 * T)))
crk = np.zeros(len(out))
for i in rng.integers(0, len(out) - 400, 900):
    m = int(rng.uniform(0.001, 0.004) * SR); crk[i:i+m] += rng.standard_normal(m) * rng.uniform(0.3, 1)
out += hiss * 0.005 + bp(crk, 1800, 9000) * 0.02

# ---- the girl humming a little tune (closed-mouth hum: the "Hmm" voice, pitched to her and sung) ----
def voice(d, f0, formants, amp=0.5):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    F0 = f0(u) * (1 + 0.01 * np.sin(2 * np.pi * 5.5 * t)); ph = 2 * np.pi * np.cumsum(F0) / SR
    fm = formants(u); s = np.zeros(n)
    for k in range(1, 24):
        fk = k * F0; a = np.zeros(n)
        for (F, B, g) in fm: a += g / (1 + ((fk - F) / B) ** 2)
        a *= (fk < 5000) / k ** 0.6; s += a * np.sin(k * ph)
    s *= np.minimum(1, t / 0.03) * np.clip((d - t) / 0.06, 0, 1)
    return s / np.abs(s).max() * amp
HUM = lambda u: [(300, 80, 1.0), (1100, 250, 0.12), (2400, 300, 0.05)]
NOTES = [(0.15, 0.32, 294), (0.5, 0.32, 330), (0.85, 0.5, 370), (1.45, 0.3, 330), (1.8, 0.6, 294),
         (2.6, 0.32, 294), (2.95, 0.32, 330), (3.3, 0.45, 392), (3.82, 0.3, 370), (4.15, 0.55, 330)]
for (t0, d, f) in NOTES:
    add(lp(voice(d, lambda u, f=f: f * (1 + 0.01 * u), HUM, 0.5), 2500), t0, 0.16)

# ---- her quiet "prrp?" as the crest flicks up (the peep recipe with a trill) ----
def chirp(d=0.15, base=2900, rise=1000, trill=0):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * u ** 1.5
    f = f * (1 + 0.015 * np.sin(2 * np.pi * 30 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    am = 1 if not trill else (0.55 + 0.45 * np.sin(2 * np.pi * trill * t))
    return s * am * np.minimum(1, t / 0.01) * np.clip((d - t) / 0.04, 0, 1) * 0.45
add(chirp(0.18, 2500, 800, trill=38), CREST_UP + 0.02, 0.35)

# ---- feather ruffles (turning round) and wing whooshes (hops) ----
def ruffle(d=0.18, lo=1500, hi=6000):
    n = int(d * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), lo, hi) * np.sin(np.pi * t / d) ** 2 * 0.25
def whoosh(d=0.32, lo0=180, lo1=650):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d; x = rng.standard_normal(n); s = np.zeros(n)
    for k in range(0, n, 480):
        lo = lo0 + (lo1 - lo0) * math.sin(math.pi * k / n); seg_ = x[k:k+480]
        s[k:k+len(seg_)] = bp(seg_, lo, lo * 4)
    return s * np.sin(np.pi * u) ** 2 * 0.5
add(ruffle(), TURN1 - 0.05, 0.6); add(ruffle(), TURN2 - 0.05, 0.6)
add(whoosh(), HOP1[0], 0.45); add(whoosh(), HOP2[0], 0.45)

# ---- tippy taps on the worktop as she lands, and her toes as she leans in ----
def tap(f=1500):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1100, 6000) * np.exp(-t * 2100) + np.sin(2 * np.pi * f * t) * np.exp(-t * 750) * 0.35) * 0.3
add(tap(1450), HOP1[1] - 0.01); add(tap(1650), HOP1[1] + 0.07); add(tap(1500), 2.9); add(tap(1600), 2.97)

# ---- the pluck: a tiny "tik" of beak on the wedge and a sizzle spit from the pan ----
def tik():
    n = int(0.04 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 180) + bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t * 500) * 0.8) * 0.2
add(tik(), PLUCK - 0.01)
spit = bp(rng.standard_normal(int(0.25 * SR)), 2000, 9000) * np.exp(-np.arange(int(0.25 * SR)) / SR * 14) * 0.08
add(spit, PLUCK + 0.02)

# ---- landing in the potatoes: a soft feathery "fmp" and a knock of potatoes shifting ----
def fmp():
    n = int(0.11 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 150, 700) * np.sin(np.pi * t / 0.11) ** 2 + bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t * 40) * 0.3) * 0.5
def knock(f=180):
    n = int(0.09 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 60) + bp(rng.standard_normal(n), 300, 1500) * np.exp(-t * 120) * 0.5) * 0.25
add(fmp(), HOP2[1] - 0.02); add(knock(170), HOP2[1] + 0.02); add(knock(210), WRIG[0] + 0.3, 0.7)

# ---- fluffing up: a swelling feather rustle (the "Fluff factory" puff-up) ----
d = WRIG[1] - WRIG[0]; n = int(d * SR); t = np.arange(n) / SR
fl = bp(rng.standard_normal(n), 1500, 6000) * np.sin(np.pi * t / d) ** 1.5 * (0.7 + 0.3 * np.abs(np.sin(2 * np.pi * 4 * t)))
add(fl * 0.12, WRIG[0])

# ---- the girl turns and reaches: a sleeve rustle ----
d = G_REACH[1] - G_TURN; n = int(d * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 300, 2500) * np.sin(np.pi * t / d) ** 2 * 0.06, G_TURN)

# ---- contented chirr (gives her away), "Huh?", crunches, gulp and a last happy chirr ----
add(chirp(0.36, 2200, 180, trill=28), CHIRR1, 0.55)
def huh():
    hd, vd = 0.11, 0.42
    nh, nv = int(hd * SR), int(vd * SR)
    hn = rng.standard_normal(nh) * np.linspace(0.2, 1, nh)
    h = sum(reson(hn, F, B) * g for F, B, g in [(640, 200, 1), (1190, 250, 0.6), (2390, 300, 0.3)])
    t = np.arange(nv) / SR
    f0 = 190 + 120 * (t / vd) ** 1.6          # her voice: higher than the man's 120 -> 210 Hz
    ph = np.cumsum(f0) / SR
    src = (ph % 1.0); src = np.where(src < 0.6, np.sin(np.pi * src / 0.6) ** 2, 0)
    src = np.diff(src, prepend=0) * 40
    src += rng.standard_normal(nv) * 0.05
    v = reson(src, 700, 90) + 0.7 * reson(src, 1250, 110) + 0.35 * reson(src, 2600, 160) + 0.15 * reson(src, 3400, 250)
    v *= np.minimum(1, t / 0.03) * np.clip((vd - t) / 0.12, 0, 1)
    h = h / np.max(np.abs(h)) * 0.25; v = v / np.max(np.abs(v)) * 0.8
    sig = np.concatenate([h, v]); sig[nh-200:nh] *= np.linspace(1, 0.6, 200)
    return sig
add(huh(), Q_POP - 0.1, 0.55)
def crunch(dd=0.16):
    n = int(dd * SR); s = np.zeros(n)
    for k in range(11):
        i = int(rng.uniform(0, dd * 0.8) * SR); m = int(0.012 * SR)
        s[i:i+m] += bp(rng.standard_normal(m), 1800, 7000)[:len(s[i:i+m])] * np.exp(-np.arange(m)[:len(s[i:i+m])] / SR * 300) * rng.uniform(0.4, 1)
    return s * 0.4
for c in CRUNCHES: add(crunch(), c)
n = int(0.12 * SR); t = np.arange(n) / SR
gulp = np.sin(2 * np.pi * np.cumsum(520 - 260 * t / 0.12) / SR) * np.sin(np.pi * t / 0.12) * 0.3
add(gulp, GULP, 0.6)
add(chirp(0.34, 2300, 200, trill=30), CHIRR2, 0.6)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim15/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('sizzle', 4.6, 4.8), ('hum', 0.85, 1.3), ('prrp', CREST_UP, CREST_UP + 0.2), ('whoosh', HOP1[0], HOP1[0] + 0.32),
                     ('tik', PLUCK - 0.01, PLUCK + 0.05), ('fluff', WRIG[0], WRIG[1]), ('chirr', CHIRR1, CHIRR1 + 0.36),
                     ('huh', Q_POP - 0.1, Q_POP + 0.45), ('crunch', CRUNCHES[0], CRUNCHES[0] + 0.16), ('gulp', GULP, GULP + 0.12), ('chirr2', CHIRR2, CHIRR2 + 0.34)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:8s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
