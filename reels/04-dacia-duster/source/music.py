# Original score for reel #04 (Dacia Duster), synthesised from scratch (no samples).
# 120 BPM, E minor (Em - C - G - D), driving "adventure" groove, 20 s. Sections follow reel.html:
#   0.0-3.5   teaser: tom + hit on every cut (one per beat), riser
#   3.5-4.0   "KARŞINIZDA": reverse swell, near silence
#   4.0-13.0  drop: four-on-the-floor, pulse bass, pluck arp, pad; whoosh on every wipe
#   12.0      gift: sparkle chimes
#   13.0-14.0 suspense: filter closes, snare roll, a flap clack for each "?"
#   14.0-16.0 split-flap reveal: clatter of flaps (same schedule as reel.html), clunk per landed digit,
#             big hit + chord stab when the last digit lands (14.78)
#   16.0-18.0 sahibinden: lighter groove + pops
#   18.0-20.0 end card: hit, sustained chord, fade
# usage: python3 music.py out.wav
import sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 44100
BPM = 120
B = 60 / BPM            # 0.5 s
BAR = 4 * B             # 2.0 s
DUR = 20.0
N = int(SR * DUR)
rng = np.random.default_rng(404)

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

# Em  C  G  D   (one chord per bar)
PROG = [[52, 55, 59, 64], [48, 52, 55, 60], [43, 47, 50, 55], [50, 54, 57, 62]]
ROOT = [28, 24, 31, 26]
def bar_of(t): return int((t + 1e-6) // BAR) % 4

# ---------- pad ----------
pad = buf()
for bar in range(10):
    t0 = bar * BAR; ch = PROG[bar % 4]
    n = int(SR * (BAR + 1.2))
    tone = sum(supersaw(hz(m), n, 0.008) for m in ch) + 0.5 * supersaw(hz(ch[0] - 12), n, 0.004)
    add(pad, tone * env(n, 0.25, 0.6, 0.85, 1.0, BAR), t0, 0.15)
pad = sweep_lp(pad, [0, 3.4, 3.5, 4.0, 12.9, 13.0, 13.9, 14.0, 16, 18, 20],
                    [380, 1200, 500, 2600, 3800, 450, 900, 4200, 2600, 3000, 800])
pad = reverb(pad, 2.6, 0.38)

# ---------- drums ----------
def kick():
    n = int(SR * 0.42); t = np.arange(n) / SR
    f = 48 + 150 * np.exp(-t * 38)
    k = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8)
    k[:150] += rng.standard_normal(150) * np.linspace(.5, 0, 150)
    return np.tanh(k * 2.2)

def clap():
    n = int(SR * 0.35); t = np.arange(n) / SR
    nz = bp(rng.standard_normal(n), 900, 6000)
    e = np.exp(-t * 18)
    for o in (0.0, 0.011, 0.022): e += np.where((t >= o) & (t < o + 0.008), 1.0, 0) * 0.6
    return reverb(nz * e, 0.9, 0.3, 6000, 5)

def snare():
    n = int(SR * 0.3); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.5 + bp(rng.standard_normal(n), 1500, 9000) * np.exp(-t * 16)

def hat(open_=False):
    n = int(SR * (0.22 if open_ else 0.04)); t = np.arange(n) / SR
    return hp(rng.standard_normal(n), 8500) * np.exp(-t * (14 if open_ else 90))

def tom(f0=90, d=0.6):
    n = int(SR * d); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(f0 + f0 * 0.8 * np.exp(-t * 20)) / SR) * np.exp(-t * 6)
    skin = bp(rng.standard_normal(n), 200, 2500) * np.exp(-t * 30) * 0.4
    return np.tanh((body + skin) * 1.6)

drums = buf(); kicks = []
K, C, SN, H, HO = kick(), clap(), snare(), hat(), hat(True)
def groove(a, b, light=False):
    t = a
    while t < b - 1e-6:
        bb = round((t - a) / B) % 4
        if not light or bb in (0, 2):
            add(drums, K, t, 0.95 if not light else 0.6); kicks.append(t)
        if bb in (1, 3): add(drums, C, t, 0.5 if not light else 0.32)
        add(drums, HO if not light else H, t + B / 2, 0.09 if not light else 0.12)
        for s in (B / 4, 3 * B / 4): add(drums, H, t + s, 0.05)
        t += B
groove(4.0, 13.0)
groove(14.0, 16.0)
groove(16.0, 18.0, light=True)
add(drums, K, 18.0, 0.9); kicks.append(18.0)
# teaser: a tom under every cut, alternating pitch, doubled on the last two
for i in range(7):
    add(drums, tom(70 if i % 2 == 0 else 95), i * B, 0.55)
add(drums, tom(120, 0.4), 2.75, 0.4); add(drums, tom(140, 0.4), 3.25, 0.45)
# suspense: snare roll building 13.0 -> 13.92
t = 13.0; k = 0
while t < 13.92:
    add(drums, SN, t, 0.05 + 0.2 * (t - 13.0)); step = B / 4 if t < 13.5 else B / 8; t += step; k += 1

side = np.ones(N)
for t in kicks:
    i = int(t * SR); n = min(int(0.3 * SR), N - i)
    if n > 0: side[i:i + n] = np.minimum(side[i:i + n], 1 - 0.55 * np.exp(-np.arange(n) / SR * 10))

# ---------- pulse bass (8ths, octave jump on the off-beats) ----------
bass = buf()
def pluckbass(m, d=0.22):
    n = int(SR * d); t = np.arange(n) / SR
    x = 0.6 * saw(hz(m), n) + 0.4 * sq(hz(m), n) * 0.6 + np.sin(2 * np.pi * hz(m) * t)
    return lp(x, 900) * env(n, 0.003, 0.08, 0.6, 0.05, d - 0.05)
for a, b in ((4.0, 13.0), (14.0, 16.0)):
    t = a; k = 0
    while t < b - 1e-6:
        r = ROOT[bar_of(t)]
        add(bass, pluckbass(r + (12 if k % 2 else 0)), t, 0.5)
        t += B / 2; k += 1
# teaser drone + sub
n = int(SR * 3.6); tt = np.arange(n) / SR
add(bass, (np.sin(2 * np.pi * hz(28) * tt) + 0.3 * lp(saw(hz(40), n), 300)) * env(n, 1.2, 0.1, 1, 0.3, 3.3), 0, 0.4)
add(bass, pluckbass(ROOT[0], 1.6), 18.0, 0.5)
bass = lp(bass, 1200)

# ---------- pluck arp (16ths) ----------
arp = buf()
def pluck(m, d=0.3):
    n = int(SR * d); t = np.arange(n) / SR
    x = saw(hz(m), n, 0.003) + saw(hz(m), n, -0.003)
    return lp(x, 3500) * np.exp(-t * 14)
for a, b, g in ((4.0, 13.0, 0.06), (14.0, 18.0, 0.065)):
    t = a; k = 0
    while t < b - 1e-6:
        ch = PROG[bar_of(t)]
        pat = [ch[0] + 12, ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12]
        add(arp, pluck(pat[k % 8]), t, g * (1.0 if k % 4 == 0 else 0.7))
        t += B / 4; k += 1
arp = reverb(arp, 1.8, 0.3)

# ---------- lead hook (bars 3-6) ----------
lead = buf()
def lead_note(m, d):
    n = int(SR * d); t = np.arange(n) / SR
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.5 * t) * np.clip(t / 0.2, 0, 1)
    ph = np.cumsum(hz(m) * vib) / SR
    x = (2 * (ph % 1) - 1) * 0.6 + np.sign(np.sin(2 * np.pi * ph)) * 0.25
    return lp(x, 2600) * env(n, 0.01, 0.15, 0.7, 0.12, d - 0.12)
HOOK = [(0, 76, 1), (1, 79, .5), (1.5, 78, .5), (2, 76, 1), (3, 71, 1),
        (4, 72, 1.5), (5.5, 74, .5), (6, 76, 1), (7, 79, 1)]
for t0 in (4.0, 8.0):
    for bt, m, d in HOOK: add(lead, lead_note(m, d * B), t0 + bt * B, 0.07)
lead = reverb(lead, 2.0, 0.35)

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

def flap(bright=1.0):
    # one split-flap card falling: plastic click + tiny body knock
    n = int(SR * 0.03); t = np.arange(n) / SR
    clk = bp(rng.standard_normal(n), 2200, 7500) * np.exp(-t * 260)
    knock = np.sin(2 * np.pi * 420 * t) * np.exp(-t * 160) * 0.5
    return (clk * bright + knock)

# teaser cuts
for i in range(7):
    t = i * B
    add(fx, hit(0.4 + 0.05 * i, 0.6), t, 0.32)
    add(fx, whoosh(0.25, 1500, 9000), t - 0.12, 0.22)
add(fx, riser(2.0), 1.6, 0.4)
n = int(SR * 0.5); add(fx, hp(rng.standard_normal(n), 3500) * (np.arange(n) / n) ** 3, 3.5, 0.35)   # reverse swell
# drop
add(fx, hit(1.0, 2.2), 4.0, 0.9); stab(4.0, PROG[0], 1.4, 0.26)
for t in (5.5, 7.0, 8.0, 9.0, 10.0, 11.0, 12.0, 13.0):
    add(fx, whoosh(0.32, 900, 8000), t - 0.14, 0.2)
for i in range(6): add(fx, flap(0.8), 5.65 + i * 0.11, 0.05)          # stat counters
for i, m in enumerate((83, 88, 91, 95)): add(fx, chime(m), 12.2 + i * 0.07, 0.05)   # gift sparkle
# ---- split-flap, identical schedule to reel.html ----
DIG = [1, 0, 5, 5, 0, 0, 0]; PER = 0.07
for i, d in enumerate(DIG):
    add(fx, flap(1.0), 13.2 + i * 0.08, 0.16)                          # "?" appears
    s = 14.0 + i * 0.03; L = 14.12 + i * 0.11; tt = s
    while tt < L - PER * 0.5:
        add(fx, flap(0.7 + 0.6 * rng.random()), tt, 0.1); tt += PER
    n = int(SR * 0.35); tl = np.arange(n) / SR
    cl_ = np.sin(2 * np.pi * (110 + 90 * np.exp(-tl * 40)) * tl) * np.exp(-tl * 18) + \
          np.sin(2 * np.pi * hz(76 + [0, 2, 3, 5, 7, 10, 12][i]) * tl) * np.exp(-tl * 14) * 0.5
    add(fx, cl_, L, 0.22)
    add(fx, flap(1.3), L, 0.2)
add(fx, riser(1.0), 13.0, 0.35)
add(fx, hit(0.6, 1.0), 14.0, 0.45)
LAST = 14.8                                                            # last card lands (14.78)
add(fx, hit(1.0, 2.2), LAST, 0.95); stab(LAST, PROG[0], 1.6, 0.3)
for i, m in enumerate((76, 79, 83, 88)): add(fx, chime(m), LAST + 0.18 + i * 0.08, 0.06)
add(fx, whoosh(0.5), 15.75, 0.28); add(fx, hit(0.45, 1.0), 16.0, 0.32)
for t, m in ((16.25, 83), (16.75, 88), (17.4, 91)): add(fx, chime(m, 0.9), t, 0.05)   # sahibinden pops
for i in range(8): add(fx, flap(0.6), 16.75 + i * 0.05, 0.05)                         # typing "cartopia"
add(fx, whoosh(0.5), 17.75, 0.28); add(fx, hit(0.55, 1.5), 18.0, 0.45)
fx = reverb(fx, 1.8, 0.2)

# ---------- outro chord ----------
out = buf(); n = int(SR * 2.0)
tone = sum(supersaw(hz(m), n) for m in (40, 52, 59, 64, 67, 71)) / 6
add(out, lp(tone * env(n, 0.05, 0.4, 0.6, 1.0, 1.0), 2000), 18.0, 0.3)
out = reverb(out, 2.5, 0.45)

# ---------- mix ----------
mix = pad * side * 0.85 + bass * side + arp * side + lead * side + drums + fx + out
gap = np.ones(N)
for a, b, lvl in ((3.42, 3.5, 0.15), (13.9, 14.0, 0.05)):
    i0, i1 = int(a * SR), int(b * SR); gap[i0:i1] = np.linspace(1, lvl, i1 - i0)
i0, i1 = int(3.5 * SR), int(4.0 * SR); gap[i0:i1] = 0.15 + 0.85 * np.linspace(0, 1, i1 - i0) ** 3
mix *= gap
f0 = int(19.0 * SR); fade = np.ones(N); fade[f0:] = np.linspace(1, 0, N - f0) ** 1.5
mix *= fade
mix = hp(mix, 25)
mix = np.tanh(mix * 1.35) / np.tanh(1.35)
mix /= np.max(np.abs(mix)) / 0.89
st = np.stack([mix, np.roll(mix, 11)], 1)
wavfile.write(sys.argv[1] if len(sys.argv) > 1 else 'music.wav', SR, (st * 32767).astype(np.int16))
print('ok', DUR, 's')
