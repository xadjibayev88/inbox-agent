"""Seul neon reel · score + neon foley -> bed.wav (48 kHz stereo). Instruments and neon foley from the Lemo-Opuscar «Neon Tubes» demo (MIT).
Run with the library venv: LIB=/root/lemo-opuscar; $LIB/.venv/bin/python audio.py events.json"""
import os, sys, json, math
sys.path.insert(0, '/root/lemo-opuscar')
import numpy as np, soundfile as sf
from core.audio.sfx import SR, lp, hp, bp, noise, norm, t_, env_exp, click, thump, whoosh
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(31)
EVF = json.load(open(sys.argv[1])); DUR = float(EVF['dur']); N = int(round(DUR * SR)); EV = EVF['ev']
mus = np.zeros((N + SR * 2, 2)); fx = np.zeros((N + SR * 2, 2))
def hsh(n): n = math.sin(n * 127.1 + 311.7) * 43758.5453; return n - math.floor(n)
def mtof(m): return 440.0 * 2 ** ((m - 69) / 12)
NOTE = {'C': 0, 'C#': 1, 'Db': 1, 'D': 2, 'Eb': 3, 'E': 4, 'F': 5, 'F#': 6, 'G': 7, 'Ab': 8, 'A': 9, 'Bb': 10, 'B': 11}
def nm(s): return 12 * (int(s[-1]) + 1) + NOTE[s[:-1]]

mus = np.zeros((N + SR * 2, 2)); fx = np.zeros((N + SR * 2, 2))
def put(buf, x, at, g=1.0, pan=0.0):
    s = int(round(at * SR))
    if s >= len(buf): return
    if s < 0: x = x[-s:]; s = 0
    e = min(len(buf), s + len(x)); a = (pan + 1) * np.pi / 4
    if x.ndim == 1: buf[s:e, 0] += x[:e - s] * g * np.cos(a) * 1.414; buf[s:e, 1] += x[:e - s] * g * np.sin(a) * 1.414
    else: buf[s:e] += x[:e - s] * g
def addm(buf, x, at, g=1.0):
    s = int(round(at * SR)); e = min(len(buf), s + len(x))
    if s < len(buf) and e > s: buf[s:e] += x[:e - s] * g

# ------------------------------------------------------------------ synth voices
def adsr(d, a=0.005, dc=0.1, s=0.7, r=0.1):
    n = int(d * SR); nr = int(r * SR); e = np.ones(n + nr)
    na = max(1, int(a * SR)); nd = max(1, int(dc * SR))
    e[:na] = np.linspace(0, 1, na); e[na:na + nd] = np.linspace(1, s, len(e[na:na + nd])); e[na + nd:n] = s
    e[n:] = s * np.exp(-np.arange(nr) / (r * SR / 5)) if nr else 0
    return e
def fit(e, n): return np.pad(e, (0, max(0, n - len(e))))[:n]
def saw(f, n, ph=0.0): return 2 * ((np.arange(n) * f / SR + ph) % 1) - 1
def kick(v=1.0):
    d = 0.42; tt = t_(d); f = 62 + 95 * np.exp(-tt / 0.035)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env_exp(d, 0.16) + hp(noise(d), 2000) * env_exp(d, 0.003) * 0.4
    return np.tanh(x * 1.6) * v
def clap(v=1.0):
    d = 0.35; x = np.zeros(int(d * SR)); nz = bp(noise(d), 900, 3200)
    for k, o in enumerate([0, 0.011, 0.022]): s = int(o * SR); x[s:] += nz[s:] * env_exp(d - o, 0.006)[:len(x) - s] * (0.8 if k < 2 else 1)
    return norm(x + nz * env_exp(d, 0.09) * 0.45) * v
def snare(v=1.0):
    d = 0.25; tt = t_(d); x = bp(noise(d), 1500, 7000) * env_exp(d, 0.06) + np.sin(2 * np.pi * 190 * tt) * env_exp(d, 0.04) * 0.6
    return norm(x) * v
def hat(v=1.0, open_=False):
    d = 0.35 if open_ else 0.06; return hp(noise(d), 7000) * env_exp(d, 0.11 if open_ else 0.014) * v
def cymbal(v=1.0):
    d = 2.5; return hp(noise(d), 4500) * env_exp(d, 0.7) * v
def bass_note(m, d, v=1.0, cut=500):
    f = mtof(m); n = int((d + 0.05) * SR)
    x = saw(f, n) * 0.6 + np.sign(np.sin(2 * np.pi * f * np.arange(n) / SR)) * 0.2; tt = np.arange(n) / SR
    return (lp(x, cut, 2) * 0.7 + lp(x, cut * 3, 2) * 0.3 * np.exp(-tt / 0.05)) * fit(adsr(d, 0.004, 0.08, 0.8, 0.05), n) * v
def epiano(m, d, v=1.0):
    f = mtof(m); n = int((d + 0.6) * SR); tt = np.arange(n) / SR
    idx = 1.6 * np.exp(-tt / 0.25) + 0.3
    x = np.sin(2 * np.pi * f * tt + idx * np.sin(2 * np.pi * f * tt)) * np.exp(-tt / 1.4) + 0.18 * np.sin(2 * np.pi * f * 14 * tt) * np.exp(-tt / 0.03)
    rel = np.ones(n); k = int(d * SR); rel[k:] = np.exp(-np.arange(n - k) / (0.12 * SR))
    return x * rel * v
def pad(ms, d, v=1.0, cut=1800, a=0.6):
    n = int((d + 1.0) * SR); out = np.zeros(n)
    for m in ms:
        f = mtof(m)
        for det in (-0.12, 0.0, 0.11): out += saw(f * 2 ** (det / 12), n, rng.random())
    return lp(lp(out, cut, 2), cut * 1.4, 2) * fit(adsr(d, a, 0.3, 0.85, 1.0), n) * v / len(ms)
def lead(m, d, v=1.0, glide_from=None):
    n = int((d + 0.25) * SR); tt = np.arange(n) / SR
    f = mtof(m) * (1 + 0.006 * np.sin(2 * np.pi * 5.5 * tt) * np.minimum(1, tt / 0.3))
    if glide_from is not None: f = f * (1 + (mtof(glide_from) / mtof(m) - 1) * np.exp(-tt / 0.04))
    ph = np.cumsum(f) / SR; x = (np.where((ph % 1) < 0.42, 1.0, -1.0) * 0.5 + (2 * (ph % 1) - 1) * 0.5)
    return lp(x, 3200, 2) * fit(adsr(d, 0.01, 0.15, 0.7, 0.15), n) * v
def pluck(m, v=1.0, d=0.5):
    f = mtof(m); n = int((d + 0.3) * SR); tt = np.arange(n) / SR; x = saw(f, n) + saw(f * 1.005, n, 0.3)
    return (lp(x, 1200, 2) * 0.5 + hp(x, 1200) * np.exp(-tt / 0.06) * 0.6) * np.exp(-tt / 0.28) * v
def bell(m, v=1.0, d=1.5):
    f = mtof(m); tt = t_(d)
    return sum(a * np.sin(2 * np.pi * f * r * tt + rng.random() * 6) * np.exp(-tt / tau) for r, a, tau in [(1, 1, 0.9), (2.76, 0.45, 0.35), (5.4, 0.25, 0.15), (8.93, 0.12, 0.07)]) * v
def stereo_delay(x, t_l=0.375, t_r=0.5, fb=0.35, mix=0.35):
    out = np.stack([x, x], 1).astype(np.float64)
    for ch, dt in ((0, t_l), (1, t_r)):
        k = int(dt * SR); y = out[:, ch].copy()
        for i in range(1, 5):
            if k * i >= len(y): break
            y[k * i:] += x[:len(y) - k * i] * mix * fb ** (i - 1)
        out[:, ch] = y
    return out

def strike_env(sd, d=1.4):
    tt = t_(d); j = hsh(sd) * 0.03
    e = np.where(tt < 0.05 + j, 1.0, np.where(tt < 0.12 + j, 0.0, np.where(tt < 0.17 + j, 0.7, np.where(tt < 0.23 + j, 0.08, np.minimum(1, 0.6 + (tt - 0.23 - j) * 5)))))
    k = int(0.0015 * SR); return np.convolve(e, np.ones(k) / k, 'same')
def buzz(d, f0=100.0, rasp=0.5):
    tt = t_(d)
    x = sum((0.7 / k ** 0.8) * np.sin(2 * np.pi * f0 * k * tt + k * 1.3) for k in range(1, 16))
    x = x * 0.6 + np.tanh((2 * ((tt * f0) % 1) - 1) * 3) * rasp * 0.4
    return norm(x + hp(noise(d), 3000) * (rng.random(len(tt)) > 0.985) * 3) * 0.6
def neon_strike(sd, gas='neon', d=1.2):
    e = strike_env(sd, d); tt = t_(d)
    loud = np.where(tt < 0.3, 1.0, 0.12 + 0.88 * np.exp(-(tt - 0.3) / 0.1))
    x = hp(buzz(d, 100, 0.6 if gas == 'neon' else 0.35), 90) * e * loud * 0.8
    for i in np.nonzero((e[1:] > 0.5) & (e[:-1] <= 0.5))[0]:
        c = click(0.75 + 0.2 * hsh(sd + i), 1.0) * 0.3; x[i:i + len(c)] += c[:len(x) - i]
    cl = lp(noise(0.07), 900) * env_exp(0.07, 0.012) * 0.5; x[:len(cl)] += cl
    x[-int(0.2 * SR):] *= np.linspace(1, 0, int(0.2 * SR))
    return x
def relay(v=1.0, pitch=1.0):
    d = 0.08; tt = t_(d)
    return norm(fit(click(0.55 * pitch, 1.0), len(tt)) * 0.8 + np.sin(2 * np.pi * 3100 * pitch * tt) * env_exp(d, 0.01) * 0.25) * v
def sizzle(d, dens=0.03):
    tt = t_(d); m = np.convolve((rng.random(len(tt)) < dens).astype(float), np.ones(40) / 4, 'same')
    return norm(hp(noise(d), 2500) * m + bp(buzz(d, 100, 0.8), 200, 3000) * 0.25)
def glass_ting(m, v=1.0, d=1.2):
    f = mtof(m); tt = t_(d)
    return sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / tau) for r, a, tau in [(1, 1, 0.5), (2.32, 0.5, 0.25), (4.25, 0.3, 0.12), (6.63, 0.15, 0.06)]) * v
def rain_bed(d): return bp(noise(d), 900, 9000) * 0.5 + lp(noise(d), 600) * 0.25 + hp(noise(d), 6000) * 0.25
def drip(v=1.0):
    d = 0.12; tt = t_(d); f = 1800 + 1400 * rng.random()
    return np.sin(2 * np.pi * f * (1 - 0.3 * tt / d) * tt) * env_exp(d, 0.015) * v
nm_ = lambda *a: [nm(x) for x in a]
CH = {'F': (nm('F2'), nm_('A3', 'C4', 'E4', 'G4')), 'Bb': (nm('Bb1'), nm_('A3', 'D4', 'F4', 'C5')), 'C': (nm('C2'), nm_('Bb3', 'D4', 'E4', 'G4')),
      'Am': (nm('A1'), nm_('G3', 'C4', 'E4', 'B4')), 'Dm': (nm('D2'), nm_('F3', 'A3', 'C4', 'E4'))}
BEAT = 0.5; BAR = 2.0; PROG = ['Bb', 'C', 'Am', 'Dm']
GROOVE = 8.8; WIDE = 34.4; GO = 38.6
for b in range(int(DUR // BAR) + 1):
    t0 = b * BAR
    ch = 'F' if t0 >= GO - 0.01 else PROG[b % 4]
    root, up = CH[ch]
    addm(mus, np.stack([pad(up, BAR, 0.5 if t0 < GROOVE else 0.35)] * 2, 1), t0, 0.5)
    if t0 >= GROOVE - 1.5:
        for k in range(4):
            tb = t0 + k * BEAT
            if tb < GROOVE - 0.01: continue
            put(mus, kick(0.75), tb)
            if k in (1, 3): put(mus, clap(0.5), tb, 1.0, 0.05)
            for j in range(2): put(mus, hat(0.28 if j else 0.18), tb + j * BEAT / 2, 1.0, 0.35)
            addm(mus, np.stack([bass_note(root + (12 if k == 2 else 0), 0.42, 0.8, 560)] * 2, 1), tb, 0.6)
        for k, iv in enumerate([0, 2, 1, 3]):
            if t0 + k * BEAT >= GROOVE: put(mus, epiano(up[iv], 0.4, 0.35), t0 + k * BEAT + 0.25, 1.0, -0.2)
# every Hangul sign strikes on its own pluck, one step up an F pentatonic line; the answers ring a bell
LINE = nm_('F4', 'G4', 'A4', 'C5', 'D5', 'F5', 'G5', 'A5'); li = 0
for e in EV:
    if e['type'] != 'strike': continue
    c = e['circ']
    if c.endswith('.ko'): put(mus, np.stack([pluck(LINE[li % 8], 0.8)] * 2, 1), e['t'], 0.5); li += 1
    if c.startswith('s') and c.endswith('.en'): put(mus, bell(LINE[(li + 2) % 8] + 12, 0.5, 1.2), e['t'], 0.35, 0.2)
# the wide: a riser into it, crash and the full chord on GO TOPIC
put(fx, whoosh(1.2) if callable(whoosh) else noise(1.2) * 0, WIDE - 0.4, 0.25)
put(mus, cymbal(0.5), GO, 1.0, -0.2)
addm(mus, np.stack([pad(nm_('F3', 'A3', 'C4', 'G4', 'E5'), 2.6, 0.7, 2400, 0.05)] * 2, 1), GO, 0.6)
put(mus, bell(nm('C6'), 0.6, 2.0), GO, 0.4)
# neon foley
for e in EV:
    if e['type'] == 'strike':
        sd = len(e['circ']) * 3.1 + e['t']; g = 0.32 if e['circ'].endswith(('.ko', 'go.en')) else 0.2
        put(fx, neon_strike(sd, e.get('gas') or 'neon'), e['t'], g, 0.0); put(fx, thump(0.5, 60), e['t'], 0.2 * g)
    if e['type'] == 'move': put(fx, whoosh(0.5), e['t'], 0.18, 0.0)
rb = rain_bed(DUR + 1); put(fx, np.stack([rb * 0.1, np.roll(rb, 1931) * 0.1], 1), 0, 0.12)
for k in range(60): put(fx, drip(1.0), rng.random() * DUR, 0.02 * (0.4 + rng.random()), rng.uniform(-0.8, 0.8))
ht = np.arange(N) / SR
hum = hp(lp(buzz(DUR + 0.1, 100, 0.25)[:N], 900), 90) * np.interp(ht, [0, 0.4, 9, 20, DUR], [0.2, 0.6, 0.8, 1.0, 0.8]) * 0.008
fx[:N, 0] += hum; fx[:N, 1] += np.roll(hum, 211)
music = mus[:N] * 0.25
for c in range(2): music[:, c] = hp(music[:, c], 48, 3)
fxl = np.sqrt(np.convolve(np.mean(fx[:N] ** 2, 1), np.ones(2400) / 2400, 'same'))
mix = music * 1.6 / (1 + 6 * fxl)[:, None] + fx[:N]
fo = int(0.8 * SR); mix[N - fo:N] *= np.linspace(1, 0, fo)[:, None] ** 1.5
mix /= max(1e-9, np.abs(mix).max()) / 0.7
sf.write(os.path.join(HERE, 'bed.wav'), mix.astype(np.float32), SR, subtype='PCM_24')
print('bed.wav', round(N / SR, 2), 's')
