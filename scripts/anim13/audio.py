# Sound for "Tiny bird. Living hat." (animated): a quiet sunny room with far-off birds, a papery page turn,
# two tiny re-grip taps, two tippy-tap steps back up, a feather ruffle as she fluffs, soft fingernail scritches on her forehead,
# a contented chirr, and a tiny feathery sigh as she sinks into the girl's hair. Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim13')
from frames import DUR, FLIP0, FLIPD, STEPS, SCR, SIGH
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(13)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
hp4 = lambda x, f: lfilter(*butter(4, f / (SR / 2), 'high'), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ---- sunny room tone, with faint birds far away outside ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def far_chirp(f0, f1, d=0.07):
    t = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
for t0, f0, f1 in [(0.4, 3800, 4600), (0.57, 3900, 4700), (5.9, 4200, 3500), (8.3, 3900, 4500)]:
    add(far_chirp(f0, f1), t0, 0.02)

# ---- page turn: a papery flutter that sweeps up as the page lifts and falls as it lands, with a soft flap ----
def page_turn(d):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = rng.standard_normal(n) * (1 + 3 * (rng.random(n) < 0.006)); s = np.zeros(n)
    for k in range(0, n, 600):
        fc = 1800 + 2400 * math.sin(math.pi * min(1, k / n)); seg = x[k:k + 600]
        s[k:k + len(seg)] = bp(seg, fc * 0.5, fc * 1.6)
    return s * np.sin(np.pi * u) ** 1.2 * 0.21
add(page_turn(FLIPD + 0.05), FLIP0 - 0.02)
n = int(0.06 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 300, 1500) * np.sin(np.pi * t / 0.06) ** 2 * 0.25, FLIP0 + FLIPD - 0.03)   # the flap

# ---- tippy taps (approved recipe): two re-grips as she sways, then two steps back up ----
def tap(f):
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (hp4(rng.standard_normal(n), 1100) * np.exp(-t * 2100) + 0.35 * np.sin(2 * np.pi * f * t) * np.exp(-t * 750)) * 0.4
add(tap(1600), 2.02, 0.7); add(tap(1350), 2.2, 0.6)
for k, s0 in enumerate(STEPS):
    add(tap(1600 if k % 2 else 1350), s0 + 0.2)

# ---- feather ruffle as she fluffs up ----
def rustle(d, lo=1500, hi=6000):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), lo, hi) * (1 + 2 * (rng.random(n) < 0.004))
    return x * np.sin(np.pi * t / d) ** 2
add(rustle(0.4) * 0.2, 3.95)

# ---- scritches (the "Total bliss" recipe): soft fingernail-in-feathers noise, a stroke per half wiggle of the fingers ----
env = np.clip((T - SCR[0]) / 0.15, 0, 1) * np.clip((SCR[1] - T) / 0.2, 0, 1)
stroke = np.abs(np.sin(2 * np.pi * 3.0 * T)) ** 3
scr = bp(rng.standard_normal(len(T)), 2500, 7000) + 0.5 * bp(rng.standard_normal(len(T)), 900, 2500)
out += scr * stroke * env * 0.075

# ---- contented chirr (the "Total bliss" recipe) as she leans into the hand ----
def chirr(d, f0, f1, rate=26):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 + (f1 - f0) * u; ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + 0.2 * np.sin(2 * ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 2
    return s * sm(u / 0.15) * (1 - sm((u - 0.6) / 0.4)) * 0.45
add(chirr(0.45, 2100, 1700), SCR[0] + 0.15, 0.7)
add(chirr(0.36, 2000, 1650), SCR[0] + 0.75, 0.5)

# ---- the sigh: a tiny breathy exhale with a soft falling coo under it ----
def sigh(d=0.55):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    breath = bp(rng.standard_normal(n), 700, 3500) * np.sin(np.pi * u) ** 2 * (1 - 0.5 * u) * 0.09
    f = 1500 - 500 * u; ph = 2 * np.pi * np.cumsum(f) / SR
    coo = (np.sin(ph) + 0.15 * np.sin(2 * ph)) * sm(u / 0.2) * (1 - sm((u - 0.5) / 0.5)) * 0.1
    return breath + coo
add(sigh(), SIGH + 0.02)

# ---- master ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim13/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 8.0, 8.5), ('page', FLIP0, FLIP0 + FLIPD), ('regrip', 2.0, 2.3), ('steps', 3.6, 3.95), ('ruffle', 3.95, 4.35),
                     ('scritch', SCR[0], SCR[1]), ('chirr', SCR[0] + 0.15, SCR[0] + 0.6), ('sigh', SIGH, SIGH + 0.6)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:6s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
