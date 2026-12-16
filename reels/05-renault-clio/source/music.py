# Original score for reel #05 (Renault Clio), synthesised from scratch (no samples).
# 120 BPM, A minor (Fmaj7 - G6 - Em7 - Am9), swung UK-garage / 2-step groove, 20 s. Sections follow reel.html:
#   0.0-3.5   teaser: filtered chord stab + snap on every cut, tape-stop into 3.5
#   3.5-4.0   "KARŞINIZDA": reverse chord swell
#   4.0-13.0  drop: 2-step kicks (swung), rim + clap, shuffled hats, sub bass, organ stabs, chopped "vocal" pluck
#   12.0      bonus: sparkle
#   13.0-14.0 suspense: drums out, tag swings in (whoosh + jingle), filter closes, laser hum starts 13.55
#   14.0-14.75 laser scan: rising scanner sweep with data blips; 14.8 checkout beep + hit + chord
#   16.0-18.0 sahibinden: half-energy groove + typing ticks; 18.0-20.0 end card chord, fade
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
rng = np.random.default_rng(505)
SW = 0.06                    # swing: every 2nd 16th is late by 60 ms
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

def s16(t0, k):  # time of 16th k after t0, swung
    return t0 + k * B / 4 + (SW if k % 2 else 0)

# Fmaj7  G6  Em7  Am9
PROG = [[53, 57, 60, 64], [55, 59, 62, 64], [52, 55, 59, 62], [57, 60, 64, 71]]
ROOT = [29, 31, 28, 33]
def bar_of(t): return int((t + 1e-6) // BAR) % 4

# ---------- organ chord stabs (sidechained), pad underneath ----------
def organ(ch, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = sum(np.sin(2 * np.pi * hz(m) * t) + 0.5 * np.sin(4 * np.pi * hz(m) * t) + 0.25 * np.sin(6 * np.pi * hz(m) * t) for m in ch)
    return x / len(ch) * env(n, 0.004, 0.12, 0.5, 0.06, d - 0.06)
stabs = buf()
STAB_PAT = [(0, .3), (3, .25), (6, .3), (10, .25), (12, .2)]   # in 16ths within a bar
for a, b, g in ((4.0, 13.0, .32), (14.0, 16.0, .32), (16.0, 18.0, .2)):
    t = a
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        for k, d in STAB_PAT: add(stabs, organ([m + 12 for m in ch], d), s16(t, k), g)
        t += BAR
# teaser: one stab per cut, filter opens
for i in range(7): add(stabs, organ([m + 12 for m in PROG[i // 4 % 4]], 0.35), i * B, 0.36)
stabs = sweep_lp(stabs, [0, 3.4, 4.0, 13, 13.1, 14.0, 14.8, 20], [700, 2500, 5000, 5000, 600, 600, 6000, 4000])
stabs = reverb(stabs, 1.6, 0.25)

pad = buf()
for bar in range(10):
    ch = PROG[bar % 4]; n = int(SR * (BAR + 1.0))
    tone = sum(supersaw(hz(m), n, 0.006) for m in ch)
    add(pad, tone * env(n, 0.3, 0.5, 0.8, 0.9, BAR), bar * BAR, 0.08)
pad = sweep_lp(pad, [0, 3.5, 4, 13, 13.9, 14.8, 18, 20], [500, 1400, 2200, 2200, 500, 3000, 2200, 700])
pad = reverb(pad, 2.8, 0.45)

# ---------- drums: swung 2-step ----------
def kick():
    n = int(SR * 0.38); t = np.arange(n) / SR
    k = np.sin(2 * np.pi * np.cumsum(46 + 130 * np.exp(-t * 42)) / SR) * np.exp(-t * 9)
    k[:120] += rng.standard_normal(120) * np.linspace(.4, 0, 120)
    return np.tanh(k * 2.0)
def clap():
    n = int(SR * 0.3); t = np.arange(n) / SR
    e = np.exp(-t * 20)
    for o in (0.0, 0.009, 0.019): e += np.where((t >= o) & (t < o + 0.007), 1.0, 0) * 0.6
    return reverb(bp(rng.standard_normal(n), 1000, 7000) * e, 0.7, 0.3, 6500, 6)
def rim():
    n = int(SR * 0.08); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) * 0.6 + bp(rng.standard_normal(n), 2000, 6000)) * np.exp(-t * 70)
def hat(d=0.04, k=90):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 8000) * np.exp(-t * k)
def snap():
    n = int(SR * 0.12); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), 1500, 5000) * np.exp(-t * 45)
K, C, RM, H, HO, SNP = kick(), clap(), rim(), hat(), hat(0.2, 16), snap()
drums = buf(); kicks = []
KICKS = [0, 7, 10]            # 16ths: 1, the swung "a" of 2, the "and" of 3  -> 2-step
def groove(a, b, light=False):
    t = a
    while t < b - 1e-6:
        for k in (KICKS if not light else [0, 10]):
            add(drums, K, s16(t, k), .95 if not light else .6); kicks.append(s16(t, k))
        for k in (4, 12): add(drums, C, s16(t, k), .5 if not light else .32)
        for k in range(16):
            if k % 2 == 1: add(drums, H, s16(t, k), .1 + (.04 if k % 4 == 3 else 0))
        add(drums, HO, s16(t, 6), .07); add(drums, HO, s16(t, 14), .07)
        if not light:
            for k in (3, 9, 15): add(drums, RM, s16(t, k), .12)
        t += BAR
groove(4.0, 13.0); groove(14.8, 16.0); groove(16.0, 18.0, light=True)
add(drums, K, 18.0, .9); kicks.append(18.0)
for i in range(7): add(drums, SNP, i * B, .4)
for i, t in enumerate(np.arange(2.0, 3.45, B / 4)): add(drums, H, t, .04 + .02 * i)     # hat build
add(drums, K, 14.8, 1.0); kicks.append(14.8)
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.28 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.65 * np.exp(-np.arange(n) / SR * 11))

# ---------- sub bass (syncopated, follows the kicks) ----------
bass = buf()
def sub(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * hz(m) * t) + 0.25 * np.sin(4 * np.pi * hz(m) * t)
    return np.tanh(x * 1.4) * env(n, 0.005, 0.1, 0.8, 0.06, d - 0.06)
for a, b in ((4.0, 13.0), (14.8, 16.0)):
    t = a - ((a - 4.0) % BAR) if a > 4 else a
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        for k, d, o in ((0, .6, 0), (7, .3, 0), (10, .45, 12), (14, .2, 7)):
            if s16(t, k) >= a: add(bass, sub(r + 12 + o, d), s16(t, k), .5)
        t += BAR
add(bass, sub(ROOT[3] + 12, 1.6), 18.0, .5)
bass = lp(bass, 900)

# ---------- chopped "vocal" pluck (formant-filtered saw) ----------
vox = buf()
def chop(m, d=0.18, vowel=0):
    n = int(SR * d); t = np.arange(n) / SR
    x = saw(hz(m), n, 0.002) + saw(hz(m), n, -0.002)
    f1, f2 = [(700, 1200), (400, 2000), (300, 900)][vowel]
    y = bp(x, f1 * .8, f1 * 1.25) + 0.7 * bp(x, f2 * .85, f2 * 1.2)
    return y * env(n, 0.005, 0.05, 0.7, 0.05, d - 0.05)
CHOP = [(2, 76, 0), (3, 74, 1), (6, 72, 0), (8, 76, 2), (11, 79, 0), (14, 76, 1)]
for t0 in np.arange(6.0, 13.0, BAR):
    for k, m, v in CHOP: add(vox, chop(m, vowel=v), s16(t0, k), .22)
for t0 in (14.8,):
    for k, m, v in CHOP: add(vox, chop(m, vowel=v), s16(t0 + 0.2, k), .2)
vox = reverb(vox, 1.4, 0.3)

# ---------- fx ----------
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

# teaser
for i in range(7): add(fx, whoosh(0.25, 1500, 9000), i * B - 0.12, 0.22)
add(fx, riser(2.0), 1.5, 0.35)
n = int(SR * 0.45); tt = np.arange(n) / SR                               # tape stop into the gap
add(fx, np.sin(2 * np.pi * np.cumsum(220 * (1 - tt / 0.5) ** 2) / SR) * (1 - tt / 0.45) * 0.4, 3.05, 0.4)
n = int(SR * 0.5); rv = organ([m + 12 for m in PROG[0]], 0.5)[::-1] * (np.arange(n) / n) ** 2
add(fx, rv, 3.5, 0.6)                                                    # reverse swell
# drop + wipes
add(fx, hit(1.0, 2.2), 4.0, 0.9); stab(4.0, [m + 12 for m in PROG[0]], 1.3, 0.22)
for t in (5.5, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0): add(fx, whoosh(0.3, 900, 8000), t - 0.13, 0.2)
for i in range(4): add(fx, blip(2400 + 300 * i), 5.65 + i * 0.12, 0.08)      # stat counters
for i, m in enumerate((84, 88, 91, 96)): add(fx, chime(m), 12.2 + i * 0.07, 0.05)   # bonus sparkle
# suspense: tag drops in and swings
add(fx, whoosh(0.4, 600, 6000), 13.0, 0.3)
for i in range(4): add(fx, chime(96 - i, 0.3), 13.5 + i * 0.12 + 0.03 * i, 0.025 * (1 - i * .2))   # tag jingle
n = int(SR * 1.3); tt = np.arange(n) / SR                                # laser hum 13.55 -> 14.85
hum = (np.sin(2 * np.pi * 110 * tt) + 0.5 * np.sin(2 * np.pi * 220.7 * tt) + 0.3 * saw(330, n)) * 0.3
hum *= np.clip(tt / 0.1, 0, 1) * np.clip((1.3 - tt) / 0.08, 0, 1) * (1 + 0.3 * np.sin(2 * np.pi * 10 * tt))
add(fx, lp(hum, 1800), 13.55, 0.25)
# scan 14.0 -> 14.75: rising sweep + data blips
n = int(SR * 0.75); tt = np.arange(n) / SR
f = 400 * 2 ** (2.2 * eio_ if (eio_ := tt / 0.75) is not None else 0)
add(fx, np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.35 * (0.4 + 0.6 * tt / 0.75), 14.0, 0.35)
add(fx, bp(rng.standard_normal(n), 3000, 9000) * (tt / 0.75) ** 2 * 0.5, 14.0, 0.25)
for i in range(14): add(fx, blip(1800 + 140 * i), 14.03 + i * 0.05, 0.06)
# 14.8 reveal: checkout beep, hit, chord
for o, fq in ((0.0, 2093), (0.09, 2637)):
    n = int(SR * 0.12); tt = np.arange(n) / SR
    add(fx, np.sin(2 * np.pi * fq * tt) * np.clip((0.12 - tt) / 0.02, 0, 1), 14.8 + o, 0.22)
add(fx, hit(1.0, 2.2), 14.8, 0.95); stab(14.8, [m + 12 for m in PROG[3]], 1.6, 0.3)
for i, m in enumerate((81, 84, 88, 93)): add(fx, chime(m), 15.0 + i * 0.08, 0.05)
add(fx, whoosh(0.5), 15.75, 0.28); add(fx, hit(0.45, 1.0), 16.0, 0.32)
for t, m in ((16.25, 84), (16.75, 88), (17.4, 93)): add(fx, chime(m, 0.9), t, 0.05)   # sahibinden pops
for i in range(8): add(fx, blip(3000, 0.02), 16.75 + i * 0.05, 0.05)                  # typing "cartopia"
add(fx, whoosh(0.5), 17.75, 0.28); add(fx, hit(0.55, 1.5), 18.0, 0.45)
fx = reverb(fx, 1.8, 0.2)

# ---------- outro chord ----------
out = buf(); n = int(SR * 2.0)
tone = sum(supersaw(hz(m), n) for m in (45, 57, 60, 64, 67, 71)) / 6
add(out, lp(tone * env(n, 0.05, 0.4, 0.6, 1.0, 1.0), 2200), 18.0, 0.3)
out = reverb(out, 2.5, 0.45)

# ---------- mix ----------
mix = (pad * 0.8 + stabs + bass + vox) * side + drums + fx + out
gap = np.ones(N)
i0, i1 = int(3.42 * SR), int(3.5 * SR); gap[i0:i1] = np.linspace(1, .15, i1 - i0)
i0, i1 = int(3.5 * SR), int(4.0 * SR); gap[i0:i1] = .15 + .85 * np.linspace(0, 1, i1 - i0) ** 3
i0, i1 = int(14.72 * SR), int(14.8 * SR); gap[i0:i1] = np.linspace(1, .2, i1 - i0)
mix *= gap
f0 = int(19.0 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.35) / np.tanh(1.35)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
