# Sound for "Tiny bird. Flock leader." (animated): a quiet sunny room; a woody tik and chip rustle for each of her
# pecks in the pot (the dream bird pecks on the same beats); bloops as the daydream opens; faint garden birdsong and
# soft grass pecks in the dream; flock contact calls (cockatiel whistles pitched for each person) and her "peep!"
# answers; her commanding "chir-RUP!", a feathery rustle as the flock looks up, and a contented chirr at the end.
# Writes sfx.wav.
import numpy as np, sys
from scipy.signal import lfilter, butter
sys.path.insert(0, '/home/claude/anim16')
from frames import DUR, HER_PECKS, FINAL_PECK, ANSWERS, CHIRUP, CALLS, PECKS, PAY_LOOK, FLICKS
SR = 48000
out = np.zeros(int(SR * DUR)); rng = np.random.default_rng(16)
def add(sig, t0, gain=1.0):
    i = int(t0 * SR); n = min(len(sig), len(out) - i)
    if n > 0: out[i:i+n] += gain * sig[:n]
bp = lambda x, lo, hi: lfilter(*butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'), x)
lp = lambda x, f: lfilter(*butter(2, f / (SR / 2)), x)
hp = lambda x, f: lfilter(*butter(4, f / (SR / 2), 'high'), x)
def tt(d): return np.arange(int(d * SR)) / SR

# ---- sunny room tone ----
out += lp(rng.standard_normal(len(out)), 300) * 0.012

# ---- her pecks in the wood chips: a woody tik, then a short dry rustle of chips ----
def chip_peck():
    t = tt(0.05)
    tik = np.sin(2*np.pi*1900*t) * np.exp(-t*160) * 0.6 + hp(rng.standard_normal(len(t)), 2200) * np.exp(-t*600) * 0.7
    t2 = tt(0.16); r = np.zeros(len(t2))
    for k in range(7):
        i = int(rng.uniform(0, 0.12) * SR); n = int(0.012 * SR)
        r[i:i+n] += bp(rng.standard_normal(n), 900, 5000) * np.exp(-np.arange(n)/SR*350) * rng.uniform(0.4, 1)
    return tik * 0.13, r * 0.14
for p in HER_PECKS + [FINAL_PECK]:
    a, b = chip_peck(); add(a, p + 0.1); add(b, p + 0.12)
# flicked chips landing back on the pile: tiny ticks
def tick():
    t = tt(0.02); return (hp(rng.standard_normal(len(t)), 2500) * np.exp(-t*700) + np.sin(2*np.pi*1400*t)*np.exp(-t*400)*0.4) * 0.05
for t0, x0, vx, vy, w, col in FLICKS:
    # time when y returns to 690: 672 + vy x + 550 x^2 = 690
    x = (-vy + np.sqrt(vy*vy + 4*550*18)) / (2*550)
    if x < 0.55: add(tick(), t0 + x)

# ---- the daydream opening: three bloops and an airy puff ----
def bloop(f0, f1, d=0.09, g=0.16):
    t = tt(d); f = np.linspace(f0, f1, len(t)); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph) * np.sin(np.pi*t/d)**2 * g
for t0, (f0, f1) in zip((1.2, 1.38, 1.56), ((320, 720), (400, 860), (500, 1000))):
    add(bloop(f0, f1), t0)
t = tt(0.45); add(bp(rng.standard_normal(len(t)), 300, 2400) * np.sin(np.pi*t/0.45)**2 * 0.08, 1.72)
add(bloop(200, 420, 0.2, 0.12), 1.75)

# ---- the dream lawn: faint far-off garden birds and soft grass pecks from the family ----
def far_bird(f):
    t = tt(0.09); ph = 2*np.pi*np.cumsum(np.linspace(f, f*1.25, len(t)))/SR
    return np.sin(ph) * np.sin(np.pi*t/0.09)**2 * 0.02
for t0, f in [(2.2, 4200), (2.32, 4400), (3.3, 3800), (4.9, 4500), (5.02, 4700), (6.6, 4000), (8.4, 4300), (8.52, 4500)]:
    add(far_bird(f), t0)
def grass():
    t = tt(0.06); return bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t*90) * 0.025
for n, ps in PECKS.items():
    for p in ps:
        if p > 1.9: add(grass(), p + 0.1)

# ---- flock calls: a cockatiel contact whistle ("wee-oo"), pitched for each person ----
def whistle(f, d=0.34, g=0.11, vib=28):
    t = tt(d); x = t / d
    fr = f * (1 + 0.32*np.sin(np.pi*np.minimum(x/0.55, 1)) - 0.18*np.clip((x-0.55)/0.45, 0, 1))
    fr = fr * (1 + 0.012*np.sin(2*np.pi*vib*t))
    ph = 2*np.pi*np.cumsum(fr)/SR
    s = np.sin(ph) + 0.25*np.sin(2*ph) + 0.1*np.sin(3*ph)
    env = np.minimum(1, x/0.08) * np.minimum(1, (1-x)/0.2)
    return s * env * g
CALL_F = {'man': 1550, 'mother': 2150, 'girl': 2650, 'boy': 2400}
for n, cs in CALLS.items():
    for c in cs: add(whistle(CALL_F[n], 0.34 if n != 'boy' else 0.24), c)

# ---- her answers: the approved "peep!" (0.15 s from 2.9 kHz rising about 1 kHz, 30 Hz vibrato) ----
def peep(f0=2900, rise=1000, d=0.15, g=0.32):
    t = tt(d); fr = f0 + rise*np.sin(np.pi*0.5*t/d) ; fr = fr*(1+0.01*np.sin(2*np.pi*30*t))
    ph = 2*np.pi*np.cumsum(fr)/SR
    s = np.sin(ph) + 0.2*np.sin(2*ph) + 0.08*np.sin(3*ph)
    return s * np.sin(np.pi*t/d)**0.6 * g
for a in ANSWERS: add(peep(), a)
# ---- her "chir-RUP!": peep, then a shorter, higher note at 70% ----
add(peep(2900, 1000, 0.15, 0.42), CHIRUP)
add(peep(3300, 500, 0.10, 0.42*0.7), CHIRUP + 0.2)
# the flock looking up at once: a soft feathery rustle
t = tt(0.3); add(bp(rng.standard_normal(len(t)), 1500, 6000) * np.sin(np.pi*t/0.3)**2 * 0.05, PAY_LOOK)
# a contented chirr as everyone settles (2.1 -> 1.7 kHz, 26 Hz flutter)
t = tt(0.42); fr = np.linspace(2100, 1700, len(t)); ph = 2*np.pi*np.cumsum(fr)/SR
add(np.sin(ph) * (0.6 + 0.4*np.sin(2*np.pi*26*t)) * np.sin(np.pi*t/0.42)**2 * 0.13, 8.15)

# ---- mix ----
n = len(out); fi, fo = int(0.3*SR), int(0.8*SR)
out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
out *= 0.89 / np.abs(out).max()
from scipy.io import wavfile
wavfile.write('/home/claude/anim16/sfx.wav', SR, (out * 32767).astype(np.int16))
print('peak', np.abs(out).max(), 'rms', np.sqrt((out**2).mean()))
