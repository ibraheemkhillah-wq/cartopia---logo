# Original score for reel #08 (Renault Clio, mavi — "Cartopia Dosyası"), synthesised from scratch (no samples).
# 90 BPM, G minor (Gm - Eb - Bb - F), cinematic neo-classical trap: felt piano ostinato, string pads, 808, trap hats.
# Bars are anchored at 2.0 s (beat 0.667, bar 2.667) to match reel.html:
#   0-2.0     three shutter panels: piano notes + air, string swell, reverse into the title hit
#   2.0       title: orchestral boom, 808 groove starts | 4.667 spec sheet (soft ticks per row)
#   7.333 ... four chapters: shutter swish on the blinds, a glassy ping per hotspot
#   18.0      bonus: whoosh, 18.333 stamp thud | 19.333 suspense: tremolo strings, ticking
#   20.0      wax seal cracks, flap, card slides out, 20.667 hit + chord | 22.0 sahibinden | 23.667 end chord, fade
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 90
B = 60 / BPM
BAR = 4 * B
DUR = 25.0
N = int(SR * DUR)
rng = np.random.default_rng(808)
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
fx = buf()
A0 = 2.0
def bt(k): return A0 + k * B           # beat k after the anchor
def bar_of(t): return int(np.floor((t - A0 + 1e-6) / BAR)) % 4
CH = [[55, 58, 62], [51, 55, 58], [50, 53, 58], [53, 57, 60]]     # Gm Eb Bb F
RT = [31, 27, 34, 29]

def piano(m, d=1.6, vel=1.0):
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    x = np.zeros(n)
    for h, a in ((1, 1), (2, .45), (3, .22), (4, .12), (5, .06)):
        fh = f * h * (1 + .0004 * h * h)
        x += a * np.sin(2 * np.pi * fh * t) * np.exp(-t * (1.6 + h * .9))
    ham = lp(rng.standard_normal(n), 3000) * np.exp(-t * 90) * .15
    return (x + ham) * np.minimum(1, t / .002) * vel
def strings(ch, d, oct=0):
    n = int(SR * d); t = np.arange(n) / SR
    x = sum(supersaw(hz(m + oct) * (1 + .003 * np.sin(2 * np.pi * 5 * t + i)), n, .008) for i, m in enumerate(ch))
    return lp(x, 1700) * env(n, .6, .3, .9, .8, d - .8)

# ---------- piano ----------
pno = buf()
for i, m in enumerate((67, 70, 74)): add(pno, piano(m, 2.4, .8), i * 0.3333, .35)
add(pno, piano(79, 2.0, .6), 1.0, .2); add(pno, piano(77, 1.5, .5), 1.3333, .18); add(pno, piano(74, 1.5, .5), 1.6667, .18)
OST = [0, 2, 1, 2, 0, 2, 1, 2]   # 8ths over the chord
def ostinato(a, b, g):
    k = 0; t = a
    while t < b - 1e-6:
        ch = CH[bar_of(t)]; m = ch[OST[k % 8]] + 12
        add(pno, piano(m, 1.0, .9 if k % 2 == 0 else .65), t, g)
        k += 1; t += B / 2
ostinato(2.0, 18.0, .22); ostinato(20.6667, 22.0, .22); ostinato(22.0, 23.6667, .14)
for i in range(4): add(pno, piano(74 + (i % 2) * 2, .6, .7), 19.3333 + i * .3333, .2)   # suspense repeats
add(pno, piano(74, .6, .8), 20.6667 - .02, 0)
pno = reverb(pno, 2.2, .35)
# melody (bars 2-5)
mel = buf()
MEL = [(0, 79, 1.5), (1.5, 77, .5), (2, 74, 2), (4, 75, 1), (5, 74, .5), (5.5, 72, .5), (6, 70, 2),
       (8, 74, 1.5), (9.5, 72, .5), (10, 70, 1), (11, 69, 1), (12, 67, 4)]
for k, m, d in MEL: add(mel, piano(m, d * B + .8, 1.0), bt(8 + k), .3)   # from 7.333
mel = reverb(mel, 2.6, .45)

# ---------- strings ----------
st_ = buf()
add(st_, strings(CH[0], 2.4, 0) * np.linspace(0, 1, int(SR * 2.4)), -0.3, .05)
for b in range(6):
    t0 = A0 + b * BAR
    if t0 < 18.0: add(st_, strings(CH[b % 4], BAR + .7), t0, .045)
n = int(SR * 1.4); tt = np.arange(n) / SR
trem = strings([62, 67, 70], 1.4, 0) * (0.6 + 0.4 * np.sign(np.sin(2 * np.pi * 12 * tt))) * np.linspace(.2, 1, n)
add(st_, trem, 19.3333, .06)
add(st_, strings(CH[0], 2.0), 20.6667, .06)
add(st_, strings([43, 55, 62, 67, 70, 74], 1.6), 23.6667, .05)
st_ = reverb(st_, 3.0, .5)

# ---------- drums: 808 trap ----------
def k808(m=31, d=1.0):
    n = int(SR * d); t = np.arange(n) / SR
    f = hz(m) * (1 + 2.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    return np.tanh(x * 2.2) * .8
def clap():
    n = int(SR * .3); t = np.arange(n) / SR
    e = sum(np.exp(-np.clip(t - o, 0, None) * 60) * (t >= o) for o in (0, .012, .024)) + np.exp(-t * 14) * .5
    return bp(rng.standard_normal(n), 900, 6000) * e * .6
def hat(d=.04):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 8000) * np.exp(-t * 90)
CL, HH = clap(), hat()
drums = buf(); kicks = []; bass = buf()
def groove(a, b, light=False):
    t = a; bi = 0
    while t < b - 1e-6:
        r = RT[bar_of(t)]
        for kb, m in ((0, 0), (1.5, 0), (2.75, 0)):
            tt = t + kb * B
            if tt < b and not (light and kb > 0): add(bass, k808(r + m, 1.1 if kb == 0 else .6), tt, .7); kicks.append(tt)
        if t + 2 * B < b and not light: add(drums, CL, t + 2 * B, .5)
        k = 0
        while k < 8:
            tt = t + k * B / 2
            if tt >= b: break
            if (k == 7 and bi % 2 == 1) and not light:
                for r_ in range(4): add(drums, HH, tt + r_ * B / 8, .1 + .03 * r_)
            else: add(drums, HH, tt, .14 if k % 2 == 0 else .09)
            k += 1
        t += BAR; bi += 1
groove(2.0, 18.0); groove(20.6667, 22.0); groove(22.0, 23.6667, light=True)
add(bass, k808(31, 1.6), 18.3333, .6)
add(bass, k808(31, 1.8), 23.6667, .65)
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.3 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.45 * np.exp(-np.arange(n) / SR * 9))
for i in range(8): add(drums, HH, 19.3333 + i * B / 2, .08 + .01 * i)     # ticking under the envelope

# ---------- fx ----------
def ping(m):
    n = int(SR * 1.2); t = np.arange(n) / SR; f = hz(m)
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6)) * np.exp(-t * 4)
def shutter():
    x = whoosh(.45, 700, 9000) * .6
    n = len(x)
    for i in range(6):
        j = int((i * .045 + .06) * SR); c = bp(rng.standard_normal(int(.02 * SR)), 2000, 9000) * np.exp(-np.arange(int(.02 * SR)) / SR * 200)
        x[j:j + len(c)] += c * .8
    return x
def thud():
    n = int(SR * .8); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * (60 + 80 * np.exp(-t * 25)) * t) * np.exp(-t * 9) + lp(rng.standard_normal(n), 1200) * np.exp(-t * 30) * .6)
def crack():
    n = int(SR * .35); t = np.arange(n) / SR
    cr = np.zeros(n)
    for i in range(14):
        j = int(rng.random() * .12 * SR); m = int(.006 * SR)
        cr[j:j + m] += hp(rng.standard_normal(m), 1500) * (1 - i / 16)
    return cr * .9 + np.sin(2 * np.pi * 180 * t) * np.exp(-t * 40) * .5
def paper(d, up=True):
    n = int(SR * d); t = np.arange(n) / SR; nz = rng.standard_normal(n); y = np.zeros(n)
    for i in range(0, n, 512):
        f = 1200 + 3000 * (i / n if up else 1 - i / n)
        y[i:i + 512] = bp(nz[max(0, i - 2048):i + 512], f * .6, f * 1.5)[-len(y[i:i + 512]):]
    return y * np.sin(np.pi * t / d) ** .7
for i in range(3): add(fx, whoosh(.4, 400, 6000), i * .3333 - .1, .18)
n = int(SR * .8); rv = reverb(np.concatenate([hp(rng.standard_normal(n), 3000) * np.exp(-np.arange(n) / SR * 6), np.zeros(n)]), 1.2, .9)[::-1][:n]
add(fx, rv * np.linspace(0, 1, n) ** 2, 1.2, .45)
add(fx, hit(1.0, 2.4), 2.0, .95)
add(fx, whoosh(.5, 600, 7000), 4.42, .3)
for i in range(5): add(fx, blip(1600 + 200 * i, .025), 5.0 + i * .3333, .07); add(fx, ping(84 + [0, 3, 5, 7, 10][i]) * .3, 5.15 + i * .3333, .05)
for c in range(4):
    c0 = 7.3333 + c * 4 * B
    add(fx, shutter(), c0 - .05, .35)
    add(fx, ping(86), c0 + .45, .07); add(fx, ping(91), c0 + 1.0, .07)
add(fx, whoosh(.5, 600, 7000), 17.75, .3)
add(fx, thud(), 18.3333, .8); add(fx, hit(.6, 1.4), 18.3333, .4)
for i, m in enumerate((79, 82, 86)): add(fx, ping(m), 18.5 + i * .08, .05)
add(fx, paper(.5, True), 19.35, .25)
add(fx, crack(), 20.0, .7)
add(fx, paper(.3, False), 20.05, .3)
add(fx, paper(.37, True), 20.3, .35)
add(fx, hit(1.0, 2.4), 20.6667, .95); stab(20.6667, [67, 70, 74, 79], 1.8, .22)
for i, m in enumerate((86, 89, 91, 94)): add(fx, chime(m), 20.85 + i * .08, .05)
add(fx, whoosh(.5), 21.75, .28); add(fx, hit(.45, 1.0), 22.0, .3)
for t, m in ((22.2, 86), (22.6, 89), (23.1, 94)): add(fx, chime(m, .9), t, .05)
for i in range(8): add(fx, blip(3000, .02), 22.6 + i * .05, .05)
add(fx, whoosh(.5), 23.42, .28); add(fx, hit(.55, 1.5), 23.6667, .45)
fx = reverb(fx, 1.5, .18)

out = buf()
for i, m in enumerate((55, 62, 67, 70, 74)): add(out, piano(m, 2.2, .8), 23.6667 + i * .06, .22)
out = reverb(out, 2.8, .5)

mix = (pno + mel + st_ + drums * 1.0) * side + bass + fx + out
gap = np.ones(N)
i0, i1 = int(1.92 * SR), int(2.0 * SR); gap[i0:i1] = np.linspace(1, .4, i1 - i0)
i0, i1 = int(20.6 * SR), int(20.6667 * SR); gap[i0:i1] = np.linspace(1, .3, i1 - i0)
mix *= gap
f0 = int(24.3 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
stt = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (stt * 32767).astype(np.int16))
print('ok', DUR, 's')
