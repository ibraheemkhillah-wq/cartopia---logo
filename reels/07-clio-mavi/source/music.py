# Original score for reel #07 (Renault Clio, mavi), synthesised from scratch (no samples).
# 120 BPM, F minor (Fm - Db - Ab - Eb), synthwave / retrowave: gated-reverb snare, 16th octave bass, saw arp, PWM-ish lead.
# Sections follow reel.html:
#   0.0-3.5   teaser: gated tom + laser stab on every cut, filtered arp underneath, riser
#   3.5-4.0   "KARSINIZDA": reverse swell, everything drops out
#   4.0-13.0  drop: full synthwave groove; 12.0 bonus stab
#   13.0-14.0 suspense: heartbeat kick + ticking, gauge hum rises
#   14.0      START pressed: button click, starter crank, engine rev with the needle sweep, settle
#   14.8      price: hit + chord + chimes; 16-18 sahibinden light groove + typing; 18-20 end chord, fade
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
rng = np.random.default_rng(707)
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
def s16(t0, k): return t0 + k * B / 4
def bar_of(t): return int((t + 1e-6) // BAR) % 4
PROG = [[53, 56, 60, 63], [49, 53, 56, 60], [48, 51, 56, 60], [51, 55, 58, 62]]   # Fm7 Dbmaj7 Ab/C Eb
ROOT = [29, 25, 32, 27]

# ---------- drums ----------
def kick():
    n = int(SR * 0.4); t = np.arange(n) / SR
    k = np.sin(2 * np.pi * np.cumsum(46 + 140 * np.exp(-t * 32)) / SR) * np.exp(-t * 7)
    return np.tanh(k * 2.0)
def gsnare():   # gated reverb snare
    n = int(SR * 0.34); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 185 * t) * np.exp(-t * 25)
    nz = bp(rng.standard_normal(n), 900, 9000)
    gate = np.where(t < 0.24, 1.0, np.exp(-(t - 0.24) * 80))
    return (body * .7 + nz * 0.55 * np.exp(-t * 4) * gate) * 0.9
def hat(d=0.05, o=False):
    n = int(SR * (0.25 if o else d)); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7000) * np.exp(-t * (14 if o else 70))
def gtom(f):
    n = int(SR * 0.45); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(f * (1 + .8 * np.exp(-t * 14))) / SR) * np.exp(-t * 6)
    return reverb(x, 0.6, 0.35) * np.where(t < .3, 1, np.exp(-(t - .3) * 60))
K, SN, HH, OH = kick(), gsnare(), hat(), hat(o=True)
drums = buf(); kicks = []
def groove(a, b, light=False):
    t = a
    while t < b - 1e-6:
        for k in (0, 4, 8, 12):
            if s16(t, k) < b: add(drums, K, s16(t, k), .55 if light else .9); kicks.append(s16(t, k))
        for k in (4, 12):
            if s16(t, k) < b and not light: add(drums, SN, s16(t, k), .5)
        for k in range(16):
            if s16(t, k) < b: add(drums, HH, s16(t, k), .1 if k % 2 else .05)
        for k in (2, 6, 10, 14):
            if s16(t, k) < b and not light: add(drums, OH, s16(t, k), .05)
        t += BAR
groove(4.0, 13.0); groove(14.8, 16.0); groove(16.0, 18.0, light=True)
for i in range(7): add(drums, gtom(110 - i * 6), i * B, .5); add(drums, K, i * B, .45); kicks.append(i * B)
for i, tt in enumerate((12.5, 12.625, 12.75, 12.875)): add(drums, gtom(170 - i * 22), tt, .4)
for i in range(4): add(drums, K, 13.0 + i * .25 + (i % 2) * .0, .35 if i % 2 else .55)   # heartbeat
for i in range(8): add(drums, HH, 13.5 + i * .0625, .06 + .012 * i)
add(drums, K, 14.8, 1.0); kicks.append(14.8); add(drums, K, 18.0, .9); kicks.append(18.0)
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.25 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.6 * np.exp(-np.arange(n) / SR * 11))

# ---------- bass: 16th octave saw ----------
bass = buf()
def bnote(m, d=0.12):
    n = int(SR * d)
    x = (saw(hz(m), n) + saw(hz(m), n, .006)) * .5
    return lp(x, 900) * env(n, 0.003, 0.05, 0.6, 0.03, d - 0.03)
for a, b in ((4.0, 13.0), (14.8, 16.0)):
    t = a
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        for k in range(16):
            if s16(t, k) < b: add(bass, bnote(r + (12 if k % 2 else 0)), s16(t, k), .5)
        t += BAR
def subn(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    return np.sin(2 * np.pi * hz(m) * t) * env(n, .01, .1, .9, .3, d - .3)
add(bass, subn(29, 2.0), 18.0, .6)
bass = lp(bass, 1400)

# ---------- arp + lead + pad ----------
arp = buf()
def pluck(m, d=0.18):
    n = int(SR * d); t = np.arange(n) / SR
    return (saw(hz(m), n) * .6 + sq(hz(m) * 2, n) * .2) * np.exp(-t * 16)
ARP = [0, 1, 2, 3, 2, 1, 2, 3]
def arps(a, b, g):
    t = a
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        for k in range(16):
            if s16(t, k) < b: add(arp, pluck(ch[ARP[k % 8]] + 12), s16(t, k), g)
        t += BAR
arps(0.0, 3.45, .12); arps(4.0, 13.0, .14); arps(14.8, 18.0, .1)
arp = sweep_lp(arp, [0, 3.4, 4, 13, 14.8, 16, 18, 20], [700, 3500, 3200, 3200, 4200, 2600, 2200, 900])
arp = reverb(arp, 1.6, .3)
# ping-pong delay feel on arp
arp = arp + np.roll(arp, int(B * .75 * SR)) * .3

lead = buf()
def lnote(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    vib = 1 + .004 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / .3, 0, 1)
    f = hz(m)
    x = (np.sign(np.sin(2 * np.pi * np.cumsum(np.full(n, f) * vib) / SR + .6 * np.sin(2 * np.pi * .7 * t))) * .5 +
         saw(f, n, .004) * .5)
    return lp(x, 2600) * env(n, .02, .1, .8, .12, d - .12)
MEL = [(0, 72, 1.0), (1.0, 75, .5), (1.5, 77, .5), (2.0, 80, 1.5), (3.5, 79, .5),
       (4.0, 77, 1.0), (5.0, 75, .5), (5.5, 73, .5), (6.0, 72, 2.0)]
for base in (6.0, 10.0):
    for dt, m, d in MEL:
        if base + dt < 13.0: add(lead, lnote(m, min(d, 13.0 - base - dt)), base + dt, .16)
for dt, m, d in ((0, 84, .5), (.5, 80, .5)): add(lead, lnote(m, d), 15.0 + dt, .12)
lead = reverb(lead, 2.2, .35)

pad = buf()
for bar in range(10):
    ch = PROG[bar % 4]; n = int(SR * (BAR + 1.0))
    tone = sum(supersaw(hz(m), n, 0.012) for m in ch)
    add(pad, tone * env(n, 0.3, 0.5, 0.8, 0.9, BAR), bar * BAR, 0.055)
pad = sweep_lp(pad, [0, 3.4, 4, 13, 13.9, 14.8, 18, 20], [500, 1800, 2600, 2600, 600, 3400, 2200, 700])
pad = reverb(pad, 2.8, 0.45)

# ---------- fx ----------
def laser(d=.3):
    n = int(SR * d); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(2400 * np.exp(-t * 14) + 200) / SR) * np.exp(-t * 9)
def click():
    n = int(SR * .05); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1500, 6000) * .6 + np.sin(2 * np.pi * 900 * t) * .5) * np.exp(-t * 120)
def engine():   # starter crank 14.0-14.32, catch + rev up to 14.4, back down to idle by 14.78
    d = 1.6; n = int(SR * d); t = np.arange(n) / SR
    rpm = np.interp(t, [0, .32, .36, .4, .78, 1.6], [3.5, 5, 12, 60, 22, 14])
    ph = 2 * np.pi * np.cumsum(rpm) / SR
    firing = (np.sin(ph) > .2).astype(float)
    crank = bp(rng.standard_normal(n), 200, 1600) * (0.5 + 0.5 * np.sin(2 * np.pi * np.cumsum(np.full(n, 9.0)) / SR) ** 2)
    crank *= np.clip((.34 - t) / .05, 0, 1)
    eng = np.tanh(3 * (np.sin(ph * 2) + .6 * np.sin(ph * 4) + .5 * saw(1, n) * 0 + .7 * firing - .35))
    eng = lp(eng + .3 * bp(rng.standard_normal(n), 300, 3000) * firing, 2200)
    eng *= np.clip((t - .32) / .04, 0, 1) * np.interp(t, [0, .4, .78, 1.0, 1.6], [1, 1, .55, .4, 0])
    return crank * .6 + eng * .7
def hum(d):
    n = int(SR * d); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(55 + 60 * (t / d) ** 2) / SR) * (t / d) * .6
for i in range(7): add(fx, laser(), i * B, .14); add(fx, whoosh(0.25, 1500, 9000), i * B - 0.12, 0.15)
add(fx, riser(2.0), 1.5, 0.3)
n = int(SR * .5); rv = reverb(np.concatenate([lp(rng.standard_normal(n), 6000) * np.exp(-np.arange(n) / SR * 8), np.zeros(n)]), 1.0, .9)[::-1][:n]
add(fx, rv * np.linspace(0, 1, n) ** 2, 3.5, .5)
add(fx, hit(1.0, 2.2), 4.0, 0.9); stab(4.0, [m + 12 for m in PROG[0]], 1.3, 0.2)
for t in (5.5, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0): add(fx, whoosh(0.3, 900, 8000), t - 0.13, 0.2)
for i in range(4): add(fx, blip(2400 + 300 * i), 5.65 + i * 0.12, 0.08)
stab(12.0, [m + 12 for m in PROG[2]], 0.9, 0.18)
add(fx, whoosh(0.4, 600, 6000), 12.95, 0.3)
add(fx, hum(.9), 13.1, .25)
for i in range(4): add(fx, blip(1800, .03), 13.55 + i * .125, .06)
add(fx, click(), 14.0, .7)
add(fx, engine(), 14.0, .75)
for i in range(16): add(fx, blip(1200 + 140 * i, .02), 14.0 + i * .025, .03)    # tick sweep with the needle
add(fx, whoosh(0.15, 2000, 10000), 14.68, 0.25)
add(fx, hit(1.0, 2.2), 14.8, 0.95); stab(14.8, [m + 12 for m in PROG[0]], 1.6, 0.3)
for i, m in enumerate((84, 87, 89, 92)): add(fx, chime(m), 15.0 + i * 0.08, 0.05)
add(fx, whoosh(0.5), 15.75, 0.28); add(fx, hit(0.45, 1.0), 16.0, 0.32)
for t, m in ((16.25, 84), (16.75, 87), (17.4, 92)): add(fx, chime(m, 0.9), t, 0.05)
for i in range(8): add(fx, blip(3000, 0.02), 16.75 + i * 0.05, 0.05)
add(fx, whoosh(0.5), 17.75, 0.28); add(fx, hit(0.55, 1.5), 18.0, 0.45)
fx = reverb(fx, 1.4, 0.15)

out = buf(); n = int(SR * 2.0)
tone = sum(supersaw(hz(m), n) for m in (41, 53, 60, 63, 65, 68, 72)) / 7
add(out, lp(tone * env(n, 0.05, 0.4, 0.6, 1.0, 1.0), 2400), 18.0, 0.3)
for i, m in enumerate((72, 75, 80, 84)): add(out, pluck(m, .6), 18.0 + i * 0.12, .18)
out = reverb(out, 2.5, 0.45)

mix = (pad + arp + lead + bass) * side + drums + fx + out
gap = np.ones(N)
i0, i1 = int(3.42 * SR), int(3.5 * SR); gap[i0:i1] = np.linspace(1, .15, i1 - i0)
i0, i1 = int(3.5 * SR), int(4.0 * SR); gap[i0:i1] = .15 + .85 * np.linspace(0, 1, i1 - i0) ** 3
mix *= gap
f0 = int(19.0 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.35) / np.tanh(1.35)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
