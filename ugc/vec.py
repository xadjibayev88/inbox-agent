"""Preppy (GoPrep maskoti) ekrandan olingan xira tasvirdan kadrma-kadr tiniq shaklga qaytariladi; mimika va olov asl videodan."""
from __future__ import annotations

import os
import subprocess
from multiprocessing import Pool

import cv2
import numpy as np

cv2.setNumThreads(1)   # fork + OpenCV oqimlari qotib qolmasin; parallellik — jarayonlar bilan
S, CW, CH, REF = 3, 212, 190, 150.0   # kattalashtirish, manba oynasi, maskotning me'yoriy eni (px)
Z = S / 5                              # o'lchamlar S=5 da tanlangan, shunga nisbatan


KERN = np.ones((max(3, round(9 * Z) | 1),) * 2, np.uint8)
KERN2 = np.ones((max(3, round(13 * Z) | 1),) * 2, np.uint8)


def ss(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def read(src: str, s: float, e: float, w: int, h: int) -> np.ndarray:
    p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{s:.4f}", "-t", f"{e - s:.4f}", "-i", src, "-vf", f"fps=30,scale={w}:{h}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, h, w, 3)


def detect(f):
    """To'q sariq kapsula: (markaz x, pastki chegara, eni) yoki None."""
    H, W = f.shape[:2]
    g = cv2.GaussianBlur(f, (0, 0), max(1.0, W / 184)).astype(np.float32)
    R, B = g[..., 0], g[..., 2]
    m = ((R - B > 45) & (R > 75)).astype(np.uint8)
    m[:int(H * .06)] = 0
    m[int(H * .86):] = 0
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, l, st, _ = cv2.connectedComponentsWithStats(m)
    best = None
    for i in range(1, n):
        x, y, w, h, a = st[i]
        if w < .08 * max(W, H * .56) or w > .75 * W or h < .22 * w or h > 1.35 * w:
            continue
        if a > .82 * w * h:   # ichi to'la dog' — halqa emas
            continue
        if best is None or a > st[best][4]:
            best = i
    if best is None:
        return None
    ys, xs = np.where(l == best)
    bot = np.percentile(ys, 99.5)
    low = ys > bot - st[best][2] * .22
    x0, x1 = np.percentile(xs[low], .5), np.percentile(xs[low], 99.5)
    return (x0 + x1) / 2, bot, x1 - x0


def track(F):
    d = [detect(f) for f in F]
    ok = [i for i, x in enumerate(d) if x]
    if len(ok) < .6 * len(F):
        return None
    a = np.array([d[i] for i in ok], float)
    t = np.arange(len(F))
    o = np.stack([np.interp(t, ok, a[:, k]) for k in range(3)], 1)

    def med(x, k):
        p = np.pad(x, k // 2, "edge")
        return np.array([np.median(p[i:i + k]) for i in range(len(x))])

    def gs(x, s):
        r = int(3 * s)
        k = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2)
        return np.convolve(np.pad(x, r, "edge"), k / k.sum(), "valid")
    return np.stack([gs(med(o[:, 0], 5), 4), gs(med(o[:, 1], 5), 4), gs(med(o[:, 2], 31), 20)], 1)


def restore(fs, ts):
    """3 qo'shni kadr → tiniq RGBA (636×570) yoki None. Muar shovqini o'rtacha bilan yo'qoladi."""
    u = 0
    for f, (cx, bot, w), q in zip(fs, ts, (.25, .5, .25)):
        k = REF / w
        sw, sh = CW / k, CH / k
        x0, y0 = cx - sw / 2, bot - sh * .80
        M = np.float32([[S * k, 0, -x0 * S * k], [0, S * k, -y0 * S * k]])
        b = cv2.GaussianBlur(f.astype(np.float32), (0, 0), .85)
        u = u + q * cv2.warpAffine(b, M, (CW * S, CH * S), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    v = cv2.GaussianBlur(u, (0, 0), 4.2 * Z)
    R, G, B = v[..., 0], v[..., 1], v[..., 2]
    wh = np.percentile(B[::8, ::8], 75)
    hard = (B < wh * .60).astype(np.uint8)
    cs, _ = cv2.findContours(cv2.morphologyEx(hard, cv2.MORPH_CLOSE, KERN), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    cs = [c for c in cs if cv2.contourArea(c) > 40000 * Z * Z]
    if not cs:
        return None
    fill = np.zeros(B.shape, np.uint8)
    cv2.drawContours(fill, [max(cs, key=cv2.contourArea)], -1, 255, -1)
    inn = ((fill > 0) & (hard == 0)).astype(np.uint8)
    n, l, st, _ = cv2.connectedComponentsWithStats(inn)
    if n < 2:
        return None
    q = (l == 1 + st[1:, 4].argmax()).astype(np.uint8)
    cs2, _ = cv2.findContours(q, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    face = np.zeros_like(q)
    cv2.drawContours(face, [max(cs2, key=cv2.contourArea)], -1, 1, -1)
    fa = ss(cv2.GaussianBlur(face.astype(np.float32), (0, 0), 10 * Z), .42, .58)
    lum = .3 * R + .6 * G + .1 * B
    ink = ss(wh * .47 - lum, -9, 9) * cv2.erode(face, KERN2)
    ys, xs = np.where(face > 0)
    top = ys.min()
    yy = np.arange(B.shape[0])[:, None]
    above = (fill > 0) & (yy < top - 34 * Z)
    rat = u[..., 1] / (u[..., 0] + 1)
    if above.sum() > 2500 * Z * Z and np.median(rat[above]) > .56:   # tinglash shu'lasi olov emas — kontur yuz shaklidan tiklanadi
        th = int(np.clip(np.where(fill > 0)[0].max() - ys.max(), 14 * Z, 30 * Z))
        fill = cv2.dilate(face, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * th + 1, 2 * th + 1))) * 255
    hot = float((fill[max(0, top - int(75 * Z))] > 0).sum() > 170 * Z)
    f32 = fill.astype(np.float32) / 255
    soft, fine = ss(cv2.GaussianBlur(f32, (0, 0), 9 * Z), .42, .58), ss(cv2.GaussianBlur(f32, (0, 0), 2.6 * Z), .30, .70)
    mix = ss(top + 40 * Z - yy, -22 * Z, 22 * Z) * hot
    alpha = soft * (1 - mix) + fine * mix
    core = cv2.erode((fill > 0).astype(np.uint8) & (1 - face), KERN).astype(np.float32)
    gr = (cv2.GaussianBlur(u[..., 1] * core, (0, 0), 7 * Z) + .5) / (cv2.GaussianBlur(u[..., 0] * core, (0, 0), 7 * Z) + 1)
    img = np.empty(u.shape, np.float32)
    img[:] = np.array([240, 120, 40]) * (1 - hot) + np.array([238, 64, 52]) * hot
    fl = ss(top + 4 * Z - yy, -10 * Z, 10 * Z) * np.ones(B.shape, np.float32) * hot
    a1, a2 = ss(gr, .36, .43)[..., None], ss(gr, .52, .60)[..., None]
    flame = np.array([236, 58, 44]) * (1 - a1) + np.array([255, 128, 32]) * a1
    flame = flame * (1 - a2) + np.array([255, 208, 64]) * a2
    img = img * (1 - fl[..., None]) + flame * fl[..., None]
    h = (yy - top) / (ys.max() - top + 1)
    cream = np.broadcast_to(np.array([255, 250, 240]) * (1 - np.clip(h, 0, 1)[..., None] * .10), img.shape)
    img = img * (1 - fa[..., None]) + cream * fa[..., None]
    img = img * (1 - ink[..., None]) + np.array([22, 16, 24]) * ink[..., None]
    return np.dstack([img[..., ::-1], alpha * 255]).clip(0, 255).astype(np.uint8)


def health(a):
    """(yuz ulushi, ko'z-og'iz soni) — buzilgan kadrni topish uchun; Preppy'da yuz ≈ 0.45–0.85, bo'laklar ≥ 3."""
    a = cv2.resize(a, (265, 238), interpolation=cv2.INTER_AREA)
    al = a[..., 3] > 128
    b = a[..., :3].astype(int)
    n, _, st, _ = cv2.connectedComponentsWithStats((al & (b.max(2) < 80)).astype(np.uint8))
    return float((al & (b.min(2) > 190)).sum()) / max(1, al.sum()), int((st[1:, 4] > 7).sum())


def good(h) -> bool:
    return .38 < h[0] < .92 and 2 <= h[1] <= 5


def _one(a):
    fs, ts, out = a
    r = restore(fs, ts)
    if r is None:
        return None
    cv2.imwrite(out, r, [cv2.IMWRITE_WEBP_QUALITY, 92])
    return health(r)


def clip(src: str, s: float, e: float, size: tuple[int, int], out: str) -> dict | None:
    """[s, e] bo'lagini out/<kadr>.webp ga chiqaradi. Maskot yo'q bo'lsa None; bo'lsa {track, frames}."""
    os.makedirs(out, exist_ok=True)
    f0 = round(s * 30)
    F = read(src, f0 / 30, e, *size)
    if len(F) < 4:
        return None
    T = track(F)
    if T is None:
        return None
    if np.median(T[:, 2]) < 60:      # maskot juda mayda — mimika o'qilmaydi
        return None
    n = len(F)
    ix = lambda i: min(max(i, 0), n - 1)   # noqa: E731
    probe = [health(r) if (r := restore([F[ix(i + d)] for d in (-1, 0, 1)], [T[ix(i + d)] for d in (-1, 0, 1)])) is not None else (0, 0)
             for i in np.linspace(0, n - 1, min(n, 7)).astype(int)]
    if sum(map(good, probe)) < .6 * len(probe):
        return None
    with Pool(os.cpu_count() or 4) as p:
        H = p.map(_one, [([F[ix(i + d)] for d in (-1, 0, 1)], [T[ix(i + d)] for d in (-1, 0, 1)], f"{out}/{f0 + i:05d}.webp") for i in range(n)], chunksize=8)
    # buzilgan yoki ko'zi yo'qolgan kadr eng yaqin sog'lom kadr bilan almashtiriladi
    face = np.array([h[0] if h else 0 for h in H])
    ok = [i for i, h in enumerate(H) if h and good(h) and abs(h[0] - np.median(face[max(0, i - 12):i + 13])) < .10 * h[0]]
    if len(ok) < .5 * n:
        return None
    for i in set(range(n)) - set(ok):
        j = min(ok, key=lambda x: abs(x - i))
        with open(f"{out}/{f0 + j:05d}.webp", "rb") as a:
            b = a.read()
        with open(f"{out}/{f0 + i:05d}.webp", "wb") as w:
            w.write(b)
    return {"f0": f0, "n": n, "fixed": n - len(ok), "track": T}
