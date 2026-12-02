import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim')
SR = 48000; DUR = 9.0
out = np.zeros(int(SR * DUR))
rng = np.random.default_rng(7)

def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i)
    out[i:i+n] += gain * sig[:n]

def reson(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    a = [1, -2 * r * math.cos(th), r * r]; b = [1 - r]
    return lfilter(b, a, x)

# ---- tippy taps: tiny claw clicks on a wooden table ----
def tap(pitch):
    # one tiny, dry, high "tik": no low knock and no second hit (those read as hooves)
    n = int(0.02 * SR); t = np.arange(n) / SR
    click = lfilter(*butter(4, 1100 / (SR / 2), 'high'), rng.standard_normal(n)) * np.exp(-t * 2100)
    ring = np.sin(2 * np.pi * pitch * 0.6 * t) * np.exp(-t * 750) * 0.45
    return (click + ring) * 1.1
taps = []
for k in range(1, 12):                       # walk: a step every 0.25 s from 0.25 to 2.75 s
    taps.append((k * 0.25, 2600 if k % 2 else 2200))
for k in range(33, 42):                      # scurry: a step every 1/7 s from about 4.7 to 5.9 s
    taps.append((k / 7.0, 2900 if k % 2 else 2450))
for (t0, p) in taps:
    add(tap(p * rng.uniform(0.95, 1.05)), t0, rng.uniform(0.8, 1.0))

# ---- the tug: a little stretchy squeak 3.0 to 3.5 s ----
n = int(0.45 * SR); t = np.arange(n) / SR
f = 900 + 500 * np.sin(np.pi * t / 0.45)
sq = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.45) ** 2 * 0.12
add(sq, 3.05, 2.5)

# ---- slurp 3.6 to 4.4 s: wet noise through a rising resonance, gurgly wobble, then a pop ----
n = int(0.8 * SR); t = np.arange(n) / SR
noise = rng.standard_normal(n)
y = np.zeros(n); blk = 480; zi = None
for s in range(0, n, blk):
    u = s / n; fc = 350 + 2200 * u ** 1.4
    r = math.exp(-math.pi * 220 / SR); th = 2 * math.pi * fc / SR
    a = [1, -2 * r * math.cos(th), r * r]
    seg, zi = lfilter([1 - r], a, noise[s:s+blk], zi=zi if zi is not None else np.zeros(2))
    y[s:s+blk] = seg
wobble = 0.55 + 0.45 * np.sin(2 * np.pi * (18 + 14 * t) * t)
env = np.minimum(1, t / 0.06) * np.minimum(1, (0.8 - t) / 0.08)
slurp = y * wobble * env
slurp = slurp / np.max(np.abs(slurp)) * 0.55
add(slurp, 3.6, 4.0)
n = int(0.06 * SR); t = np.arange(n) / SR
pop = np.sin(2 * np.pi * (600 + 2500 * t / 0.06) * t) * np.exp(-t * 70) * 0.5
add(pop, 4.38, 3.0)

# ---- "Huh?": breathy h, then a short 'uh' vowel with a rising, questioning pitch ----
def huh():
    hd, vd = 0.11, 0.42
    nh, nv = int(hd * SR), int(vd * SR)
    # h: breath noise shaped by the vowel's formants
    hn = rng.standard_normal(nh) * np.linspace(0.2, 1, nh)
    h = sum(reson(hn, F, B) * g for F, B, g in [(640, 200, 1), (1190, 250, 0.6), (2390, 300, 0.3)])
    # voiced 'uh': glottal pulses, pitch rising 120 -> 210 Hz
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
add(huh(), 5.95, 2.4)

out = out / max(1e-9, np.max(np.abs(out))) * 0.89
from scipy.io import wavfile
wavfile.write('/home/claude/anim/sfx.wav', SR, (out * 32767).astype(np.int16))
print('ok')
