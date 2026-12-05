# Original score for the "Bu Araba Kaç TL?" reel, synthesised from scratch (no samples).
# 120 BPM, D minor, 22.5 s. Sections follow the video timeline in reel.html.
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 120
B = 60 / BPM            # one beat = 0.5 s
DUR = 22.5
N = int(SR * DUR)
rng = np.random.default_rng(7)

def buf(): return np.zeros(N)
def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)

def add(dst, src, t, gain=1.0):
    i = int(t * SR)
    if i >= N: return
    n = min(len(src), N - i)
    dst[i:i + n] += src[:n] * gain

def env_adsr(n, a, d, s, r, total):
    t = np.arange(n) / SR
    e = np.where(t < a, t / max(a, 1e-4), 1.0)
    e = np.where((t >= a) & (t < a + d), 1 - (1 - s) * (t - a) / max(d, 1e-4), e)
    e = np.where(t >= a + d, s, e)
    rel = np.clip((t - total) / r, 0, 1)
    return e * (1 - rel)

def saw(f, n, detune=0.0, phase=0.0):
    t = np.arange(n) / SR
    return 2 * ((t * f * (1 + detune) + phase) % 1.0) - 1

def supersaw(f, n):
    out = np.zeros(n)
    for d in (-0.012, -0.006, 0.0, 0.006, 0.012):
        out += saw(f, n, d, rng.random())
    return out / 5

def reverb(x, secs=2.2, mix=0.3, tone=5000):
    n = int(SR * secs)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 3.2)
    ir = lp(ir, tone)
    ir /= np.sqrt(np.sum(ir ** 2))
    wet = fftconvolve(x, ir)[:len(x)]
    return x * (1 - mix) + wet * mix * 1.6

# ---------- chords: Dm  Bb  F  C  (one per bar, 2 s) ----------
PROG = [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]]
ROOT = [38, 34, 41, 36]
def bar_of(t): return int(t // (4 * B)) % 4

# ---------- pad ----------
pad = buf()
for bar in range(11):
    t0 = bar * 4 * B
    ch = PROG[bar % 4]
    n = int(SR * (4 * B + 1.2))
    tone = np.zeros(n)
    for m in ch:
        tone += supersaw(hz(m), n)
    tone *= env_adsr(n, 0.25, 0.6, 0.8, 1.0, 4 * B)
    add(pad, tone, t0, 0.22)
# filter automation: closed intro, open groove, dark breakdown, open drop
tt = np.arange(N) / SR
cut = np.interp(tt, [0, 2, 6, 11, 11.3, 13.9, 14, 19.5, 22.5],
                     [500, 1600, 2600, 2600, 700, 1800, 4200, 3000, 900])
# block-wise varying low-pass
padf = np.zeros(N)
blk = 2048
zi_prev = None
for i in range(0, N, blk):
    sos = butter(2, cut[i], 'low', fs=SR, output='sos')
    padf[i:i + blk] = sosfilt(sos, pad[max(0, i - 4096):i + blk])[-len(pad[i:i + blk]):]
pad = reverb(padf, 2.6, 0.35)

# ---------- drums ----------
def kick():
    n = int(SR * 0.45); t = np.arange(n) / SR
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t * 7.5)
    k[:200] += rng.standard_normal(200) * np.linspace(0.5, 0, 200)
    return np.tanh(k * 1.6)

def clap():
    n = int(SR * 0.35); t = np.arange(n) / SR
    nz = bp(rng.standard_normal(n), 900, 5000)
    e = np.zeros(n)
    for off in (0, 0.011, 0.022):
        i = int(off * SR); e[i:] += np.exp(-(t[:n - i]) * 22)
    return nz * e * 0.6

def hat(open_=False):
    n = int(SR * (0.22 if open_ else 0.05)); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 7500) * np.exp(-t * (14 if open_ else 70))

def snare():
    n = int(SR * 0.2); t = np.arange(n) / SR
    return (bp(rng.standard_normal(n), 1500, 7000) * 0.7 + np.sin(2 * np.pi * 190 * t) * 0.4) * np.exp(-t * 20)

drums = buf(); kicks = []
K, C, H, HO, SN = kick(), clap(), hat(), hat(True), snare()
def groove(a, b, claps=True, hats=True):
    t = a
    while t < b - 1e-6:
        add(drums, K, t, 0.95); kicks.append(t)
        if claps and int(round(t / B)) % 2 == 1: add(drums, C, t, 0.55)
        if hats:
            add(drums, HO, t + B / 2, 0.16)
            for s in (0.25, 0.75): add(drums, H, t + B * s, 0.11)
        t += B
groove(2, 6, claps=False)
groove(6, 11)
groove(14, 19.5)
for t in np.arange(1.0, 2.0, B / 4): add(drums, H, t, 0.05 + 0.08 * (t - 1))     # intro hat build
# snare roll into the reveal
for i, t in enumerate(np.arange(12, 13.75, B / 2)): add(drums, SN, t, 0.12 + 0.02 * i)
for i, t in enumerate(np.arange(13, 13.875, B / 4)): add(drums, SN, t, 0.25 + 0.03 * i)

# sidechain envelope from kicks
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.32 * SR), N - i)
    side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.65 * np.exp(-np.arange(n) / SR * 9))

# ---------- bass ----------
bass = buf()
def bass_note(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * hz(m) * t) + 0.35 * lp(saw(hz(m), n), 400)
    return x * env_adsr(n, 0.005, 0.1, 0.8, 0.04, d - 0.04)
for a, b in ((2, 11), (14, 19.5)):
    t = a
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        add(bass, bass_note(r, B / 2), t + B / 2, 0.5)     # off-beat bass
        t += B
bass = lp(bass, 900)

# ---------- pluck arpeggio ----------
arp = buf()
def pluck(m):
    n = int(SR * 0.35); t = np.arange(n) / SR
    x = 0.6 * saw(hz(m), n) + 0.4 * np.sign(np.sin(2 * np.pi * hz(m) * 2 * t))
    return lp(x * np.exp(-t * 11), 3200)
for a, b, g in ((2, 11, 0.11), (14, 19.5, 0.14)):
    t, k = a, 0
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        pat = [ch[0] + 12, ch[2] + 12, ch[1] + 12, ch[3] + 12, ch[2] + 24, ch[1] + 12, ch[3] + 12, ch[2] + 12]
        add(arp, pluck(pat[k % 8]), t, g)
        t += B / 2; k += 1
arp = reverb(arp, 1.6, 0.3)

# ---------- fx ----------
fx = buf()
def whoosh(d=0.6, lo=400, hi=6000):
    n = int(SR * d); t = np.arange(n) / SR
    x = rng.standard_normal(n)
    e = np.sin(np.pi * t / d) ** 2
    lo_band = bp(x, lo, hi)
    return lo_band * e

def impact(depth=1.0):
    n = int(SR * 2.5); t = np.arange(n) / SR
    boom = np.sin(2 * np.pi * (38 + 60 * np.exp(-t * 6)) * t) * np.exp(-t * 2.2)
    crash = hp(rng.standard_normal(n), 3000) * np.exp(-t * 3) * 0.35
    return (boom * depth + crash) * 0.9

def riser(d):
    n = int(SR * d); t = np.arange(n) / SR
    x = np.zeros(n); blk = 1024
    nz = rng.standard_normal(n)
    for i in range(0, n, blk):
        f = 400 + 7000 * (i / n) ** 2
        x[i:i + blk] = bp(nz[max(0, i - 2048):i + blk], f, min(f * 1.6, 20000))[-len(x[i:i + blk]):]
    f = 220 * 2 ** (2 * t / d)
    tone = saw(1, n) * 0
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25
    return (x + tone) * (t / d) ** 2

def tick(f=1800):
    n = int(SR * 0.09); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t * 60)

def reverse_cymbal(d=1.0):
    n = int(SR * d); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 4000) * (t / d) ** 3

def chime(m):
    n = int(SR * 1.5); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * hz(m) * t) + 0.3 * np.sin(2 * np.pi * hz(m) * 3.01 * t)) * np.exp(-t * 3.5)

add(fx, impact(0.7), 0.0, 0.55)
add(fx, whoosh(0.7), 1.45, 0.35)                 # hook -> car
add(fx, whoosh(0.5, 1500, 9000), 2.25, 0.22)      # light sweep over car
for i, t in enumerate((3.4, 3.65, 3.9, 4.15)): add(fx, tick(2600), t, 0.12)   # spec chips
add(fx, whoosh(0.55), 5.75, 0.3)                  # car moves up
for t in (6.0, 6.35, 6.7): add(fx, whoosh(0.35, 800, 7000), t, 0.25)          # cards
add(fx, riser(3.0), 11.0, 0.5)
for t, f in ((11, 1500), (12, 1500), (13, 2000)):
    add(fx, tick(f), t, 0.45); add(fx, impact(0.25)[: int(SR * 0.4)], t, 0.25)
for t in np.arange(11.25, 13.9, 0.25): add(fx, tick(3200), t, 0.06)          # clock
add(fx, reverse_cymbal(1.0), 13.0, 0.35)
add(fx, impact(1.0), 14.0, 0.85)
add(fx, whoosh(0.7), 17.3, 0.3)
add(fx, impact(0.6), 19.5, 0.55)
for i, m in enumerate((74, 77, 81, 86)): add(fx, chime(m), 19.6 + i * 0.12, 0.07)
fx = reverb(fx, 1.8, 0.2)

# ---------- outro chord ----------
out = buf()
n = int(SR * 3.0)
tone = sum(supersaw(hz(m), n) for m in (50, 57, 62, 65, 69)) / 5
tone = lp(tone * env_adsr(n, 0.02, 0.5, 0.6, 1.6, 1.4), 1800)
add(out, tone, 19.5, 0.35)
out = reverb(out, 3.0, 0.45)

# ---------- mix ----------
mix = pad * side * 0.9 + bass * side * 1.0 + arp * side * 0.9 + drums + fx + out
# breakdown pad duck at 13.9-14.0 (tiny silence before the reveal)
gap = np.ones(N); i0, i1 = int(13.88 * SR), int(14.0 * SR)
gap[i0:i1] = np.linspace(1, 0.05, i1 - i0)
mix *= gap
fade = np.ones(N); f0 = int(21.3 * SR); fade[f0:] = np.linspace(1, 0, N - f0)
mix *= fade
mix = hp(mix, 28)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 9)], 1)   # slight width
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
