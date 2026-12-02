# Sound for "Senior reviewer" (animated): sunny room tone, keyboard clacks, her disapproving "hm" chirps,
# a soft chair creak as she leans in, the man's "Huh?", her sharp "peep!". Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
from scipy.io import wavfile
sys.path.insert(0, '/home/claude/anim2')
from frames import KEYS, CHIRPS, LEAN, HUH, PEEP, DUR
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(2)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def reson(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], x)

# ---- sunny room tone (Fluff factory recipe): low-passed noise and two faint far-off bird chirps ----
out += lp(rng.standard_normal(len(out)), 300) * 0.03
def chirp(f0, f1, d):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
add(chirp(3800, 4400, 0.09), 0.7, 0.012); add(chirp(4200, 3600, 0.08), 0.82, 0.01); add(chirp(3900, 4500, 0.09), 6.9, 0.012)

# ---- keyboard clacks: a short bright click over a soft plastic body, one per keystroke ----
def key(p):
    n = int(0.035 * SR); t = np.arange(n) / SR
    click = lfilter(*butter(4, 1800 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-t * 1600)
    body = bp(rng.standard_normal(n), 350, 1200) * np.exp(-t * 260) * 0.6
    ring = np.sin(2 * np.pi * p * t) * np.exp(-t * 900) * 0.25
    return (click + body + ring) * 0.5
for k in KEYS:
    add(key(rng.uniform(1100, 1500)), k, rng.uniform(0.14, 0.2))

# ---- her "hm": a short, low, falling two-note chirp (disapproving), peep recipe pitched down ----
def peep(d, base, rise, fall, vib=38):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * vib * t))
    ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.04, 0, 1) * 0.45
def hm():
    a = peep(0.07, 2350, 120, 80); b = peep(0.09, 2150, 40, 330)
    return np.concatenate([a, np.zeros(int(0.025 * SR)), b])
for c in CHIRPS:
    add(hm(), c, 0.38)

# ---- chair creak as she leans all the way in (Mighty dreams recipe, softer) ----
n = int(0.5 * SR); t = np.arange(n) / SR
creak = bp(rng.standard_normal(n), 250, 900) * (0.5 + 0.5 * np.sin(2 * np.pi * 22 * t)) * np.sin(np.pi * t / 0.5) ** 2
add(creak * 0.12, LEAN[0] + 0.1)

# ---- "Huh?" (the approved recipe) ----
def huh():
    hd, vd = 0.11, 0.42; nh, nv = int(hd * SR), int(vd * SR)
    hn = rng.standard_normal(nh) * np.linspace(0.2, 1, nh)
    h = sum(reson(hn, F, B) * g for F, B, g in [(640, 200, 1), (1190, 250, 0.6), (2390, 300, 0.3)])
    t = np.arange(nv) / SR; f0 = 120 + 90 * (t / vd) ** 1.6; ph = np.cumsum(f0) / SR
    src = (ph % 1.0); src = np.where(src < 0.6, np.sin(np.pi * src / 0.6) ** 2, 0)
    src = np.diff(src, prepend=0) * 40 + rng.standard_normal(nv) * 0.05
    v = reson(src, 640, 90) + 0.7 * reson(src, 1190, 110) + 0.35 * reson(src, 2390, 160) + 0.15 * reson(src, 3300, 250)
    v *= np.minimum(1, t / 0.03) * np.clip((vd - t) / 0.12, 0, 1)
    h = h / np.max(np.abs(h)) * 0.25; v = v / np.max(np.abs(v)) * 0.8
    sig = np.concatenate([h, v]); sig[nh-200:nh] *= np.linspace(1, 0.6, 200); return sig
add(huh(), HUH, 0.6)

# ---- her "peep!": sharp, bright and sure, the loudest sound ----
add(peep(0.15, 2900, 1000, 150, vib=30), PEEP - 0.02, 1.0)

fade = np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= fade
out = out / np.max(np.abs(out)) * 0.89
wavfile.write('/home/claude/anim2/sfx.wav', SR, (out * 32767).astype(np.int16))
def lvl(a, b):
    seg = out[int(a * SR):int(b * SR)]; return f'peak {np.max(np.abs(seg)):.2f} rms {np.sqrt(np.mean(seg**2)):.3f}'
print('keys', lvl(1.2, 2.2)); print('hm', lvl(CHIRPS[1], CHIRPS[1] + 0.18)); print('huh', lvl(HUH + 0.11, HUH + 0.5)); print('peep', lvl(PEEP, PEEP + 0.13))
