# Sound for "Tiny bird. Crumb detective." (animated): a quiet kitchen lunch heard from under the table (the man's
# fork clinking on his plate above, muffled), soft tippy taps, a tiny "tik" and a crumbly crunch for each peck,
# a soft "pat" as a crumb lands, a curious "prrp?" when her crest flicks up, and a contented chirr at the end.
# Writes sfx.wav.
import numpy as np, math, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim14')
from frames import DUR, PECKS, FALL1, BOUNCE, REACT0, TAPS, STEP_TAPS, SCUT1
SR = 48000
out = np.zeros(int(SR * DUR)); T = np.arange(len(out)) / SR
rng = np.random.default_rng(14)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i); out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)

# ---- kitchen room tone ----
out += lp(rng.standard_normal(len(out)), 300) * 0.02

# ---- the man's fork on his plate, above the table (the "Clean freak" clink, a little duller) ----
def clink():
    n = int(0.25 * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) * g for f, d, g in [(3150, 22, 1), (4720, 30, 0.6), (6900, 45, 0.35)])
    s = s + bp(rng.standard_normal(n), 3000, 9000) * np.exp(-t * 400) * 0.6
    return lp(s, 5000) * 0.12
for tc in (0.35, 1.05, 2.6, 3.9, 5.4, 6.3, 8.0):
    add(clink(), tc, 0.8)

# ---- tiny toe taps on the wood floor ----
def tap():
    n = int(0.03 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 300) + np.sin(2 * np.pi * 900 * t) * np.exp(-t * 250) * 0.3) * 0.12
for tt in [0.6 + 0.1 * i for i in range(6)] + STEP_TAPS + TAPS[:-1]:
    add(tap(), tt, 0.8)

# ---- each peck: a tiny "tik" of beak on wood, then a dry crumbly crunch ----
def tik():
    n = int(0.04 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 180) + bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t * 500) * 0.8) * 0.18
def crunch(d=0.16):
    n = int(d * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k in range(9):                                   # a few dry crackles
        i = int(rng.uniform(0, d * 0.8) * SR); m = int(0.012 * SR)
        s[i:i+m] += bp(rng.standard_normal(m), 1800, 7000)[:len(s[i:i+m])] * np.exp(-np.arange(m)[:len(s[i:i+m])] / SR * 300) * rng.uniform(0.4, 1)
    return s * 0.12
for pk in PECKS:
    add(tik(), pk['dip'] - 0.01); add(crunch(), pk['dip'] + 0.03)

# ---- the dropped crumb: a soft "pat" when it lands and a tiny one on the bounce ----
def pat(g=1.0):
    n = int(0.06 * SR); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 400, 2500) * np.exp(-t * 120) + np.sin(2 * np.pi * 520 * t) * np.exp(-t * 90) * 0.4) * 0.16 * g
add(pat(0.55), FALL1); add(pat(0.25), BOUNCE)

# ---- "prrp?": her curious little trill, rising at the end, as her crest flicks up ----
def chirp(d=0.15, base=2900, rise=1000, trill=0):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d
    f = base + rise * u ** 1.5
    f = f * (1 + 0.015 * np.sin(2 * np.pi * 30 * t)); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    am = 1 if not trill else (0.55 + 0.45 * np.sin(2 * np.pi * trill * t))
    return s * am * np.minimum(1, t / 0.01) * np.clip((d - t) / 0.04, 0, 1) * 0.45
add(chirp(0.22, 2500, 900, trill=38), REACT0 + 0.04)

# ---- the end: she settles over her clue with a soft, contented chirr ----
add(chirp(0.32, 2300, 150, trill=30), 7.6, 0.6)

# ---- master: fades, then peak 0.89 ----
out *= np.minimum(1, T / 0.3) * np.clip((DUR - T) / 0.8, 0, 1)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim14/sfx.wav', SR, (out * 32767).astype(np.int16))
for name, a_, b_ in [('room', 8.6, 9.0), ('clink', 0.35, 0.6), ('tik+crunch', PECKS[0]['dip'] - 0.02, PECKS[0]['dip'] + 0.2), ('pat', FALL1, FALL1 + 0.07),
                     ('prrp', REACT0, REACT0 + 0.3), ('chirr', 7.6, 7.95)]:
    s = out[int(a_ * SR):int(b_ * SR)]; print(f'{name:10s} peak {np.abs(s).max():.3f} rms {np.sqrt((s**2).mean()):.3f}')
