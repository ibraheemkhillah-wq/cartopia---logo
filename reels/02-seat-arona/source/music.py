# Original score for reel #02 (Seat Arona showcase), synthesised from scratch (no samples).
# 100 BPM, C minor, 24 s, dark cinematic half-time. Sections follow reel.html:
#   0.0-4.8  teaser: drone + a hit on every cut (one per beat), riser into the drop
#   4.8-16.8 drop: braam, half-time drums, 808 with glides, bell arp, strings
#   16.8-19.2 suspense: everything drops out, heartbeat + clock, reverse cymbal, short silence
#   19.2-21.6 reveal: big impact, full beat back
#   21.6-24.0 sahibinden store card (beat continues)
#   24.0-26.4 outro: sustained chord, fade
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 100
B = 60 / BPM            # 0.6 s
BAR = 4 * B             # 2.4 s
DUR = 26.4
N = int(SR * DUR)
rng = np.random.default_rng(11)

def buf(): return np.zeros(N)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)

def add(dst, src, t, gain=1.0):
    i = int(t * SR)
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

def supersaw(f, n, spread=0.01):
    return sum(saw(f, n, d * spread, rng.random()) for d in (-1, -.5, 0, .5, 1)) / 5

def reverb(x, secs=2.5, mix=0.3, tone=5000, decay=2.8):
    n = int(SR * secs)
    ir = lp(rng.standard_normal(n) * np.exp(-np.arange(n) / SR * decay), tone)
    ir /= np.sqrt(np.sum(ir ** 2))
    return x * (1 - mix) + fftconvolve(x, ir)[:len(x)] * mix * 1.6

# Cm  Ab  Fm  G   (one chord per bar)
PROG = [[48, 51, 55, 60], [44, 48, 51, 56], [41, 44, 48, 53], [43, 47, 50, 55]]
ROOT = [36, 32, 29, 31]
def bar_of(t): return int((t + 1e-6) // BAR) % 4

tt = np.arange(N) / SR

# ---------- strings / pad ----------
pad = buf()
for bar in range(12):
    t0 = bar * BAR; ch = PROG[bar % 4]
    n = int(SR * (BAR + 1.5))
    tone = sum(supersaw(hz(m), n, 0.007) for m in ch) + 0.5 * supersaw(hz(ch[0] - 12), n, 0.004)
    add(pad, tone * env(n, 0.4, 0.8, 0.85, 1.2, BAR), t0, 0.16)
cut = np.interp(tt, [0, 4.6, 4.8, 9.6, 16.6, 16.8, 19.1, 19.2, 21.6, 24.0, 26.4],
                    [350, 900, 2400, 3200, 3600, 420, 700, 4200, 3600, 3000, 700])
padf = np.zeros(N)
for i in range(0, N, 2048):
    sos = butter(2, cut[i], 'low', fs=SR, output='sos')
    seg = pad[max(0, i - 4096):i + 2048]
    padf[i:i + 2048] = sosfilt(sos, seg)[-len(pad[i:i + 2048]):]
pad = reverb(padf, 3.0, 0.4)

# ---------- drone (teaser + suspense) ----------
drone = buf()
n = int(SR * 5.2)
d = (np.sin(2 * np.pi * hz(24) * np.arange(n) / SR) + 0.4 * lp(saw(hz(36), n), 300)) * env(n, 1.5, 0.1, 1, 0.4, 4.6)
add(drone, d, 0, 0.5)
n = int(SR * 2.5)
d = (np.sin(2 * np.pi * hz(24) * np.arange(n) / SR) + 0.3 * lp(saw(hz(36.1), n), 260)) * env(n, 0.3, 0.1, 1, 0.15, 2.3)
add(drone, d, 16.8, 0.55)

# ---------- drums ----------
def kick808():
    n = int(SR * 0.5); t = np.arange(n) / SR
    f = 42 + 140 * np.exp(-t * 32)
    k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 6)
    k[:180] += rng.standard_normal(180) * np.linspace(.6, 0, 180)
    return np.tanh(k * 2.0)

def snare():
    n = int(SR * 0.4); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * 185 * t) * np.exp(-t * 25) * 0.5
    nz = bp(rng.standard_normal(n), 1200, 8000) * np.exp(-t * 13)
    return reverb(body + nz, 0.8, 0.25, 6000, 6)

def hat(open_=False):
    n = int(SR * (0.25 if open_ else 0.045)); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 8000) * np.exp(-t * (12 if open_ else 80))

def heartbeat():
    n = int(SR * 0.3); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (48 + 40 * np.exp(-t * 25)) * t) * np.exp(-t * 14)

drums = buf(); kicks = []
K, S, H, HO, HB = kick808(), snare(), hat(), hat(True), heartbeat()
def beat(a, b):
    t = a
    while t < b - 1e-6:
        pos = round((t - a) / B) % 8          # 2-bar pattern in beats
        if pos in (0, 2.5, 4, 5.5) or pos in (0, 4): pass
        bt = t - a; bar_beat = round(bt / B) % 4
        if bar_beat == 0: add(drums, K, t, 0.9); kicks.append(t)
        if bar_beat == 2: add(drums, S, t, 0.55)
        if bar_beat == 1 and round(bt / BAR) % 2 == 1: add(drums, K, t + B / 2, 0.75); kicks.append(t + B / 2)
        if bar_beat == 3: add(drums, K, t + B / 2, 0.6); kicks.append(t + B / 2)
        # trap hats: 8ths, with a 1/16 roll on the last beat of every 2nd bar
        roll = bar_beat == 3 and round(bt / BAR) % 2 == 1
        step = B / 4 if roll else B / 2
        for k, s in enumerate(np.arange(0, B - 1e-6, step)):
            add(drums, H, t + s, 0.10 + (0.03 * k if roll else 0))
        if bar_beat == 1: add(drums, HO, t + B / 2, 0.08)
        t += B
beat(4.8, 16.8)
beat(19.2, 24.0)
add(drums, K, 24.0, 0.8)
# heartbeat in suspense: double thump per beat
for t in np.arange(16.8, 19.0, B):
    add(drums, HB, t, 0.55); add(drums, HB, t + 0.16, 0.35)
# snare build at the end of the suspense
for i, t in enumerate(np.arange(18.0, 19.05, B / 4)): add(drums, S, t, 0.08 + 0.025 * i)

side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.35 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.6 * np.exp(-np.arange(n) / SR * 8))

# ---------- 808 bass with glides ----------
bass = buf()
def b808(m_from, m_to, d):
    n = int(SR * d); t = np.arange(n) / SR
    m = m_to + (m_from - m_to) * np.exp(-t * 18)
    f = 440 * 2 ** ((m - 69) / 12)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return np.tanh(x * 1.8) * env(n, 0.004, 0.2, 0.75, 0.08, d - 0.08)
for a, b in ((4.8, 16.8), (19.2, 24.0)):
    t = a; prev = ROOT[bar_of(t)]
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        add(bass, b808(prev, r, BAR * 0.62), t, 0.55)
        add(bass, b808(r, r + 12 if bar_of(t) % 2 else r, BAR * 0.3), t + BAR * 0.69, 0.4)
        prev = r; t += BAR
add(bass, b808(ROOT[0] + 12, ROOT[0], 2.2), 24.0, 0.5)
bass = lp(bass, 700)

# ---------- bell motif ----------
bells = buf()
def bell(m, d=1.4):
    n = int(SR * d); t = np.arange(n) / SR; f = hz(m)
    x = np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 6) + 0.25 * np.sin(2 * np.pi * f * 5.4 * t) * np.exp(-t * 10)
    return x * np.exp(-t * 3)
MOTIF = [(0, 72), (0.75, 75), (1.5, 79), (2.0, 77), (2.5, 75), (3.0, 74)]   # beats, midi
for t0 in (0.0, 2.4):
    for b_, m in MOTIF: add(bells, bell(m), t0 + b_ * B, 0.10 if t0 == 0 else 0.12)
for a, b in ((4.8, 16.8), (19.2, 24.0)):
    t, k = a, 0
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        pat = [ch[0] + 24, ch[2] + 12, ch[1] + 24, ch[2] + 12, ch[3] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12]
        add(bells, bell(pat[k % 8], 0.9), t, 0.065)
        t += B / 2; k += 1
bells = reverb(bells, 2.4, 0.38)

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

def braam(t0, ch, d=3.0, g=0.3):
    n = int(SR * d)
    x = sum(supersaw(hz(m - 12), n, 0.015) for m in ch[:3])
    x = np.tanh(lp(x, 900) * 2.5) * env(n, 0.03, 0.6, 0.5, 1.2, d - 1.2)
    add(fx, x, t0, g)

def riser(d):
    n = int(SR * d); t = np.arange(n) / SR
    nz = rng.standard_normal(n); x = np.zeros(n)
    for i in range(0, n, 1024):
        f = 300 + 8000 * (i / n) ** 2
        x[i:i + 1024] = bp(nz[max(0, i - 2048):i + 1024], f, min(f * 1.6, 20000))[-len(x[i:i + 1024]):]
    tone = np.sin(2 * np.pi * np.cumsum(180 * 2 ** (2.5 * t / d)) / SR) * 0.25
    return (x + tone) * (t / d) ** 2

def tick(f=2400):
    n = int(SR * 0.07); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 70)

def chime(m):
    n = int(SR * 1.8); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(2 * np.pi * hz(m) * 3.01 * t)) * np.exp(-t * 3)

# teaser: a hit + whoosh on each cut (beats 0..6), "Karşınızda" beat 7
for i in range(7):
    t = i * B
    add(fx, hit(0.45 + 0.05 * i, 0.7), t, 0.35)
    add(fx, whoosh(0.28, 1500, 9000), t - 0.12, 0.25)
add(fx, riser(2.4), 2.4, 0.45)
n = int(SR * 0.9); add(fx, hp(rng.standard_normal(n), 4000) * (np.arange(n) / n) ** 3, 3.9, 0.3)
# drop
add(fx, hit(1.0, 2.5), 4.8, 0.9); braam(4.8, PROG[0], 3.0, 0.32)
# feature cuts: whoosh into each shot
for t in (7.2, 9.6, 10.8, 12.0, 13.2, 14.4, 15.6):
    add(fx, whoosh(0.35, 900, 8000), t - 0.17, 0.22)
for t in (7.5, 7.75, 8.0, 8.25): add(fx, tick(3000), t, 0.08)          # spec counters
# suspense
for t in np.arange(16.8, 19.05, B / 2): add(fx, tick(1800 if (t - 16.8) % B < 1e-3 else 2600), t, 0.12)
add(fx, riser(2.3), 16.8, 0.45)
n = int(SR * 1.0); add(fx, hp(rng.standard_normal(n), 4500) * (np.arange(n) / n) ** 3, 18.2, 0.4)
# reveal
add(fx, hit(1.0, 2.5), 19.2, 1.0); braam(19.2, PROG[0], 2.6, 0.3)
for i in range(7): add(fx, tick(3400), 19.25 + i * 0.1, 0.1)             # digits locking
for i, m in enumerate((72, 75, 79, 84)): add(fx, chime(m), 20.0 + i * 0.1, 0.06)
add(fx, whoosh(0.6), 21.35, 0.3); add(fx, hit(0.45, 1.2), 21.6, 0.35)
for i, m in enumerate((79, 84)): add(fx, chime(m), 21.85 + i * 0.12, 0.06)   # store card pop
add(fx, whoosh(0.6), 23.75, 0.3); add(fx, hit(0.5, 1.5), 24.0, 0.45)
fx = reverb(fx, 2.0, 0.22)

# ---------- outro chord ----------
out = buf(); n = int(SR * 2.6)
tone = sum(supersaw(hz(m), n) for m in (48, 55, 60, 63, 67)) / 5
add(out, lp(tone * env(n, 0.05, 0.5, 0.6, 1.2, 1.4), 1800), 24.0, 0.32)
out = reverb(out, 3.0, 0.45)

# ---------- mix ----------
mix = pad * side * 0.85 + drone + bass * side + bells * side + drums + fx + out
gap = np.ones(N)
for a, b in ((4.70, 4.80), (19.10, 19.20)):
    i0, i1 = int(a * SR), int(b * SR); gap[i0:i1] = np.linspace(1, 0.04, i1 - i0)
mix *= gap
f0 = int(25.2 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.35) / np.tanh(1.35)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
