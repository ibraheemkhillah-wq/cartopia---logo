# Original score for reel #09 (BMW 218i Gran Coupé), synthesised from scratch (no samples).
# 172 BPM liquid drum & bass, D minor (Dm - Bb - F - C): rhodes arpeggio, warm pads, reese bass, two-step breaks.
#   0-2.093   badge match cuts: a thump + shutter tick on every cut over a rising dark pad
#   2.093     black: ring-draw riser, chimes as the badge lights up, reverse cymbal into the drop
#   3.488     drop: hit, full groove | chapters: swish + glass pings on the hotspots | numbers: blip per row
#   19.884    bonus stamp thud | 21.628 breakdown: dial ratchet clicks, a clunk per digit, riser
#   24.767    knob pressed: hit + stab, groove back | 25.814 sahibinden | 27.907 end chord, fade
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 172
B = 60 / BPM
BAR = 4 * B
DUR = 30.0
N = int(SR * DUR)
rng = np.random.default_rng(2181)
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
TI, TLG = 16 * B, 10 * B
C0, CL = 21 * B, 7 * B
TSP, TBO, TPR, TSH, TEN = 49 * B, 55 * B, 62 * B, 74 * B, 80 * B
CUTS = [k * B for k in (0, 1.5, 3, 4, 5, 6, 7, 7.5, 8, 8.5, 9, 9.5)]
def bar_of(t): return int(np.floor((t - TI + 1e-6) / BAR)) % 4
CH = [[62, 65, 69], [58, 62, 65], [60, 65, 69], [60, 64, 67]]     # Dm Bb F C
RT = [38, 34, 41, 36]

def kick():
    n = int(SR * .35); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(45 + 140 * np.exp(-t * 32)) / SR) * np.exp(-t * 9) + hp(rng.standard_normal(n), 3000) * np.exp(-t * 200) * .3
def snare():
    n = int(SR * .3); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 28)
    nz = bp(rng.standard_normal(n), 1500, 9000) * np.exp(-t * 16)
    return body * .6 + nz * .9
def hat(o=False):
    n = int(SR * (.18 if o else .04)); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7000) * np.exp(-t * (14 if o else 90))
def ride():
    n = int(SR * .5); t = np.arange(n) / SR
    return (hp(rng.standard_normal(n), 5000) * .4 + sum(np.sin(2 * np.pi * f * t) for f in (3150, 4270, 5530)) * .08) * np.exp(-t * 7)
def rhodes(m, d=.6, v=1.):
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t + 1.2 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t * 6))
    return x * np.exp(-t * 3.2) * np.minimum(1, t / .003) * v
def pad(ch, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = sum(supersaw(hz(m) * (1 + .002 * np.sin(2 * np.pi * .3 * t + i)), n, .01) for i, m in enumerate(ch + [ch[0] + 12]))
    return lp(x, 1400) * env(n, .25, .2, .85, .5, d - .5)
def reese(m, d):
    n = int(SR * d)
    x = saw(hz(m), n, -.004) + saw(hz(m), n, .004) + .6 * np.sin(2 * np.pi * hz(m) / 2 * np.arange(n) / SR)
    return x * env(n, .01, .1, .9, .08, d - .08)
def ping(m): return chime(m, .7)
def tick(f=2600):
    n = int(SR * .012); t = np.arange(n) / SR
    return bp(rng.standard_normal(n), f * .7, f * 1.4) * np.exp(-t * 400)
def thump():
    n = int(SR * .4); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (55 + 110 * np.exp(-t * 30)) * t) * np.exp(-t * 11) + hp(rng.standard_normal(n), 2500) * np.exp(-t * 60) * .35
def clunk(m):
    n = int(SR * .25); t = np.arange(n) / SR
    return np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 25) * .6 + lp(rng.standard_normal(n), 2500) * np.exp(-t * 80) * .5

drums = buf(); bass = buf(); pads = buf(); keys = buf(); side = np.ones(N)
def duck(t0, depth=.55, rel=.18):
    i = int(t0 * SR); n = int(rel * SR)
    if i >= N: return
    seg = 1 - depth * (1 - np.arange(n) / n) ** 2; m = min(n, N - i)
    side[i:i + m] = np.minimum(side[i:i + m], seg[:m])

def groove(a, b, full=True, g=1.):
    t = a; k = 0
    while t < b - 1e-6:
        bb = k % 8   # 8ths in a bar
        if full:
            if bb in (0, 5): add(drums, kick(), t, .9 * g); duck(t)
            if bb in (2, 6): add(drums, snare(), t, .65 * g)
            if bb in (3,) and (k // 8) % 2: add(drums, snare(), t + B / 4, .12 * g)
            add(drums, ride() if bb % 2 == 0 else hat(), t, (.10 if bb % 2 == 0 else .16) * g)
            add(drums, hat(), t + B / 4, .07 * g)
        else:
            add(drums, hat(), t, .1 * g)
        k += 1; t += B / 2

def harmony(a, b, bass_on=True, keys_on=True, g=1.):
    t = TI + np.ceil((a - TI) / BAR - 1e-6) * BAR if a > TI else a
    if t > a + 1e-6:  # partial bar first
        bi = bar_of(a); d = t - a
        add(pads, pad(CH[bi], d + .3), a, .16 * g)
        if bass_on: add(bass, reese(RT[bi], d), a, .3 * g)
    while t < b - 1e-6:
        bi = bar_of(t); d = min(BAR, b - t)
        add(pads, pad(CH[bi], d + .3), t, .16 * g)
        if bass_on:
            add(bass, reese(RT[bi], d * .62), t, .3 * g); add(bass, reese(RT[bi] + (7 if bi % 2 else 12), d * .3), t + d * .66, .25 * g)
        if keys_on:
            arp = CH[bi] + [CH[bi][1] + 12]
            for j in range(8):
                if t + j * B / 2 < b: add(keys, rhodes(arp[[0, 2, 1, 3, 2, 1, 3, 2][j]] + 12, .5, .9 if j % 2 == 0 else .6), t + j * B / 2, .1 * g)
        t += BAR

# ---------- intro 0-3.488 ----------
n = int(TI * SR); tt = np.arange(n) / SR
raw = sum(supersaw(hz(m), n, .012) for m in (38, 50, 57, 62)); rp = (tt / TI) ** 2
dr = (lp(raw, 300) * (1 - rp) + lp(raw, 2800) * rp) * (tt / TI) ** .6
add(pads, dr, 0, .22)
for c in CUTS: add(fx, thump(), c, .7); add(fx, tick(4000), c, .4); add(fx, whoosh(.18, 1500, 9000), c - .1, .12)
for k in range(int(round(TLG / (B / 2)))): add(drums, hat(), k * B / 2, .05 + .03 * (k % 2))
add(fx, riser(TI - TLG), TLG, .3)
for i, m in enumerate((86, 81, 93)): add(fx, chime(m, 1.6), TLG + .6 + i * .07, .09)
nn = int(.9 * SR); rv = reverb(np.concatenate([hp(rng.standard_normal(nn), 3000) * np.exp(-np.arange(nn) / SR * 6), np.zeros(nn)]), 1.2, .9)[::-1][:nn]
add(fx, rv * np.linspace(0, 1, nn) ** 2, TI - .9, .4)

# ---------- main 3.488-21.628 ----------
add(fx, hit(1.0, 2.4), TI, .95)
groove(TI, TPR); harmony(TI, TPR)
for c in range(4):
    c0 = C0 + c * CL
    add(fx, whoosh(.45, 700, 9000), c0 - .08, .3)
    add(fx, ping(86), c0 + .45, .08)
    if c != 2: add(fx, ping(93), c0 + 2 * B + .35, .08)
add(fx, whoosh(.5, 600, 7000), TSP - .4, .3)
for i in range(6): add(fx, blip(1500 + 220 * i, .025), TSP + .4 * B + i * .8 * B + .12, .07)
add(fx, whoosh(.5, 600, 7000), TBO - .4, .3)
add(fx, riser(.9), TBO + 3.5 * B - .9, .2); add(fx, thump(), TBO + 3.5 * B, .9); add(fx, hit(.6, 1.4), TBO + 3.5 * B, .45)
for i, m in enumerate((81, 86, 89)): add(fx, ping(m), TBO + 3.5 * B + .15 + i * .07, .06)

# ---------- price 21.628-25.814: breakdown, dial ratchet, press ----------
harmony(TPR, TPR + 9 * B, bass_on=False, keys_on=False, g=.9)
groove(TPR, TPR + 9 * B, full=False, g=.8)
add(bass, lp(reese(38, 9 * B), 400), TPR, .22)
DG = [2, 0, 7, 5, 0, 0, 0]
LAND = [TPR + 3.5 * B + i * .75 * B for i in range(7)]; PRESS = TPR + 9 * B
a = -54; t0 = TPR + 2.6 * B
for i, d in enumerate(DG):
    dirn = 1 if i % 2 == 0 else -1; target = -d * 36
    delta = ((dirn * (target - a)) % 360 + 360) % 360
    if delta < 1: delta = 360
    a += dirn * delta
    nclk = max(2, int(round(delta / 18)))
    for j in range(nclk):
        x = j / nclk; tc = t0 + (LAND[i] - t0) * (0.5 - np.cos(np.pi * (x + .5 / nclk)) / 2)
        add(fx, tick(2200 + 900 * (j % 2)), tc, .22)
    add(fx, clunk(62 + [0, 3, 5, 7, 10, 12, 15][i]), LAND[i], .5); add(fx, ping(86 + [0, 3, 5, 7, 10, 12, 15][i]), LAND[i] + .12, .05)
    t0 = LAND[i] + .03
add(fx, riser(PRESS - LAND[-1]), LAND[-1], .3)
add(fx, hit(1.0, 2.4), PRESS, .95); stab(PRESS, [62, 65, 69, 74], 1.6, .2)
for i, m in enumerate((86, 89, 93, 98)): add(fx, chime(m), PRESS + .15 + i * .07, .05)
groove(PRESS, TSH); harmony(PRESS, TSH)

# ---------- sahibinden + end ----------
add(fx, whoosh(.5), TSH - .3, .28); add(fx, hit(.45, 1.0), TSH, .3)
groove(TSH, TEN, full=False, g=1.); harmony(TSH, TEN, bass_on=False, g=.8)
for i in range(4): add(drums, kick(), TSH + i * B * 2, .35); duck(TSH + i * B * 2, .3)
for t, m in ((TSH + .3, 86), (TSH + .8, 89), (TSH + 1.4, 93)): add(fx, chime(m, .9), t, .05)
add(fx, whoosh(.5), TEN - .3, .28); add(fx, hit(.55, 1.5), TEN, .45)
out = buf()
for i, m in enumerate((50, 57, 62, 65, 69, 74)): add(out, rhodes(m, 2.6, 1.), TEN + i * .05, .16)
add(out, pad([62, 65, 69], DUR - TEN), TEN, .14)
out = reverb(out, 2.8, .5)

keys = reverb(keys, 1.8, .35); pads = reverb(pads, 2.2, .3); fx = reverb(fx, 1.4, .18)
bass = lp(bass, 900); bass = np.tanh(bass * 1.5) * .7
mix = (pads + keys + drums) * side + bass * side + fx + out
gap = np.ones(N)
for g0, g1, lv in ((TI - .1, TI, .3), (PRESS - .08, PRESS, .3)):
    i0, i1 = int(g0 * SR), int(g1 * SR); gap[i0:i1] = np.linspace(1, lv, i1 - i0)
mix *= gap
f0 = int(29.2 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
stt = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (stt * 32767).astype(np.int16))
print('ok', DUR, 's')
