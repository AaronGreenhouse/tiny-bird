# Sound for "Tiny bird. Fluff factory." (animated): quiet sunny room, puff-up rustle, the shake's feather flurry,
# airy drift, a tiny "pff" and questioning chirp when the feather lands on her beak, "ah... ah...", a squeaky
# bird-sized "ACHOO!", a little after-shudder, two sniffs and a contented peep. Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim9')
from frames import DUR, TS, LAND_T1
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(9)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ---- sunny room tone, with two faint birds far away outside ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def chirp(f0, f1, d, n=1):
    t = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
for t0, f0, f1 in [(0.35, 3800, 4600), (0.52, 3900, 4700), (1.25, 4200, 3500)]:
    add(chirp(f0, f1, 0.07), t0, 0.025)

# ---- feather rustle: crackly high noise (used for the puff, the shake and the after-shudder) ----
def rustle(d, lo, hi, mod_hz=0.0, depth=0.0):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), lo, hi)
    crackle = (rng.random(n) < 0.004) * rng.standard_normal(n) * 2
    x = x + bp(crackle, lo, hi)
    if mod_hz: x *= (1 - depth) + depth * (0.5 + 0.5 * np.sin(2 * np.pi * mod_hz * t)) ** 2
    return x
# puff up (1.5-2.4 s): a soft swelling rustle
d = 0.95; t = np.arange(int(d * SR)) / SR
add(rustle(d, 1500, 6000) * sm(t / 0.7) * (1 - sm((t - 0.8) / 0.15)) * 0.5, 1.5)
# the big shake (2.5-4.1 s): a fast "brrrrt" flurry, two pulses per shake cycle, with soft low flaps
d = 1.6; t = np.arange(int(d * SR)) / SR; env = sm(t / 0.15) * (1 - sm((t - 1.35) / 0.25))
add(rustle(d, 700, 5500, 12, 0.85) * env * 1.0, 2.5)
add(bp(rng.standard_normal(len(t)), 150, 600) * (0.5 + 0.5 * np.sin(2 * np.pi * 12 * t)) ** 4 * env * 1.2, 2.5)

# ---- drifting down: a very light airy shimmer ----
d = 2.6; t = np.arange(int(d * SR)) / SR
add(bp(rng.standard_normal(len(t)), 4000, 9000) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t)) * sm(t / 0.5) * (1 - sm((t - 2.0) / 0.6)) * 0.08, 4.0)

# ---- peep (the approved "Mighty dreams" recipe), with pitch and length settings ----
def peep(d=0.16, base=2700, rise=900, fall=300):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1) * 0.45
# the feather lands on her beak: a tiny "pff", then a questioning chirp that rises
n = int(0.05 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t * 60) * 0.5, LAND_T1)
add(peep(0.12, 2600, 0, -900), LAND_T1 + 0.08, 1.0)

# ---- "ah... ah...": breathy inhales with a squeaky voiced edge, the second bigger ----
def ah(d, f0, f1, g):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 + (f1 - f0) * u; ph = 2 * np.pi * np.cumsum(f) / SR
    voice = (np.sin(ph) + 0.3 * np.sin(2 * ph)) * sm(u / 0.3) * (1 - sm((u - 0.75) / 0.25))
    breath = bp(rng.standard_normal(n), 1200, 5000) * sm(u / 0.5) * (1 - sm((u - 0.85) / 0.15))
    return (0.35 * voice + 0.6 * breath) * g
add(ah(0.2, 1500, 2100, 0.9), 6.1)
add(ah(0.26, 1600, 2500, 1.3), 6.4)

# ---- ACHOO!: a sharp "tch", then a squeaky falling "oo" and a puff of air ----
n = int(0.04 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 3000, 9000) * np.minimum(1, t / 0.003) * np.exp(-t * 70) * 4.0, TS)
d = 0.26; n = int(d * SR); t = np.arange(n) / SR; u = t / d
f = 2700 - 1000 * u ** 0.7; f = f * (1 + 0.02 * np.sin(2 * np.pi * 30 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
oo = (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.1 * np.sin(3 * ph)) * np.minimum(1, t / 0.01) * (1 - sm((u - 0.55) / 0.45))
air = bp(rng.standard_normal(n), 800, 4000) * np.exp(-t * 9)
add(oo * 2.2 + air * 1.2, TS + 0.025)
# after-shudder: a short rustle as the sneeze shakes her
d = 0.7; t = np.arange(int(d * SR)) / SR
add(rustle(d, 900, 5500, 16, 0.8) * np.exp(-t / 0.25) * 0.8, TS + 0.03)

# ---- two little sniffs, then a contented peep ----
for ts in (8.25, 8.47):
    n = int(0.09 * SR); t = np.arange(n) / SR
    add(bp(rng.standard_normal(n), 1800, 6000) * np.sin(np.pi * t / 0.09) ** 2 * 0.35, ts)
add(peep(), 8.9, 1.2)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim9/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 0.0, 1.4), ('puff', 1.6, 2.4), ('shake', 2.6, 4.0), ('drift', 4.3, 5.9), ('land', LAND_T1, LAND_T1 + 0.25),
                     ('ah2', 6.4, 6.66), ('achoo', TS, TS + 0.3), ('sniffs', 8.25, 8.6), ('peep', 8.9, 9.06)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:7s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
