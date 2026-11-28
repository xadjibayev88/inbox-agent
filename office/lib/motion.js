/* Ofis motion kutubxonasi — scene.html da: <script src="../../lib/motion.js"></script>, keyin window.M.
 * Hamma narsa faqat vaqtdan (t, soniya) hisoblanadi: CSS animatsiya, rAF, Date.now yo'q — render deterministik.
 * MOTION.md: eksponensial ease-out yoki kritik so'ndirilgan prujina; sakrovchi easing yo'q.
 */
(function () {
  const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const lerp = (a, b, p) => a + (b - a) * p;
  const ease = {
    linear: (p) => p,
    outExpo: (p) => (p >= 1 ? 1 : 1 - Math.pow(2, -10 * p)),
    inOutExpo: (p) => (p <= 0 ? 0 : p >= 1 ? 1 : p < 0.5 ? Math.pow(2, 20 * p - 10) / 2 : (2 - Math.pow(2, -20 * p + 10)) / 2),
    outCubic: (p) => 1 - Math.pow(1 - p, 3),
    inCubic: (p) => p * p * p,
  };
  /** t soniyadagi 0..1 progress: [start, start+dur] oralig'ida, easing bilan. */
  const prog = (t, start, dur, fn = ease.outExpo) => fn(clamp((t - start) / Math.max(dur, 1e-6)));
  /** Kritik so'ndirilgan prujina (sakramaydi): 0 → 1. w — tezlik (≈ 8–14). */
  const spring = (t, start, w = 10) => { const x = Math.max(0, t - start) * w; return 1 - (1 + x) * Math.exp(-x); };
  /** Sahna oynasi: t [a, b] ichida bo'lsa {on, p, local}, aks holda on=false. */
  const scene = (t, a, b) => ({ on: t >= a && t < b, p: clamp((t - a) / (b - a)), local: t - a });
  /** Kirish (inDur) va chiqish (outDur, kirishdan tezroq) ko'rinish koeffitsienti 0..1. */
  const inOut = (t, a, b, inDur = 0.45, outDur = 0.3) => Math.min(prog(t, a, inDur), 1 - prog(t, b - outDur, outDur, ease.inCubic));
  /** Matn yozilishi: p 0..1 → ko'rinadigan qism (kursor bilan). */
  const typeText = (str, p, caret = true) => { const n = Math.round(clamp(p) * [...str].length); return [...str].slice(0, n).join('') + (caret && p < 1 ? '|' : ''); };
  /** Kursor yo'li: points [[x,y],...] bo'ylab 0..1, har bo'lak eased. */
  const cursorAt = (points, p, fn = ease.inOutExpo) => {
    if (points.length < 2) return { x: points[0][0], y: points[0][1] };
    const segs = points.length - 1, s = Math.min(segs - 1, Math.floor(clamp(p) * segs)), lp = fn(clamp(p * segs - s));
    return { x: lerp(points[s][0], points[s + 1][0], lp), y: lerp(points[s][1], points[s + 1][1], lp) };
  };
  /** Bosish: tClick da tugma 0.95 ga siqilib, prujina bilan qaytadi (scale). */
  const press = (t, tClick) => (t < tClick ? 1 : 1 - 0.05 * Math.exp(-(t - tClick) * 14) * Math.cos((t - tClick) * 0));
  /** Ketma-ket kirish uchun boshlanish vaqti. */
  const stagger = (i, base, step = 0.06) => base + i * step;
  /** Hisoblagich: 0 → 30 000 (bo'shliq bilan ajratilgan). */
  const count = (from, to, p, digits = 0) => { const v = lerp(from, to, clamp(p)); return v.toFixed(digits).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); };
  /** Niqobli chiqish (clip-path) uchun foiz: pastdan yuqoriga ochiladi. */
  const reveal = (p) => `inset(${(1 - clamp(p)) * 100}% 0 0 0)`;
  /** Shisha karta uslubi (CSS matn). */
  const glass = (alpha = 0.12) => `background:rgba(255,255,255,${alpha});backdrop-filter:blur(24px);-webkit-backdrop-filter:blur(24px);border:1px solid rgba(255,255,255,.22);border-radius:32px;`;
  /** window.ready uchun: shriftlar va barcha <img> yuklanishi. */
  const ready = () => Promise.all([document.fonts ? document.fonts.ready : Promise.resolve(),
    ...[...document.images].map((im) => (im.complete ? Promise.resolve() : new Promise((r) => { im.onload = im.onerror = r; })))]);
  /** Element transformini qisqa yozish. */
  const tf = (el, { x = 0, y = 0, s = 1, r = 0, rx = 0, ry = 0, o } = {}) => {
    el.style.transform = `translate(${x}px,${y}px) rotateX(${rx}deg) rotateY(${ry}deg) rotate(${r}deg) scale(${s})`;
    if (o !== undefined) el.style.opacity = clamp(o);
  };
  window.M = { clamp, lerp, ease, prog, spring, scene, inOut, typeText, cursorAt, press, stagger, count, reveal, glass, ready, tf };
})();
