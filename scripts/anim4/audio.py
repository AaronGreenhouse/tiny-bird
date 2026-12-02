# Sound for "Tiny bird. Big heart." (animated): rain on the window, two small sniffles, her questioning chirp,
# a soft feather rustle as she leans in, a contented coo when their heads touch, a soft bloop and warm chime as
# the heart appears, and its "ba-dum" heartbeats. Writes sfx.wav.
import numpy as np, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim4')
from frames import DUR, T_TOUCH, T_HEART, BEATS
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(4)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
hp = lambda x, f, o=2: lfilter(*butter(o, f / (SR / 2), 'high'), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ---- rain on the window: a soft steady hiss, a low wash, and sparse drops ticking on the glass ----
N = len(out)
hiss = bp(rng.standard_normal(N), 900, 6000) * (0.85 + 0.15 * np.sin(2 * np.pi * 0.23 * T + 1))
out += hiss * 0.05 + lp(rng.standard_normal(N), 280) * 0.05
def drop():
    n = int(0.012 * SR); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 2500, 4) * np.exp(-t * 900) + np.sin(2 * np.pi * rng.uniform(2500, 4200) * t) * np.exp(-t * 600) * 0.3
for t0 in np.cumsum(rng.exponential(1 / 22, 400)):
    if t0 < DUR: add(drop(), t0, rng.uniform(0.04, 0.12))

# ---- two small sniffles (the girl): short nasal inhales ----
def sniff(d, g):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = bp(rng.standard_normal(n), 900, 4200) + 0.4 * bp(rng.standard_normal(n), 300, 900)
    return x * sm(u / 0.35) * (1 - sm((u - 0.6) / 0.4)) * g
add(sniff(0.2, 0.3), 1.04); add(sniff(0.16, 0.22), 1.34)

# ---- peep (the approved recipe) with pitch settings; here a short questioning chirp that rises ----
def peep(d=0.16, base=2700, rise=900, fall=300):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1) * 0.45
add(peep(0.12, 2600, 0, -900), 1.36, 0.9)

# ---- feather rustle as she leans in (2.4-4.1 s), very soft ----
d = 1.7; n = int(d * SR); t = np.arange(n) / SR
x = bp(rng.standard_normal(n), 1500, 6000) + bp((rng.random(n) < 0.003) * rng.standard_normal(n) * 2, 1500, 6000)
add(x * np.sin(np.pi * t / d) ** 2 * 0.12, 2.4)

# ---- coo: a soft, low, contented cockatiel chirr (a gently trilled warble) ----
def coo(d, f0, f1, g):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 + (f1 - f0) * np.sin(np.pi * u) ; f = f * (1 + 0.02 * np.sin(2 * np.pi * 7 * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.3 * np.sin(2 * ph) + 0.06 * np.sin(3 * ph)
    trill = 0.55 + 0.45 * np.sin(2 * np.pi * 24 * t) ** 2
    env = sm(u / 0.15) * (1 - sm((u - 0.6) / 0.4))
    return s * trill * env * g
add(coo(0.42, 1700, 2100, 0.36), T_TOUCH - 0.02)
add(coo(0.30, 1650, 1950, 0.22), 5.18)

# ---- the heart appears: a soft round bloop and a warm two-note chime ----
def bloop(f0, f1, d=0.12):
    n = int(d * SR); t = np.arange(n) / SR
    f = f0 + (f1 - f0) * (t / d) ** 0.6
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 1.5 * 0.5
add(bloop(300, 680), T_HEART, 0.6)
def chime(f, d=1.6):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.2 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3)) * np.minimum(1, t / 0.005) * np.exp(-t * 2.6)
add(chime(880), T_HEART + 0.12, 0.12); add(chime(1318.5), T_HEART + 0.3, 0.1)

# ---- heartbeats: each beat a low soft thump (with a harmonic so small speakers carry it) ----
def thump(g):
    n = int(0.22 * SR); t = np.arange(n) / SR
    f = 62 - 18 * t / 0.22; ph = 2 * np.pi * np.cumsum(f) / SR
    body = (np.sin(ph) + 0.55 * np.sin(2 * ph) + 0.25 * np.sin(3 * ph)) * np.minimum(1, t / 0.004) * np.exp(-t * 22)
    click = lp(rng.standard_normal(n), 900) * np.exp(-t * 120) * 0.4
    return (body + click) * g
for tb, k in BEATS:
    add(thump(k / 0.13 * 0.9), tb + 0.02)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim4/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('rain', 0.4, 0.95), ('sniffs', 1.04, 1.5), ('chirp', 1.36, 1.48), ('rustle', 2.8, 3.8), ('coo', T_TOUCH, T_TOUCH + 0.4),
                     ('heart', T_HEART, T_HEART + 0.5), ('ba-dum', 5.8, 6.3), ('end', 8.6, 9.0)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:7s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
