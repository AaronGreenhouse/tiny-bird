# Sound for "Tiny bird. Total bliss." (animated): quiet sunny room, soft fingernail scritches in time with the
# girl's hand, a contented chirr, soft bloops as hearts pop out, a questioning chirp when the scritches stop,
# two feathery head bumps, and a quiet beak grind (the sound of a perfectly content cockatiel). Writes sfx.wav.
import numpy as np, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim3')
from frames import DUR, params, T_PAUSE, BUMPS, HEART_T
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(3)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
level = {}
def mark(name, sig): level[name] = sig

# ---- sunny room tone, with faint birds far away outside ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def chirp(f0, f1, d):
    t = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
for t0, f0, f1 in [(0.3, 3800, 4600), (0.47, 3900, 4700), (5.0, 4200, 3500), (8.1, 3900, 4500)]:
    add(chirp(f0, f1, 0.07), t0, 0.02)

# ---- scritches: soft fingernail-in-feathers noise, one stroke per half turn of the hand, following its amplitude ----
sa = np.interp(T, np.arange(0, DUR, 0.01), [params(t)[0]['SA'] for t in np.arange(0, DUR, 0.01)])
w = 2 * np.pi * 3.2 * T
stroke = np.abs(np.sin(w)) ** 3
scr = bp(rng.standard_normal(len(T)), 2500, 7000) + 0.5 * bp(rng.standard_normal(len(T)), 900, 2500)
out += scr * stroke * sa * 0.075

# ---- peep (the approved "Mighty dreams" recipe) ----
def peep(d=0.16, base=2700, rise=900, fall=300):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1) * 0.45
# contented chirr as her eye closes: a soft, low trill
def chirr(d, f0, f1, rate=26):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 + (f1 - f0) * u; ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + 0.2 * np.sin(2 * ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 2
    return s * sm(u / 0.15) * (1 - sm((u - 0.6) / 0.4)) * 0.45
add(chirr(0.42, 2100, 1700), 1.0, 0.7)
add(chirr(0.36, 2000, 1650), 6.0, 0.55)

# ---- hearts: soft bloops (the bubble recipe from "Mighty dreams", quieter), rising in pitch ----
def bloop(f0, f1, d=0.09):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d)
add(bloop(380, 760), 2.6, 0.14)
for (t0, _), (f0, f1) in zip(HEART_T, [(420, 820), (500, 950), (580, 1100)]):
    add(bloop(f0, f1), t0 + 0.05, 0.14)

# ---- the scritches stop: crest flick (a tiny rustle) and a questioning chirp that rises ----
n = int(0.12 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 1500, 6000) * np.sin(np.pi * t / 0.12) ** 2 * 0.25, T_PAUSE + 0.02)
add(peep(0.13, 2600, 0, -950), T_PAUSE + 0.12, 1.0)
# ---- two head bumps into the hand: soft feathery "fmp"s ----
for tb in BUMPS:
    n = int(0.11 * SR); t = np.arange(n) / SR
    fmp = bp(rng.standard_normal(n), 150, 700) * np.sin(np.pi * t / 0.11) ** 2 * 1.4 + bp(rng.standard_normal(n), 2000, 6000) * np.exp(-t * 40) * 0.25
    add(fmp, tb + 0.11, 0.5)
add(peep(0.09, 2900, 300, 200), BUMPS[1] + 0.3, 0.7)      # a short "more!" peep after the second bump

# ---- beak grind: tiny rapid scrapes in soft bursts, from when she sinks back in to the end ----
t0, t1 = 6.2, DUR
n = int((t1 - t0) * SR); t = np.arange(n) / SR
clicks = np.zeros(n); k = 0.0
while k < t1 - t0:
    i = int(k * SR)
    m = min(int(0.004 * SR), n - i)
    if m > 0: clicks[i:i+m] += rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 900) * rng.uniform(0.5, 1)
    k += 1 / 24 * rng.uniform(0.8, 1.2)
grind = bp(clicks, 2500, 8000)
burst = (0.55 + 0.45 * np.sin(2 * np.pi * 0.9 * t - 1.2)) * sm(t / 0.6)
add(grind * burst, t0, 0.55)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim3/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room+scritch', 0.0, 0.95), ('chirr', 1.0, 1.42), ('heart1', 2.6, 2.7), ('ask chirp', T_PAUSE + 0.12, T_PAUSE + 0.25),
                     ('bumps', BUMPS[0] + 0.11, BUMPS[0] + 0.22), ('more peep', BUMPS[1] + 0.3, BUMPS[1] + 0.39), ('grind', 7.6, 8.4)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:12s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
