# Sound for "Tiny bird. Pure dinosaur." (animated): quiet sunny room, a sleeve rustle as the girl's hand reaches in,
# a feather flick as her crest shoots up, a puff-up rustle and a rising hiss as she rears, a harsh scratchy
# "SKREEE!", a whoosh as the hand yanks back, a settling rustle, a pleased fluff and a satisfied peep. Writes sfx.wav.
import numpy as np, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim5')
from frames import DUR, TS
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(5)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def tt(d): return np.arange(int(d * SR)) / SR

# ---- sunny room tone, with faint birds far away outside ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def chirp(f0, f1, d):
    t = tt(d); f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
for t0, f0, f1 in [(0.3, 3800, 4600), (0.47, 3900, 4700), (1.4, 4200, 3500), (8.6, 4000, 4700)]:
    add(chirp(f0, f1, 0.07), t0, 0.025)

def rustle(d, lo, hi, mod_hz=0.0, depth=0.0):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), lo, hi) + bp((rng.random(n) < 0.004) * rng.standard_normal(n) * 2, lo, hi)
    if mod_hz: x *= (1 - depth) + depth * (0.5 + 0.5 * np.sin(2 * np.pi * mod_hz * t)) ** 2
    return x
def whoosh(d, lo0, lo1, hi_ratio=3.0):
    # noise through a band whose low edge glides lo0 -> lo1 (block-wise filter)
    n = int(d * SR); x = rng.standard_normal(n); y = np.zeros(n); blk = 480
    for i in range(0, n, blk):
        u = i / n; lo = lo0 + (lo1 - lo0) * u
        y[i:i+blk] = bp(x[max(0, i-2000):i+blk], lo, lo * hi_ratio)[-len(x[i:i+blk]):]
    t = np.arange(n) / SR; return y * np.sin(np.pi * t / d) ** 2

# ---- the girl's hand slides in: a soft sleeve rustle ----
d = 1.15; t = tt(d)
add(bp(rng.standard_normal(len(t)), 300, 2500) * sm(t / 0.3) * (1 - sm((t - 0.8) / 0.35)) * 0.12, 1.9)
# her crest shoots up: a tiny feather flick
d = 0.12; t = tt(d)
add(rustle(d, 2500, 7000) * np.exp(-t * 30) * 0.5, 2.3)
# ---- rearing up: swelling feather rustle and a rising hiss ----
d = 0.95; t = tt(d)
add(rustle(d, 1200, 6000) * sm(t / 0.6) * (1 - sm((t - 0.8) / 0.15)) * 0.45, 3.0)
d = 0.98; t = tt(d); u = t / d
hiss = bp(rng.standard_normal(len(t)), 2500, 9000) + 0.5 * bp(rng.standard_normal(len(t)), 1200, 3000)
add(hiss * sm(u / 0.5) * (0.6 + 0.4 * u) * (1 - sm((u - 0.92) / 0.08)) * 0.22, 3.2)

# ---- SKREEE!: a harsh, scratchy cockatiel shriek, rough and buzzy ----
d = 1.15; t = tt(d); u = t / d
f = 2500 + 700 * sm(u / 0.12) - 250 * u            # quick rise, slight sag
f = f * (1 + 0.03 * np.sin(2 * np.pi * 23 * t) + 0.01 * rng.standard_normal(len(t)).cumsum() / np.sqrt(len(t)) * 30)
ph = 2 * np.pi * np.cumsum(f) / SR
tone = np.sin(ph) + 0.55 * np.sin(2 * ph + 0.4) + 0.3 * np.sin(3 * ph) + 0.15 * np.sin(4 * ph)
rough = 0.55 + 0.45 * np.sign(np.sin(2 * np.pi * 85 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * t))  # buzzy, scratchy pulses
grit = bp(rng.standard_normal(len(t)), 2000, 7000)
env = np.minimum(1, t / 0.015) * (1 - sm((u - 0.72) / 0.28))
add((tone * rough * 0.7 + grit * 0.45) * env * 1.0, TS)
# the hand yanks back: a quick whoosh
add(whoosh(0.35, 400, 1500), TS + 0.03, 0.5)

# ---- settling down: wings fold with a soft rustle, then a pleased fluff and a satisfied peep ----
d = 0.9; t = tt(d)
add(rustle(d, 1000, 5000) * np.sin(np.pi * t / d) ** 2 * 0.25, 6.4)
d = 0.55; t = tt(d)
add(rustle(d, 700, 5500, 12, 0.85) * np.sin(np.pi * t / d) * 0.6, 7.45)
def peep(d=0.16, base=2700, rise=900, fall=300):
    t = tt(d); u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1) * 0.45
add(peep(), 8.05, 0.8)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim5/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 0.0, 1.8), ('sleeve', 2.1, 2.8), ('flick', 2.3, 2.42), ('hiss', 3.5, 4.1), ('skreee', TS, TS + 0.9),
                     ('settle', 6.5, 7.2), ('fluff', 7.5, 8.0), ('peep', 8.05, 8.21)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:7s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
