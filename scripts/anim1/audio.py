# Sound for "Mighty dreams": room hum, breathing, bubble bloops, swoop and wingbeat whooshes,
# the tiny sleepy "peep", tippy-tap re-grip and a soft fluff-settle. Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim1')
from frames import POP, PUFF, SWOOP, FLAP0, BEAT, NBEAT, PEEP, TAPS, SETTLE, DUR
SR = 48000
out = np.zeros(int(SR * DUR))
rng = np.random.default_rng(5)


def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i)
    out[i:i+n] += gain * sig[:n]


bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
T = np.arange(len(out)) / SR

# ---- room tone: a faint low hum of a quiet house at night ----
out += lp(rng.standard_normal(len(out)), 180) * 0.03 + np.sin(2 * np.pi * 60 * T) * 0.002

# ---- breathing: soft airy noise on each inhale, in step with her breathing (period 1.7 s) ----
br = np.sin(2 * np.pi * T / 1.7)
inhale = np.clip(np.gradient(br), 0, None); inhale /= inhale.max()
out += bp(rng.standard_normal(len(out)), 500, 2200) * inhale ** 2 * 0.06


# ---- bloops: a soft round pop rising in pitch, one per trail circle ----
def bloop(f0, f1, d=0.09):
    n = int(d * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / d) ** 0.6
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.5 * 0.5
for i, tp in enumerate(POP):
    add(bloop(320 + 90 * i, 720 + 140 * i), tp, 0.55)


# ---- puff: the bubble opening, a soft airy swell with a low bloop under it ----
def puff(d=0.45):
    n = int(d * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 300, 2400) * np.minimum(1, t / 0.06) * np.exp(-t * 7) * 0.35
add(puff(), PUFF, 0.6)
add(bloop(200, 420, 0.16), PUFF, 0.9)


# ---- whoosh: noise through a band that rises and falls, for the swoop and each wingbeat ----
def whoosh(d, lo0, lo1, gain):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = rng.standard_normal(n); y = np.zeros(n); zi = np.zeros(4); blk = 256
    for s in range(0, n, blk):
        k = math.sin(math.pi * s / n)
        lo = lo0 + (lo1 - lo0) * k; hi = lo * 2.6
        b, a = butter(2, [lo / (SR / 2), min(hi, 20000) / (SR / 2)], 'band')
        seg, zi = lfilter(b, a, x[s:s+blk], zi=zi); y[s:s+blk] = seg
    env = np.sin(np.pi * u) ** 2 * (1 - 0.3 * u)
    return y * env * gain
add(whoosh(0.75, 250, 900, 0.5), SWOOP - 0.05)
for k in range(NBEAT):
    add(whoosh(0.32, 180, 650, 0.75), FLAP0 + k * BEAT + 0.02)


# ---- the peep: one tiny, sleepy cockatiel chirp, rising then dipping ----
def peep(d=0.16):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = 2700 + 900 * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - 300 * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    env = np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1)
    return s * env * 0.45
add(peep(), PEEP, 0.75)


# ---- tippy taps (the approved recipe): her feet re-gripping the chair ----
def tap(pitch):
    n = int(0.02 * SR); t = np.arange(n) / SR
    click = lfilter(*butter(4, 1100 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-t * 2100)
    ring = np.sin(2 * np.pi * pitch * 0.6 * t) * np.exp(-t * 750) * 0.45
    return (click + ring) * 1.1
for k, t0 in enumerate(TAPS):
    add(tap((2600 if k % 2 else 2200) * rng.uniform(0.95, 1.05)), t0, 0.22)
# a soft fabric creak as she sways on the padded chair back
n = int(0.5 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 250, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 22 * t)) * np.sin(np.pi * t / 0.5) ** 2 * 0.06, TAPS[0] - 0.12)

# ---- settle: a soft fluff-up, low airy noise ----
n = int(0.35 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 200, 1400) * np.sin(np.pi * t / 0.35) ** 2 * 0.12, SETTLE)

# fade in and out
fi = int(0.3 * SR); out[:fi] *= np.linspace(0, 1, fi)
fo = int(0.8 * SR); out[-fo:] *= np.linspace(1, 0, fo)
out = out / max(1e-9, np.max(np.abs(out))) * 0.89
from scipy.io import wavfile
wavfile.write('/home/claude/anim1/sfx.wav', SR, (out * 32767).astype(np.int16))


def lvl(a, b):
    s = out[int(a * SR):int(b * SR)]; return round(float(np.max(np.abs(s))), 3), round(float(np.sqrt(np.mean(s ** 2))), 4)
for name, a, b in [('room+breath', 0.4, 1.4), ('bloop', POP[0], POP[0] + 0.09), ('puff', PUFF, PUFF + 0.3), ('swoop', SWOOP, SWOOP + 0.6),
                   ('flap', FLAP0, FLAP0 + 0.32), ('peep', PEEP, PEEP + 0.16), ('taps', TAPS[0], TAPS[0] + 0.02), ('settle', SETTLE, SETTLE + 0.35)]:
    print(name, lvl(a, b))
