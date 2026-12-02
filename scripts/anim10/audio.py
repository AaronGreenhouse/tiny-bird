# Sound for "Tiny bird. Kitchen timer." (animated): a quiet morning kitchen, the girl's footsteps going
# out, millet nibbles, a questioning peep, the clock's ticks winding her up (with anxious peeps), a breath,
# the loud "WHEEEP?!" contact call, the girl's footsteps coming back, an innocent nibble and a contented
# chirr. Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim10')
from frames import DUR, T_STILL
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(10)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
hp = lambda x, f, o=2: lfilter(*butter(o, f / (SR / 2), 'high'), x)
def sm(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)

# ---- morning room tone, with a couple of faint birds outside the sliding door ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def chirp(f0, f1, d):
    t = np.arange(int(d * SR)) / SR; f = f0 + (f1 - f0) * t / d
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2
for t0, f0, f1 in [(0.5, 3800, 4600), (0.66, 3900, 4700), (8.6, 4200, 3500), (8.78, 4100, 3600)]:
    add(chirp(f0, f1, 0.07), t0, 0.02)

# ---- the girl's footsteps: soft shoe soles on the wood floor (a low padded thump and a light scuff) ----
def step(g):
    n = int(0.09 * SR); t = np.arange(n) / SR
    thump = lp(rng.standard_normal(n), 380) * np.exp(-t * 55) * 3.0
    scuff = bp(rng.standard_normal(n), 1200, 4000) * np.exp(-t * 80) * 0.35
    return (thump + scuff) * g
w = 2 * math.pi * 1.05
k = 0
while True:                                   # going out: a step at each half stride, fading as she leaves
    ts = 0.05 + k * math.pi / w
    if ts > 1.75: break
    add(step(0.22 * (1 - 0.5 * ts / 1.75)), ts); k += 1
for k in range(-3, 6):                        # coming back: in time with her stride, slowing to a stop
    ts = T_STILL + (k * math.pi - math.pi / 2) / w
    if 5.3 <= ts <= 7.4: add(step(0.24 if ts < 6.6 else 0.15), ts)

# ---- millet nibbles: two tiny seed crunches at the bottom of each dip ----
def crunch(pitch):
    n = int(0.03 * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 1800, 7000) * np.exp(-t * 170)
    crk = (rng.random(n) < 0.05) * rng.standard_normal(n) * np.exp(-t * 90)
    return (x + 0.8 * crk + np.sin(2 * np.pi * pitch * t) * np.exp(-t * 400) * 0.15) * 0.22
for tb in (0.42, 0.87, 1.32, 7.17):
    add(crunch(2400), tb); add(crunch(2700), tb + 0.07, 0.8)

# ---- peeps (the approved "Mighty dreams" recipe, with settings) ----
def peep(d=0.16, base=2700, rise=900, fall=300):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * np.sin(np.pi * np.clip(u * 1.3, 0, 1)) - fall * u
    f = f * (1 + 0.012 * np.sin(2 * np.pi * 38 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    return s * np.minimum(1, t / 0.012) * np.clip((d - t) / 0.05, 0, 1) * 0.45
add(peep(0.13, 2600, 0, -900), 2.2, 0.9)          # "peep?" - a questioning rise
add(peep(0.11, 2900, 500, 0), 3.65, 0.8)          # anxious peeps, higher each tick
add(peep(0.11, 3150, 600, 0), 4.65, 0.95)

# ---- the wall clock: tick... tock..., each a little louder as the wait drags on ----
def tick(ring):
    n = int(0.05 * SR); t = np.arange(n) / SR
    click = hp(rng.standard_normal(n), 1500, 4) * np.exp(-t * 900)
    body = bp(rng.standard_normal(n), 500, 1400) * np.exp(-t * 300) * 0.5
    return (click + body + np.sin(2 * np.pi * ring * t) * np.exp(-t * 260) * 0.25) * 0.5
for i, (tt, g) in enumerate([(1.6, 0.35), (2.6, 0.55), (3.6, 0.75), (4.6, 0.95)]):
    add(tick(3300 if i % 2 == 0 else 2700), tt, g)

# ---- a quick breath in before the call ----
n = int(0.22 * SR); t = np.arange(n) / SR
add(bp(rng.standard_normal(n), 1500, 6000) * sm(t / 0.18) * (1 - sm((t - 0.18) / 0.04)) * 0.12, 5.36)

# ---- WHEEEP?! - her loud contact call: a rising "wheee" whistle that jumps up into a sharp "EEP?" ----
def wheeep():
    d1, d2 = 0.5, 0.34
    n1, n2 = int(d1 * SR), int(d2 * SR)
    t1 = np.arange(n1) / SR; u1 = t1 / d1
    f1 = 2300 + 1000 * sm(u1 * 1.1)
    t2 = np.arange(n2) / SR; u2 = t2 / d2
    f2 = 3700 - 300 * u2 + 350 * sm((u2 - 0.6) / 0.4)          # "EEP", lifting at the end like a question
    f = np.concatenate([f1, f2]); t = np.arange(len(f)) / SR
    drift = 1 + 0.008 * np.cumsum(rng.standard_normal(len(f))) / np.sqrt(SR)
    f = f * (1 + 0.018 * np.sin(2 * np.pi * 24 * t)) * drift
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph) + 0.05 * np.sin(4 * ph)
    env = np.concatenate([sm(u1 / 0.12) * (0.75 + 0.25 * u1), np.ones(n2) * (1 - sm((u2 - 0.8) / 0.2))])
    dip = 1 - 0.45 * np.exp(-((t - d1) / 0.018) ** 2)          # the tiny break between "whee" and "EEP"
    grit = bp(rng.standard_normal(len(f)), 2000, 7000) * 0.12
    return (tone * env * dip + grit * env) * 0.9
add(wheeep(), 5.6, 1.0)

# ---- instantly innocent: one more nibble (above), then a soft contented chirr with the happy blink ----
def chirr(d, f0, f1, rate=26):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = f0 + (f1 - f0) * u; ph = 2 * np.pi * np.cumsum(f) / SR
    s = (np.sin(ph) + 0.2 * np.sin(2 * ph)) * (0.5 + 0.5 * np.sin(2 * np.pi * rate * t)) ** 2
    return s * sm(u / 0.15) * (1 - sm((u - 0.6) / 0.4)) * 0.45
add(chirr(0.4, 2100, 1700), 7.65, 0.6)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim10/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 2.8, 3.5), ('steps', 0.0, 1.0), ('nibble', 0.42, 0.55), ('peep?', 2.2, 2.35), ('tick4', 4.6, 4.65),
                     ('peep3', 4.65, 4.77), ('wheeep', 5.6, 6.44), ('chirr', 7.65, 8.05)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:7s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
