# Sound for "Tiny bird. Stealth master." (animated): a quiet sunny landing, a small airy swish on each stroke of the
# boy's wave, a little feather ruffle when she startles, tippy taps along the handrail, a soft "fmp" as her face meets
# the wall, a tiny "tik" each time her eye snaps front, his disappointed "Hmm", and feathery swishes as her tail wags.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim12')
from frames import DUR, WALK0, NSTEP, STEPD, TW0, HMM, wave_amp
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(12)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
hp4 = lambda x, f: lfilter(*butter(4, f / (SR / 2), 'high'), x)

# ---- sunny room tone, with two faint far-off bird chirps ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02
def far_chirp():
    n = int(0.09 * SR); t = np.arange(n) / SR
    f = 3600 + 900 * np.sin(np.pi * t / 0.09); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.09) ** 2 * 0.012
add(far_chirp(), 1.8); add(far_chirp(), 1.95); add(far_chirp(), 5.3)

# ---- the boy's voice: harmonics of a rising/falling pitch, weighted by moving formants (additive) ----
def voice(d, f0, formants, breath=0.05, amp=0.5):
    """f0(u) and formants(u) -> [(F, B, g), ...] are functions of u = t/d in 0..1"""
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    F0 = f0(u) * (1 + 0.012 * np.sin(2 * np.pi * 5.5 * t)); ph = 2 * np.pi * np.cumsum(F0) / SR
    fm = formants(u); s = np.zeros(n)
    for k in range(1, 30):
        fk = k * F0; a = np.zeros(n)
        for (F, B, g) in fm: a += g / (1 + ((fk - F) / B) ** 2)
        a *= (fk < 5000) / k ** 0.6; s += a * np.sin(k * ph)
    s *= np.minimum(1, t / 0.025) * np.clip((d - t) / 0.08, 0, 1)
    h = np.zeros(0)
    if breath:
        nh = int(breath * SR); hn = rng.standard_normal(nh) * np.linspace(0.3, 1, nh)
        h = bp(hn, 600, 3200) * 0.15
    s = s / np.abs(s).max() * amp
    return np.concatenate([h, s])
lerp = lambda a, b, x: a + (b - a) * x
def ai(knee=0.45):
    def fm(u):
        x = np.clip((u - knee) / (1 - knee), 0, 1); x = x * x * (3 - 2 * x)
        return [(lerp(730, 330, x), 110, 1.0), (lerp(1090, 2250, x), 140, 0.55), (lerp(2440, 2950, x), 200, 0.3)]
    return fm
# ---- "Hmm": the boy gives up, a closed-mouth disappointed hum, falling (nasal murmur: strong ~250 Hz, weak upper formants) ----
hmm = voice(0.62, lambda u: 168 + 10 * np.sin(np.pi * np.clip(u / 0.3, 0, 1)) - 52 * np.clip((u - 0.25) / 0.75, 0, 1) ** 1.2,
            lambda u: [(250, 70, 1.0), (1000, 220, 0.1), (2200, 300, 0.05)], breath=0.07, amp=0.6)
hmm = lp(hmm, 1800)
add(hmm, HMM)

# ---- wave swishes: a small airy cloth whoosh on each stroke of the boy's hand (at the hand's fastest point) ----
def swish(d, lo, hi):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    x = rng.standard_normal(n); s = np.zeros(n)
    for k in range(0, n, 480):                      # band sweeps up and back as the hand passes
        m = math.sin(math.pi * min(1.0, k / n)); seg = x[k:k + 480]
        s[k:k + len(seg)] = bp(seg, lo * (0.7 + 0.6 * m), hi * (0.7 + 0.6 * m))
    return s * np.sin(np.pi * u) ** 2
k = 0
while True:
    tz = k / 4.4                                    # zero crossings of the wave angle = fastest hand
    if tz > 6.0: break
    A = wave_amp(tz)
    g = max(0.0, (A - 7) / 11)
    if g > 0:
        lo, hi = (900, 3600) if k % 2 else (700, 3000)
        add(swish(0.17, lo, hi) * 0.22, tz - 0.08, g)
    k += 1

# ---- feather ruffle (startle) and tail swishes ----
def rustle(d, lo=1500, hi=6000):
    n = int(d * SR); t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), lo, hi) * (1 + 2 * (rng.random(n) < 0.004))
    return x * np.sin(np.pi * t / d) ** 2
add(rustle(0.18) * 0.18, 0.55)
for k in range(6):                                  # a swish each half wag (3 Hz wag)
    add(rustle(0.13, 1200, 5500) * 0.11, TW0 + k / 6 + 0.02, 0.6 + 0.4 * math.sin(math.pi * (k + 0.5) / 6))

# ---- tippy taps (approved recipe), one per step, as the lifted foot comes down ----
def tap(f):
    n = int(0.05 * SR); t = np.arange(n) / SR
    return (hp4(rng.standard_normal(n), 1100) * np.exp(-t * 2100) + 0.35 * np.sin(2 * np.pi * f * t) * np.exp(-t * 750)) * 0.4
for k in range(NSTEP):
    add(tap(1350 if k % 2 else 1600), WALK0 + (k + 0.92) * STEPD)

# ---- fmp: her face meets the wall (the head-bump recipe) ----
def fmp():
    n = int(0.11 * SR); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 150, 700) * np.sin(np.pi * t / 0.11) ** 2 * 0.5 + rustle(0.11, 2000, 6000) * 0.05
add(fmp(), 2.74)

# ---- tik: her eye snapping front ----
def tik():
    n = int(0.04 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2900 * t) * np.exp(-t * 180) + hp4(rng.standard_normal(n), 3000) * np.exp(-t * 900) * 0.5) * 0.25
add(tik(), 0.96); add(tik(), 4.66, 1.2)

# ---- master ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim12/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 8.0, 8.5), ('wave', 0.0, 1.0), ('ruffle', 0.55, 0.73), ('tap', 1.33, 1.38), ('fmp', 2.74, 2.85), ('wave2', 3.0, 3.9),
                     ('tik', 4.66, 4.7), ('hmm', HMM, HMM + 0.7), ('tail', TW0, TW0 + 1.0)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:6s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
