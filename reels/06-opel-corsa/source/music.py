# Original score for reel #06 (Opel Corsa), synthesised from scratch (no samples).
# 120 BPM, D minor (Dm - Bb - F - C), Latin-pop / dembow groove with marimba lead and steel-pan plucks, 20 s.
# Sections follow reel.html:
#   0.0-3.5   teaser: marimba hit + snap on every cut, filtered dembow underneath, riser
#   3.5-4.0   "KARŞINIZDA": pitch-up vinyl rewind, everything drops out
#   4.0-13.0  drop: dembow drums (kick 4/4, snare on the "boom-ch-boom-chick"), shaker, sub, marimba riff, pad
#   12.0      bonus: brass-ish stab
#   13.0-14.0 suspense: drums out, card flips in (whip), coin flick + ring at 13.55, ticking shaker
#   14.0-14.75 seven scratch strokes (one per zig-zag leg), 14.8 cash register "ka-ching" + hit + chord
#   16.0-18.0 sahibinden: light groove + typing ticks; 18.0-20.0 end chord, fade
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 120
B = 60 / BPM
BAR = 4 * B
DUR = 20.0
N = int(SR * DUR)
rng = np.random.default_rng(606)
def buf(): return np.zeros(N)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)

def add(dst, src, t, gain=1.0):
    i = int(round(t * SR))
    if i >= N or i + len(src) <= 0: return
    s0 = max(0, -i); i = max(i, 0)
    n = min(len(src) - s0, N - i)
    dst[i:i + n] += src[s0:s0 + n] * gain

def env(n, a, d, s, r, hold):
    t = np.arange(n) / SR
    e = np.where(t < a, t / max(a, 1e-4), 1.0)
    e = np.where((t >= a) & (t < a + d), 1 - (1 - s) * (t - a) / max(d, 1e-4), e)
    e = np.where(t >= a + d, s, e)
    return e * (1 - np.clip((t - hold) / r, 0, 1))

def saw(f, n, det=0.0, ph=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + det) + ph) % 1.0) - 1

def sq(f, n, ph=0.0):
    t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t + ph))

def supersaw(f, n, spread=0.01):
    return sum(saw(f, n, d * spread, rng.random()) for d in (-1, -.5, 0, .5, 1)) / 5

def reverb(x, secs=2.5, mix=0.3, tone=5000, decay=2.8):
    n = int(SR * secs)
    ir = lp(rng.standard_normal(n) * np.exp(-np.arange(n) / SR * decay), tone)
    ir /= np.sqrt(np.sum(ir ** 2))
    return x * (1 - mix) + fftconvolve(x, ir)[:len(x)] * mix * 1.6

def sweep_lp(x, pts_t, pts_f):
    cut = np.interp(np.arange(N) / SR, pts_t, pts_f); y = np.zeros(N)
    for i in range(0, N, 1024):
        sos = butter(2, cut[i], 'low', fs=SR, output='sos')
        seg = x[max(0, i - 4096):i + 1024]
        y[i:i + 1024] = sosfilt(sos, seg)[-len(x[i:i + 1024]):]
    return y

# Fmaj7  G6  Em7  Am9
PROG = [[53, 57, 60, 64], [55, 59, 62, 64], [52, 55, 59, 62], [57, 60, 64, 71]]
ROOT = [29, 31, 28, 33]
def s16(t0, k): return t0 + k * B / 4
def bar_of(t): return int((t + 1e-6) // BAR) % 4

PROG = [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]]   # Dm Bb F C
ROOT = [38, 34, 41, 36]

# ---------- marimba (two-op FM, woody) ----------
def marimba(m, d=0.5):
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    mod = np.sin(2 * np.pi * f * 4 * t) * 2.2 * np.exp(-t * 30)
    x = np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 7) + 0.25 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 60)
    return x
def pan(m, d=0.7):   # steel-pan like pluck
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.01 * t) * np.exp(-t * 5) + 0.3 * np.sin(2 * np.pi * f * 2.98 * t) * np.exp(-t * 8)
    return x * np.minimum(1, t / 0.004) * np.exp(-t * 4.5)

lead = buf()
# riff per bar (16ths, midi) over Dm Bb F C
RIFF = [[(0, 74), (3, 77), (6, 81), (8, 77), (10, 74), (12, 72), (14, 74)],
        [(0, 70), (3, 74), (6, 77), (8, 74), (10, 70), (12, 69), (14, 70)],
        [(0, 72), (3, 77), (6, 81), (8, 84), (10, 81), (12, 77), (14, 76)],
        [(0, 76), (3, 79), (6, 72), (8, 76), (10, 79), (12, 81), (14, 79)]]
for a, b, g in ((4.0, 13.0, .2), (14.8, 16.0, .2), (16.0, 18.0, .13)):
    t = a
    while t < b - 1e-6:
        for k, m in RIFF[bar_of(t)]:
            if s16(t, k) < b: add(lead, marimba(m), s16(t, k), g)
        t += BAR
for i, m in enumerate([74, 77, 81, 77, 70, 74, 86]): add(lead, marimba(m, .8), i * B, .3)   # one per teaser cut
add(lead, pan(86, 1.4), 12.0, .25); add(lead, pan(89, 1.4), 12.12, .2); add(lead, pan(93, 1.4), 12.24, .18)
lead = reverb(lead, 1.4, 0.22)

# ---------- pad + off-beat chord skank ----------
pad = buf()
for bar in range(10):
    ch = PROG[bar % 4]; n = int(SR * (BAR + 1.0))
    tone = sum(supersaw(hz(m + 12), n, 0.007) for m in ch)
    add(pad, tone * env(n, 0.25, 0.5, 0.8, 0.9, BAR), bar * BAR, 0.06)
pad = sweep_lp(pad, [0, 3.4, 4, 13, 13.9, 14.8, 18, 20], [450, 1600, 2400, 2400, 500, 3200, 2200, 700])
pad = reverb(pad, 2.6, 0.4)
skank = buf()
def pluckchord(ch, d=0.16):
    n = int(SR * d); t = np.arange(n) / SR
    return sum(saw(hz(m + 12), n) for m in ch) / len(ch) * np.exp(-t * 22)
for a, b in ((4.0, 13.0), (14.8, 16.0)):
    t = a
    while t < b - 1e-6:
        for k in (2, 6, 10, 14):
            if s16(t, k) < b: add(skank, pluckchord(PROG[bar_of(t)]), s16(t, k), .16)
        t += BAR
skank = reverb(lp(skank, 3200), 0.9, 0.2)

# ---------- drums: dembow ----------
def kick():
    n = int(SR * 0.35); t = np.arange(n) / SR
    k = np.sin(2 * np.pi * np.cumsum(50 + 120 * np.exp(-t * 38)) / SR) * np.exp(-t * 8)
    return np.tanh(k * 1.9)
def snare():
    n = int(SR * 0.22); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return (body * 0.6 + bp(rng.standard_normal(n), 1500, 8000) * np.exp(-t * 24)) * 0.9
def shaker(d=0.07):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 6000) * np.sin(np.pi * t / d) ** 2
def snap():
    n = int(SR * 0.12); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 45)
def tom(f=120):
    n = int(SR * 0.3); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(f * (1 + .6 * np.exp(-t * 20))) / SR) * np.exp(-t * 10)
K, SN, SH, SNP = kick(), snare(), shaker(), snap()
drums = buf(); kicks = []
def groove(a, b, light=False):
    t = a
    while t < b - 1e-6:
        for k in (0, 4, 8, 12):
            if s16(t, k) < b:
                add(drums, K, s16(t, k), .9 if not light else .55); kicks.append(s16(t, k))
        for k in (3, 6, 11, 14):          # dembow: "boom-ch-boom-chick"
            if s16(t, k) < b: add(drums, SN, s16(t, k), .42 if not light else .25)
        for k in range(16):
            if s16(t, k) < b: add(drums, SH, s16(t, k), (.09 if k % 2 else .05))
        t += BAR
groove(4.0, 13.0); groove(14.8, 16.0); groove(16.0, 18.0, light=True)
# teaser: filtered dembow + snap per cut
tz = buf(); t = 0.0
while t < 3.4:
    for k in (0, 4, 8, 12): add(tz, K, s16(t, k), .5)
    for k in (3, 6, 11, 14):
        if s16(t, k) < 3.45: add(tz, SN, s16(t, k), .25)
    t += BAR
drums += sweep_lp(tz, [0, 3.4, 3.5, 20], [600, 3000, 3000, 3000])
for i in range(7): add(drums, SNP, i * B, .4)
for i, tt in enumerate((12.5, 12.625, 12.75, 12.875)): add(drums, tom(150 - i * 18), tt, .35)   # fill into suspense
add(drums, K, 14.8, 1.0); kicks.append(14.8); add(drums, K, 18.0, .9); kicks.append(18.0)
for i in range(8): add(drums, SH, 13.55 + i * 0.0625, .05 + .01 * i)   # ticking shaker under the coin
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.25 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.55 * np.exp(-np.arange(n) / SR * 12))

# ---------- sub bass: dembow-locked ----------
bass = buf()
def sub(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * hz(m) * t) + 0.2 * np.sin(4 * np.pi * hz(m) * t)
    return np.tanh(x * 1.3) * env(n, 0.005, 0.08, 0.85, 0.05, d - 0.05)
for a, b in ((4.0, 13.0), (14.8, 16.0)):
    t = a
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        for k, d, o in ((0, .35, 0), (3, .2, 0), (6, .3, 12), (8, .35, 0), (11, .2, 0), (14, .2, 7)):
            if s16(t, k) < b: add(bass, sub(r + o, d), s16(t, k), .55)
        t += BAR
add(bass, sub(ROOT[0], 1.6), 18.0, .55)
bass = lp(bass, 800)

fx = buf()
def whoosh(d=0.5, lo=500, hi=7000):
    n = int(SR * d); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), lo, hi) * np.sin(np.pi * t / d) ** 2

def hit(depth=1.0, d=1.8):
    n = int(SR * d); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (34 + 70 * np.exp(-t * 7)) * t) * np.exp(-t * 2.6)
    crack = hp(rng.standard_normal(n), 2500) * np.exp(-t * 9) * 0.4
    return (boom * depth + crack) * 0.9

def stab(t0, ch, d=1.6, g=0.3):
    n = int(SR * d)
    x = sum(supersaw(hz(m), n, 0.012) for m in ch) / 2
    x = np.tanh(lp(x, 2400) * 2.0) * env(n, 0.01, 0.4, 0.45, 0.8, d - 0.8)
    add(fx, x, t0, g)

def riser(d):
    n = int(SR * d); t = np.arange(n) / SR
    nz = rng.standard_normal(n); x = np.zeros(n)
    for i in range(0, n, 1024):
        f = 300 + 8000 * (i / n) ** 2
        x[i:i + 1024] = bp(nz[max(0, i - 2048):i + 1024], f, min(f * 1.6, 20000))[-len(x[i:i + 1024]):]
    tone = np.sin(2 * np.pi * np.cumsum(200 * 2 ** (2.5 * t / d)) / SR) * 0.25
    return (x + tone) * (t / d) ** 2

def chime(m, d=1.4):
    n = int(SR * d); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(2 * np.pi * hz(m) * 3.01 * t)) * np.exp(-t * 3.5)
def blip(f, d=0.035):
    n = int(SR * d); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * 0.4 * np.exp(-t * 60)
def scratch(d, up=True):   # coin on scratch-off latex
    n = int(SR * d); t = np.arange(n) / SR
    nz = rng.standard_normal(n) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 70 * t)))  # grain of the coating
    f0, f1 = (1800, 4200) if up else (4200, 1800)
    y = np.zeros(n)
    for i in range(0, n, 256):
        f = f0 + (f1 - f0) * i / n
        y[i:i + 256] = bp(nz[max(0, i - 1024):i + 256], f * .6, min(f * 1.6, 20000))[-len(y[i:i + 256]):]
    return y * np.sin(np.pi * t / d) ** 0.6
def coin_ring(d=1.0):
    n = int(SR * d); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * k) for f, a, k in ((3520, .5, 6), (5280, .35, 9), (7710, .2, 12), (2637, .3, 5)))
def kaching():
    n = int(SR * 1.6); t = np.arange(n) / SR
    drawer = bp(rng.standard_normal(n), 300, 2500) * np.exp(-t * 18) * 0.8 + np.sin(2 * np.pi * 90 * t) * np.exp(-t * 25)
    bell = np.zeros(n); i0 = int(0.08 * SR); tb = t[:n - i0]
    bell[i0:] = sum(a * np.sin(2 * np.pi * f * tb) * np.exp(-tb * k) for f, a, k in ((2093, .6, 3), (2637, .45, 3.5), (4186, .3, 5), (6272, .15, 7)))
    return drawer + bell

# teaser
for i in range(7): add(fx, whoosh(0.25, 1500, 9000), i * B - 0.12, 0.2)
add(fx, riser(2.0), 1.5, 0.33)
n = int(SR * 0.5); tt = np.arange(n) / SR                                # vinyl rewind into the gap
add(fx, np.sin(2 * np.pi * np.cumsum(150 + 900 * (tt / 0.5) ** 2) / SR) * np.sin(np.pi * tt / 0.5) * 0.35, 3.45, 0.4)
add(fx, scratch(0.45, True) * 0.5, 3.5, 0.3)
# drop + wipes
add(fx, hit(1.0, 2.2), 4.0, 0.9); stab(4.0, [m + 12 for m in PROG[0]], 1.3, 0.2)
for t in (5.5, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0): add(fx, whoosh(0.3, 900, 8000), t - 0.13, 0.2)
for i in range(4): add(fx, blip(2400 + 300 * i), 5.65 + i * 0.12, 0.08)      # stat counters
stab(12.0, [m + 12 for m in PROG[2]], 0.9, 0.18)                              # bonus
# suspense: card flips in (whip), coin flick + ring
add(fx, whoosh(0.35, 1200, 9000), 12.95, 0.32); add(fx, whoosh(0.18, 2500, 12000), 13.25, 0.25)
add(fx, coin_ring(1.0), 13.55, 0.12)
# seven scratch strokes 14.0 -> 14.75 (one per zig-zag leg)
L = 0.75 / 7
for i in range(7): add(fx, scratch(L * 0.95, i % 2 == 0), 14.0 + i * L, 0.55)
add(fx, whoosh(0.2, 2000, 10000), 14.72, 0.3)                                   # latex blown off
# 14.8 reveal
add(fx, kaching(), 14.8, 0.5)
add(fx, hit(1.0, 2.2), 14.8, 0.95); stab(14.8, [m + 12 for m in PROG[0]], 1.6, 0.3)
for i, m in enumerate((81, 86, 89, 93)): add(fx, chime(m), 15.0 + i * 0.08, 0.05)
add(fx, whoosh(0.5), 15.75, 0.28); add(fx, hit(0.45, 1.0), 16.0, 0.32)
for t, m in ((16.25, 86), (16.75, 89), (17.4, 93)): add(fx, chime(m, 0.9), t, 0.05)   # sahibinden pops
for i in range(8): add(fx, blip(3000, 0.02), 16.75 + i * 0.05, 0.05)                  # typing "cartopia"
add(fx, whoosh(0.5), 17.75, 0.28); add(fx, hit(0.55, 1.5), 18.0, 0.45)
fx = reverb(fx, 1.6, 0.18)

# ---------- outro chord ----------
out = buf(); n = int(SR * 2.0)
tone = sum(supersaw(hz(m), n) for m in (38, 50, 57, 62, 65, 69, 74)) / 7
add(out, lp(tone * env(n, 0.05, 0.4, 0.6, 1.0, 1.0), 2200), 18.0, 0.3)
for i, m in enumerate((74, 77, 81, 86)): add(out, marimba(m, .9), 18.0 + i * 0.12, .2)
out = reverb(out, 2.5, 0.45)

# ---------- mix ----------
mix = (pad + lead + skank + bass) * side + drums + fx + out
gap = np.ones(N)
i0, i1 = int(3.42 * SR), int(3.5 * SR); gap[i0:i1] = np.linspace(1, .15, i1 - i0)
i0, i1 = int(3.5 * SR), int(4.0 * SR); gap[i0:i1] = .15 + .85 * np.linspace(0, 1, i1 - i0) ** 3
i0, i1 = int(14.74 * SR), int(14.8 * SR); gap[i0:i1] = np.linspace(1, .3, i1 - i0)
mix *= gap
f0 = int(19.0 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.35) / np.tanh(1.35)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
