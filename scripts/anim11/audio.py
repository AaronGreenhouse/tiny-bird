# Sound for "Tiny bird. Clean freak." (animated): a quiet kitchen lunch, the man's fork clinking on his plate,
# the sister's quiet tea sips, a feathery "fwip" for each beak wipe on the table, a proud "chirp!" and a bright
# "ting!" when she pops up spotless, the man's "Huh?", one last wipe, then chirp and "ting!" again. Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim11')
from frames import DUR, T_STILL, SW0, SWD
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(11)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def reson(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    return lfilter([1 - r], [1, -2 * r * math.cos(th), r * r], x)

# ---- kitchen room tone ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02

# ---- the man's fork touching down on his plate (a light ceramic clink) ----
def clink():
    n = int(0.25 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * g for f, d, g in [(3150, 22, 1), (4720, 30, 0.6), (6900, 45, 0.35)])
    return (s + bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t * 400) * 0.6) * 0.12
for tc in (1.5, 3.0, 4.5):
    add(clink(), tc)

# ---- the sister's tea: a soft slurpy sip near the top of each raise, and a quiet "ahh" breath after ----
def sip(d=0.38):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = rng.standard_normal(n) * (1 + 0.6 * np.sin(2 * np.pi * (14 + 10 * u) * t))
    f = 500 + 1300 * u
    s = np.zeros(n)
    for k in range(0, n, 1200):                   # resonance rising in short blocks
        fc = f[k]; seg = x[k:k + 1200]
        s[k:k + len(seg)] = bp(seg, fc * 0.7, fc * 1.3)
    return s * np.sin(np.pi * u) ** 2 * 0.09
def ahh():
    n = int(0.35 * SR); t = np.arange(n) / SR; u = t / 0.35
    return bp(rng.standard_normal(n), 400, 2500) * np.sin(np.pi * u) ** 2 * 0.03
add(sip(), 0.95); add(sip(0.3), 1.5, 0.8); add(ahh(), 2.45)
add(sip(), 3.55); add(ahh(), 4.95)

# ---- fwip: her beak dragged across the table (feathery swish band rising then falling, a little squeak) ----
def fwip(d=0.3):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = rng.standard_normal(n); s = np.zeros(n)
    for k in range(0, n, 600):
        fc = 700 + 2600 * math.sin(math.pi * min(1, k / n * 1.1)); seg = x[k:k + 600]
        s[k:k + len(seg)] = bp(seg, fc * 0.6, fc * 1.5)
    sq = np.sin(2 * np.pi * np.cumsum(1500 + 500 * np.sin(np.pi * u)) / SR) * np.exp(-((u - 0.5) / 0.25) ** 2) * 0.08
    return (s * np.sin(np.pi * u) ** 1.5 * 0.5 + sq) * 0.5
for i in range(5):
    add(fwip(), SW0 + SWD * i + 0.05, 1.0 + 0.06 * i)
add(fwip(0.34), 6.23, 1.15)

# ---- tiny toe taps as she hops to the mess and back ----
def tap():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 300) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 250) * 0.3) * 0.12
for tt in (1.22, 4.58, 6.18, 6.93):
    add(tap(), tt); add(tap(), tt + 0.035, 0.7)

# ---- chirp!: her proud verdict (the "peep!" recipe, brighter: 0.15 s from 2.9 kHz rising ~1 kHz, 30 Hz vibrato) ----
def chirp(d=0.15, base=2900, rise=1000):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - 200 * u
    f = f * (1 + 0.015 * np.sin(2 * np.pi * 30 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.01) * np.clip((d - t) / 0.04, 0, 1) * 0.5
add(chirp(), 4.64); add(chirp(0.1, 3300, 500), 4.8, 0.7)      # "chir-RUP!"
add(chirp(0.13), 6.97); add(chirp(0.08, 3300, 500), 7.08, 0.6)

# ---- ting!: she pops up spotless (a small bright bell) ----
def ting():
    n = int(0.9 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * g for f, d, g in [(2637, 5, 1), (5274, 9, 0.35), (7240, 14, 0.18)])
    return s * np.minimum(1, t / 0.003) * 0.32
add(ting(), 4.9, 0.8); add(ting(), 7.15, 0.85)

# ---- "Huh?" (the approved recipe), with the "?" ----
def huh():
    hd, vd = 0.11, 0.42
    nh, nv = int(hd * SR), int(vd * SR)
    hn = rng.standard_normal(nh) * np.linspace(0.2, 1, nh)
    h = sum(reson(hn, F, B) * g for F, B, g in [(640, 200, 1), (1190, 250, 0.6), (2390, 300, 0.3)])
    t = np.arange(nv) / SR
    f0 = 120 + 90 * (t / vd) ** 1.6
    ph = np.cumsum(f0) / SR
    src = (ph % 1.0); src = np.where(src < 0.6, np.sin(np.pi * src / 0.6) ** 2, 0)
    src = np.diff(src, prepend=0) * 40
    src += rng.standard_normal(nv) * 0.05
    v = reson(src, 640, 90) + 0.7 * reson(src, 1190, 110) + 0.35 * reson(src, 2390, 160) + 0.15 * reson(src, 3300, 250)
    v *= np.minimum(1, t / 0.03) * np.clip((vd - t) / 0.12, 0, 1)
    h = h / np.max(np.abs(h)) * 0.25; v = v / np.max(np.abs(v)) * 0.8
    sig = np.concatenate([h, v]); sig[nh-200:nh] *= np.linspace(1, 0.6, 200)
    return sig
add(huh(), 5.15, 0.55)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim11/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 8.0, 8.5), ('clink', 1.5, 1.7), ('sip', 0.95, 1.33), ('fwip', SW0, SW0 + 0.4), ('chirp', 4.64, 4.9), ('ting', 4.9, 5.15),
                     ('huh', 5.15, 5.68), ('fwip6', 6.23, 6.57), ('chirp2', 6.97, 7.15), ('ting2', 7.15, 7.4)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:6s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
