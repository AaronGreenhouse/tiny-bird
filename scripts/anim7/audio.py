import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim7')
from frames import W0, SLOT, DRAW, SHRED_T, GULP
SR = 48000; DUR = 8.0
out = np.zeros(int(SR * DUR))
rng = np.random.default_rng(11)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i)
    out[i:i+n] += gain * sig[:n]
def reson(x, f, bw):
    r = math.exp(-math.pi * bw / SR); th = 2 * math.pi * f / SR
    a = [1, -2 * r * math.cos(th), r * r]; b = [1 - r]
    return lfilter(b, a, x)
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)

# ---- pen scratching: soft band-passed noise while each mark is drawn, with little stroke pulses ----
def scratch(d):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 6500)
    puls = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * 7 * t + rng.uniform(0, 3)))
    env = np.minimum(1, t / 0.03) * np.minimum(1, (d - t) / 0.05)
    return x * puls * env * 0.06
for k in range(6):
    add(scratch(DRAW), W0 + k * SLOT, 2.0)

# ---- the rip: a quick crackly tear, 0.22 s, brightening as it goes ----
def rip(d=0.22):
    n = int(d * SR); t = np.arange(n) / SR
    crackle = (rng.random(n) < 0.06) * rng.standard_normal(n) * 3
    x = rng.standard_normal(n) * 0.6 + crackle
    y = np.zeros(n); blk = 240; zi = np.zeros(4)
    for s in range(0, n, blk):
        u = s / n; lo, hi = 900 + 1500 * u, 4000 + 4000 * u
        b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band')
        seg, zi = lfilter(b, a, x[s:s+blk], zi=zi); y[s:s+blk] = seg
    env = np.minimum(1, t / 0.01) * (1 - 0.5 * t / d) * np.minimum(1, (d - t) / 0.03)
    return y * env * 0.5
add(rip(), 1.30, 1.7)

# ---- nibbles: quick crisp paper crunches, about 6 a second, in time with her head bobs ----
def nib(pitch):
    n = int(0.035 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 7000) * np.exp(-t * 160)
    crk = (rng.random(n) < 0.04) * rng.standard_normal(n) * np.exp(-t * 90)
    ring = np.sin(2 * np.pi * pitch * t) * np.exp(-t * 400) * 0.15
    return (x + crk * 0.8 + ring) * 0.22
tb = 1.85 + 1 / 12
while tb < 3.8:
    add(nib(rng.uniform(2200, 3000)), tb + rng.uniform(-0.008, 0.008), rng.uniform(0.75, 1.0) * 3.0); tb += 1 / 6
# a slightly bigger snip for each shred that drops
for s in SHRED_T:
    add(nib(2600), s, 4.0)

# ---- the last shred lands: one tiny soft paper tick ----
n = int(0.03 * SR); t = np.arange(n) / SR
# ---- the gulp: one last crunch, then a little swallow (a short falling tone) ----
add(nib(2400), GULP, 4.0)
n = int(0.12 * SR); t = np.arange(n) / SR
f = 520 - 260 * t / 0.12
add(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.12) ** 2 * 0.3, GULP + 0.06, 1.0)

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
add(huh(), 3.75, 2.4)

out = out / max(1e-9, np.max(np.abs(out))) * 0.89
from scipy.io import wavfile
wavfile.write('/home/claude/anim7/sfx.wav', SR, (out * 32767).astype(np.int16))
def lvl(a, b):
    s = out[int(a * SR):int(b * SR)]; return round(float(np.max(np.abs(s))), 3), round(float(np.sqrt(np.mean(s ** 2))), 4)
for name, a, b in [('scratch', 0.25, 0.7), ('rip', 1.3, 1.52), ('nibbles', 2.1, 2.5), ('gulp', 4.6, 4.8), ('huh', 3.75, 4.3)]:
    print(name, lvl(a, b))
