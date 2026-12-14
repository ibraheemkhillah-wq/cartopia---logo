# Original score for the Bayon price-drop story, synthesised from scratch (no samples).
# 120 BPM, F major, 15 s, bright pop. Sections follow story.html:
#   0-3 hook, 3-7 price drop (strike 4.0, digits 4.6-5.3, badge 5.45), 7-10.5 previous video (tap 8.65),
#   10.5-13 sahibinden store, 13-15 end card.
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 120
B = 60 / BPM            # one beat = 0.5 s
DUR = 15.0
N = int(SR * DUR)
rng = np.random.default_rng(21)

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

# ---------- chords: F  C  Dm  Bb  (one per bar, 2 s) ----------
PROG = [[53, 57, 60, 65], [52, 55, 60, 64], [50, 53, 57, 62], [50, 53, 58, 62]]
ROOT = [41, 36, 38, 34]
def bar_of(t): return int(t // (4 * B)) % 4

pad = buf()
for bar in range(8):
    ch = PROG[bar % 4]; n = int(SR * (4 * B + 1.2))
    tone = sum(supersaw(hz(m), n) for m in ch)
    add(pad, tone * env_adsr(n, 0.2, 0.6, 0.8, 1.0, 4 * B), bar * 4 * B, 0.18)
tt = np.arange(N) / SR
cut = np.interp(tt, [0, 2.9, 3.0, 10.5, 13, 15], [1400, 2600, 4200, 4200, 3200, 1500])
padf = np.zeros(N)
for i in range(0, N, 2048):
    sos = butter(2, cut[i], 'low', fs=SR, output='sos')
    padf[i:i + 2048] = sosfilt(sos, pad[max(0, i - 4096):i + 2048])[-len(pad[i:i + 2048]):]
pad = reverb(padf, 2.4, 0.3)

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
        add(drums, K, t, 0.9); kicks.append(t)
        if claps and int(round(t / B)) % 2 == 1: add(drums, C, t, 0.55)
        if hats:
            add(drums, HO, t + B / 2, 0.14)
            for s in (0.25, 0.75): add(drums, H, t + B * s, 0.1)
        t += B
groove(0, 3, claps=False)
groove(3, 13)
for i, t in enumerate(np.arange(2.0, 2.95, B / 4)): add(drums, SN, t, 0.1 + 0.03 * i)   # roll into the price
add(drums, K, 13.0, 0.9); kicks.append(13.0)
side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.3 * SR), N - i)
    side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.6 * np.exp(-np.arange(n) / SR * 9))

bass = buf()
def bass_note(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * hz(m) * t) + 0.35 * lp(saw(hz(m), n), 400)
    return x * env_adsr(n, 0.005, 0.1, 0.8, 0.04, d - 0.04)
t = 3.0
while t < 13 - 1e-6:
    r = ROOT[bar_of(t)]
    add(bass, bass_note(r, B / 2), t + B / 2, 0.5); t += B
bass = lp(bass, 900)

# bright marimba-like pluck melody
arp = buf()
def pluck(m):
    n = int(SR * 0.4); t = np.arange(n) / SR
    x = np.sin(2 * np.pi * hz(m) * t) + 0.5 * np.sin(2 * np.pi * hz(m) * 2 * t) * np.exp(-t * 18) + 0.25 * np.sin(2 * np.pi * hz(m) * 4 * t) * np.exp(-t * 30)
    return x * np.exp(-t * 9)
MEL = [0, 2, 1, 3, 2, 4, 3, 1]
for a, b, g in ((0, 3, 0.10), (3, 13, 0.13)):
    t, k = a, 0
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        notes = [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[1] + 24]
        add(arp, pluck(notes[MEL[k % 8]]), t, g)
        t += B / 2; k += 1
arp = reverb(arp, 1.4, 0.28)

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

def pop():
    n = int(SR * 0.12); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (900 + 1400 * np.exp(-t * 40)) * t) * np.exp(-t * 35)

add(fx, impact(0.5), 0.0, 0.45)
add(fx, whoosh(0.5, 1500, 9000), 0.55, 0.22)        # light sweep over car
add(fx, riser(1.0), 2.0, 0.35)
add(fx, impact(0.7), 3.0, 0.55)
add(fx, whoosh(0.35, 1200, 8000), 3.95, 0.35)      # strike-through
for i in range(7): add(fx, tick(3000), 4.74 + i * 0.09, 0.09)   # digits locking
for i, m in enumerate((77, 81, 84, 89)): add(fx, chime(m), 5.45 + i * 0.08, 0.06)   # discount badge
add(fx, impact(0.35), 5.2, 0.3)
add(fx, whoosh(0.6), 6.72, 0.32)                     # band -> previous video
add(fx, pop(), 7.4, 0.35)
add(fx, pop(), 8.65, 0.5); add(fx, chime(84), 8.68, 0.05)        # tap on play
add(fx, whoosh(0.6), 10.22, 0.32); add(fx, impact(0.4), 10.5, 0.35)
for i, m in enumerate((84, 89)): add(fx, chime(m), 10.75 + i * 0.12, 0.06)
for i in range(8): add(fx, tick(3600), 11.25 + i * 0.052, 0.05)   # typing "cartopia"
add(fx, pop(), 11.9, 0.4)
add(fx, whoosh(0.6), 12.72, 0.32); add(fx, impact(0.55), 13.0, 0.5)
for i, m in enumerate((77, 81, 84, 89)): add(fx, chime(m), 13.1 + i * 0.12, 0.06)
fx = reverb(fx, 1.6, 0.2)

out = buf(); n = int(SR * 2.4)
tone = sum(supersaw(hz(m), n) for m in (53, 60, 65, 69, 72)) / 5
add(out, lp(tone * env_adsr(n, 0.02, 0.4, 0.6, 1.0, 1.2), 2400), 13.0, 0.3)
out = reverb(out, 2.4, 0.4)

mix = pad * side * 0.85 + bass * side + arp * side + drums + fx + out
fade = np.ones(N); f0 = int(14.2 * SR); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.3
mix *= fade
mix = hp(mix, 30)
mix = np.tanh(mix * 1.3) / np.tanh(1.3)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 9)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
