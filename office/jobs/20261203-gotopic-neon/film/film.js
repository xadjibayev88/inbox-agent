// Seul, tun, yomg'ir · Go Topic neon reel, vertical 1080x1920. render(t) depends on t only.
// Tube drawing, layers, rain and the gl.js glass / wet-street pass come from the Lemo-Opuscar «Neon Tubes» demo (MIT);
// the street, signs, timeline and cameras are this film's own.
import { clamp, lerp, seg, eio, hsh, track } from './lib.js';
import { buildStreet, BUILDINGS, FRONTS, UPPER, AC, GAS, COLX } from './world.js';
import { makeGL } from './gl.js';

const W = innerWidth, H = innerHeight, S = W / 1920;
const DUR = 43.5; window.DUR = DUR;
const G = await (await fetch('glyphs.json')).json();
const F = 1.3 * W;
const ST = buildStreet(G);
const SIGN = Object.fromEntries(ST.signs.map(s => [s.id, s]));
const VO = 0.6;           // the voice starts 0.6 s in; every cue below is film time

// ================================================================== timeline
export const T = {
  s1: 0.3, q: 1.0, en1: 10.86, m2: 15.6, s2: 16.2, en2: 18.1, m3: 21.0, s3: 21.62, en3: 23.42, m4: 25.5, s4: 26.14, en4: 27.85,
  m5: 30.8, s5: 31.38, en5: 32.7, wide0: 34.4, wide1: 36.2, cta: 36.62, go: 38.6,
};
function strike(t, t0, sd = 0) {
  const d = t - t0; if (d < 0) return 0;
  const j = hsh(sd) * 0.03;
  if (d < 0.05 + j) return 1.0; if (d < 0.12 + j) return 0.0; if (d < 0.17 + j) return 0.7; if (d < 0.23 + j) return 0.08;
  return Math.min(1, 0.6 + (d - 0.23 - j) * 5);
}
const hum = (t, sd) => 1 - 0.03 * hsh(Math.floor(t * 30) * 1.7 + sd);
const mixc = (a, b, w) => [lerp(a[0], b[0], w), lerp(a[1], b[1], w), lerp(a[2], b[2], w)];
const ON = {     // circuit -> [on time, argon warm-up?]
  's1.ko': [T.s1, 0], 's1.frame': [T.s1 + 0.12, 0], 'q.en': [T.q, 0], 's1.en': [T.en1, 0],
  's2.ko': [T.s2, 0], 's2.en': [T.en2, 0], 's3.ko': [T.s3, 0], 's3.en': [T.en3, 1],
  's4.ko': [T.s4, 0], 's4.frame': [T.s4 + 0.1, 0], 's4.en': [T.en4, 0], 's5.ko': [T.s5, 0], 's5.en': [T.en5, 0],
  'cta.en': [T.cta, 0], 'cta.ar': [T.cta + 0.25, 0], 'go.en': [T.go, 0], 'go.line': [T.go + 0.18, 0],
};
function circuit(name, t) {
  const o = ON[name]; if (!o) return { p: 0, fill: 1 };
  let p = strike(t, o[0], name.length * 3.1 + o[0]), col = null;
  if (o[1]) { const w = seg(t, o[0], o[0] + 1.1); p *= 0.35 + 0.65 * w; col = mixc([0.55, 0.3, 0.85], GAS.argon, w); }
  // the meaning lines answer the sign: a short chase of the board frame when the meaning lands
  if (name === 'cta.ar' && t > T.cta + 0.6) p *= Math.floor((t - T.cta) / 0.27) % 2 ? 0.25 : 1;
  if (name === 'go.line' && t > T.go + 0.6) p *= 0.85 + 0.15 * Math.sin(t * 6);
  return { p: clamp(p * hum(t, name.length * 7.3)), fill: 1, col };
}

// ================================================================== cameras: [t, lx, ly, ln K, eye height]
const L = Math.log;
const SC = [[1, COLX.L, 3.0], [2, COLX.R, 5.62], [3, COLX.L + 0.25, 7.62], [4, COLX.R, 9.62], [5, COLX.L, 11.62]];
const KS = L(500);
const keys = [[0, COLX.L, 3.6, L(330), 1.6], [3.0, COLX.L, 3.2, L(430), 1.6], [T.m2 - 0.05, COLX.L, 3.05, L(520), 1.6]];
const MV = [T.m2, T.m3, T.m4, T.m5];
MV.forEach((m, i) => { const [, x, y] = SC[i + 1]; keys.push([m + 0.55, x, y, KS, y]); const nxt = MV[i + 1] ?? T.wide0; keys.push([nxt - 0.05, x, y + 0.04, KS + 0.05, y]); });
keys.push([T.wide1, 4.2, 6.95, L(222), 1.6], [DUR, 4.2, 7.05, L(226), 1.6]);
const CAM = track(keys);
function cam(t) {
  let [lx, ly, lk, E] = CAM(t);
  lx += 0.008 * Math.sin(t * 1.3); ly += 0.006 * Math.sin(t * 1.7 + 1);
  const K = Math.exp(lk) * S;
  return { mode: 0, shot: 0, lx, ly, K, E, D: F / K };
}

// ================================================================== layers (from the demo)
const mkc = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const TOP = 2 * H, CHT = H + TOP;
const EW = W >> 1, EH = CHT >> 1;
const C = { prof: mkc(W, CHT), tcol: mkc(W, CHT), ovl: mkc(W, CHT), add: mkc(W, CHT), emit: mkc(EW, EH), rain: mkc(W, H) };
const X = Object.fromEntries(Object.entries(C).map(([k, c]) => [k, c.getContext('2d')]));
const rgb = (c, m = 1) => `rgb(${Math.round(clamp(c[0] * m) * 255)},${Math.round(clamp(c[1] * m) * 255)},${Math.round(clamp(c[2] * m) * 255)})`;
function tfStreet(c, z) {
  const d = c.D - z; if (d < 0.15) return null;
  const Kz = F / d;
  return { m: [Kz, 0, 0, -Kz, W / 2 - c.lx * Kz, TOP + H / 2 + c.K * (c.ly - c.E) + Kz * c.E], K: Kz };
}
function setT(ctx, tf) { const m = tf.m; ctx.setTransform(m[0], m[1], m[2], m[3], m[4], m[5]); }
function setE(tf) { const m = tf.m; X.emit.setTransform(m[0] / 2, m[1] / 2, m[2] / 2, m[3] / 2, m[4] / 2, m[5] / 2); }
function proj(tf, x, y) { const m = tf.m; return [m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5] - TOP]; }

const MAT = { clear: 0, coat: 85, paint: 170, metal: 255 };
function bands(ctx, path, D, K, mat, vmax = 1) {
  const N = clamp(Math.round(D * K / 2.2), 2, 28);
  for (let i = 0; i < N; i++) {
    const f = 1 - i / N, r = 1 - (i + 0.5) / N, h = Math.sqrt(Math.max(0, 1 - r * r)) * vmax;
    ctx.strokeStyle = `rgb(${Math.round((0.1 + 0.9 * h) * 255)},${mat},0)`;
    ctx.lineWidth = Math.max(D * f, (i ? 0.6 : 1.3) / K); ctx.stroke(path);
  }
}
function dome(ctx, x, y, R, K, mat) {
  const N = clamp(Math.round(R * 2 * K / 2.2), 2, 24);
  for (let i = 0; i < N; i++) {
    const f = 1 - i / N, r = 1 - (i + 0.5) / N, h = Math.sqrt(Math.max(0, 1 - r * r));
    ctx.fillStyle = `rgb(${Math.round((0.1 + 0.9 * h) * 255)},${mat},0)`;
    ctx.beginPath(); ctx.arc(x, y, Math.max(R * f, 0.7 / K), 0, 6.2832); ctx.fill();
  }
}
function drawTube(Tb, tf, st, pass, opt = {}) {
  const K = tf.K, D = Tb.D, P = X.prof, Cc = X.tcol, E = X.emit;
  const p = st.p, col = st.col || Tb.col, lit0 = 0, lit1 = Tb.len * st.fill;
  setT(P, tf); setT(Cc, tf); setE(tf);
  P.lineCap = Cc.lineCap = E.lineCap = 'round'; P.lineJoin = Cc.lineJoin = E.lineJoin = 'round';
  for (const g of Tb.paths) {
    if (g.paint !== (pass === 0)) continue;
    const mat = g.paint ? MAT.paint : Tb.coat ? MAT.coat : MAT.clear;
    bands(P, g.path, D, K, mat);
    Cc.setLineDash([]); Cc.strokeStyle = '#000'; Cc.lineWidth = D + 1 / K; Cc.stroke(g.path);
    if (g.paint) continue;
    const a = Math.max(g.a, lit0), b = Math.min(g.b, lit1);
    if (b <= a || p < 0.003) continue;
    const dash = (a > g.a || b < g.b) ? [0, a - g.a, b - a, 1e4] : [];
    Cc.setLineDash(dash); Cc.strokeStyle = rgb(col, p); Cc.lineWidth = D + 0.5 / K; Cc.stroke(g.path);
    E.setLineDash(dash); E.globalAlpha = p;
    E.strokeStyle = rgb(col, 0.55); E.lineWidth = Math.max(D * 1.9, 2.4 / K); E.stroke(g.path);
    E.strokeStyle = rgb(col); E.lineWidth = Math.max(D * 0.8, 1.2 / K); E.stroke(g.path);
    E.globalAlpha = 1;
  }
  Cc.setLineDash([]); E.setLineDash([]);
  if (pass === 1) {
    if (Tb.ties && !opt.noTies) {
      P.strokeStyle = `rgb(150,255,0)`; P.lineWidth = Math.max(D * 0.11, 0.7 / K); P.lineCap = 'butt';
      P.beginPath();
      for (const [x, y, tx, ty] of Tb.tiesAt) { P.moveTo(x - ty * D * 0.62, y + tx * D * 0.62); P.lineTo(x + ty * D * 0.62, y - tx * D * 0.62); }
      P.stroke(); P.lineCap = 'round';
    }
    if (Tb.ends) [Tb.pts[0], Tb.pts[Tb.pts.length - 1]].forEach((q, i) => {
      if (!Tb.caps[i]) return;
      const cr = D * (D < 0.013 ? 0.62 : 0.78); dome(P, q[0], q[1], cr, K, MAT.paint);
      Cc.fillStyle = '#000'; Cc.beginPath(); Cc.arc(q[0], q[1], cr * 1.02, 0, 6.2832); Cc.fill();
    });
  }
}

// ---------------------------------------------------------------- facade
function rect(ctx, x0, y0, x1, y1) { ctx.fillRect(x0, y0, x1 - x0, y1 - y0); }
function drawFacade(c, t) {
  const tf = tfStreet(c, 0); if (!tf) return;
  const O = X.ovl, Ad = X.add; setT(O, tf); setT(Ad, tf); setE(tf);
  const vx0 = c.lx - W / 2 / tf.K - 1, vx1 = c.lx + W / 2 / tf.K + 1;
  const vis = (a, b) => b > vx0 && a < vx1;
  for (const [x0, y0, x1, y1, kind, lc] of FRONTS) {
    if (!vis(x0, x1)) continue;
    O.fillStyle = '#26262a'; rect(O, x0 - 0.06, y0 - 0.02, x1 + 0.06, y1 + 0.06);
    if (kind === 'shutter') {
      O.fillStyle = '#4a4a4c'; rect(O, x0, 0, x1, y1);
      for (let y = 0.04; y < y1; y += 0.075) { O.fillStyle = 'rgba(20,20,22,0.55)'; rect(O, x0, y, x1, y + 0.012); O.fillStyle = 'rgba(160,160,165,0.2)'; rect(O, x0, y + 0.014, x1, y + 0.022); }
      continue;
    }
    O.fillStyle = '#050608'; rect(O, x0, y0, x1, y1);
    O.fillStyle = '#2c2c30';
    if (kind === 'win') { const n = Math.max(1, Math.round((x1 - x0) / 1.2)); for (let k = 1; k < n; k++) { const xx = x0 + (x1 - x0) * k / n; rect(O, xx - 0.03, y0, xx + 0.03, y1); } }
    else rect(O, x0 + 0.04, 1.0, x1 - 0.04, 1.06);
    const on = 0.6;
    const gr = Ad.createLinearGradient(0, y1, 0, y0); gr.addColorStop(0, rgb(lc, 0.5 * on)); gr.addColorStop(0.3, rgb(lc, 0.25 * on)); gr.addColorStop(1, rgb(lc, 0.08 * on));
    Ad.fillStyle = gr; rect(Ad, x0 + 0.02, y0 + 0.02, x1 - 0.02, y1 - 0.02);
    for (let xx = x0 + 0.35; xx < x1 - 0.2; xx += 0.9) { const lg = Ad.createRadialGradient(xx, y1 - 0.12, 0, xx, y1 - 0.12, 0.5); lg.addColorStop(0, rgb(lc, 1.6 * on)); lg.addColorStop(0.15, rgb(lc, 0.5 * on)); lg.addColorStop(1, rgb(lc, 0)); Ad.fillStyle = lg; rect(Ad, xx - 0.5, y1 - 0.62, xx + 0.5, y1 - 0.02); }
    if (x0 < 3 && kind === 'win') {            // shelves inside the convenience store
      Ad.fillStyle = '#000'; for (let y = 0.7; y < 2.2; y += 0.38) rect(Ad, x0 + 0.1, y, x1 - 0.1, y + 0.05);
      Ad.fillStyle = rgb([0.2, 0.5, 0.3], 0.5); for (let k = 0; k < 14; k++) { const xx = x0 + 0.2 + k * 0.16, y = 0.75 + (k % 4) * 0.38; rect(Ad, xx, y, xx + 0.1, y + 0.2); }
    }
    X.emit.globalCompositeOperation = 'lighter'; X.emit.fillStyle = rgb(lc, 0.3 * on); rect(X.emit, x0, y0, x1, y1);
    O.fillStyle = 'rgba(120,130,150,0.06)'; O.beginPath(); O.moveTo(x0 + 0.2, y0); O.lineTo(x0 + 0.6, y0); O.lineTo(x0 + 1.1, y1); O.lineTo(x0 + 0.7, y1); O.fill();
  }
  for (const [x0, y0, x1, y1, lit] of UPPER) {
    if (!vis(x0, x1)) continue;
    O.fillStyle = '#323034'; rect(O, x0 - 0.08, y0 - 0.1, x1 + 0.08, y1 + 0.06);
    O.fillStyle = '#07080b'; rect(O, x0, y0, x1, y1);
    O.fillStyle = '#2a2a2e'; rect(O, (x0 + x1) / 2 - 0.025, y0, (x0 + x1) / 2 + 0.025, y1);
    if (lit) {
      const gr = Ad.createLinearGradient(0, y0, 0, y1); gr.addColorStop(0, rgb(lit, 0.18)); gr.addColorStop(1, rgb(lit, 0.32));
      Ad.fillStyle = gr; rect(Ad, x0 + 0.03, y0 + 0.03, x1 - 0.03, y1 - 0.03);
      Ad.fillStyle = '#000'; rect(Ad, x0 + 0.03, y0 + 0.03, x0 + 0.03 + (x1 - x0) * 0.28, y1 - 0.03);
      X.emit.fillStyle = rgb(lit, 0.18); rect(X.emit, x0, y0, x1, y1);
    }
  }
  for (const [x, y] of AC) {
    if (!vis(x - 1, x + 1)) continue;
    O.fillStyle = '#8a8a86'; rect(O, x - 0.4, y - 0.28, x + 0.4, y + 0.28);
    O.fillStyle = '#5a5a58'; O.beginPath(); O.arc(x + 0.12, y, 0.2, 0, 6.3); O.fill();
    O.strokeStyle = '#3a3a38'; O.lineWidth = 0.012; for (let k = -3; k <= 3; k++) { O.beginPath(); O.moveTo(x + 0.12 + k * 0.05, y - 0.2); O.lineTo(x + 0.12 + k * 0.05, y + 0.2); O.stroke(); }
  }
  O.fillStyle = '#3a3836';
  for (const x of [0.02, 4.25, 8.43]) { if (vis(x, x)) { rect(O, x - 0.05, 0, x + 0.05, 15.2); O.fillStyle = '#2a2826'; for (let y = 0.6; y < 15; y += 1.2) rect(O, x - 0.07, y, x + 0.07, y + 0.05); O.fillStyle = '#3a3836'; } }
  for (const sg of ST.signs) {
    const b = sg.backer; if (!b || !vis(b.x0, b.x1)) continue;
    O.fillStyle = b.trim; rect(O, b.x0 - 0.035, b.y0 - 0.035, b.x1 + 0.035, b.y1 + 0.035);
    O.fillStyle = b.col; rect(O, b.x0, b.y0, b.x1, b.y1);
    O.fillStyle = 'rgba(0,0,0,0.25)'; for (let k = 0; k < 5; k++) { const xx = b.x0 + (b.x1 - b.x0) * hsh(k * 2.1 + b.x0 + b.y0); rect(O, xx, b.y0, xx + 0.012, b.y0 + (b.y1 - b.y0) * (0.3 + 0.5 * hsh(k + b.y0))); }
    O.fillStyle = 'rgba(200,200,200,0.35)'; for (const [rx, ry] of [[b.x0 + 0.05, b.y0 + 0.05], [b.x1 - 0.05, b.y0 + 0.05], [b.x0 + 0.05, b.y1 - 0.05], [b.x1 - 0.05, b.y1 - 0.05]]) { O.beginPath(); O.arc(rx, ry, 0.012, 0, 6.3); O.fill(); }
    if (sg.xf) { const [x, y] = sg.xf; O.fillStyle = '#4c4e50'; rect(O, x - 0.1, y - 0.16, x + 0.1, y + 0.16); O.fillStyle = '#2c2e30'; rect(O, x - 0.1, y + 0.12, x + 0.1, y + 0.16); }
  }
}
function cables(c) {
  for (const [z, ys] of [[3.2, [3.15, 13.4]], [6.5, [8.0]]]) {
    const tf = tfStreet(c, z); if (!tf) continue;
    setT(X.prof, tf); setT(X.tcol, tf);
    const x0 = c.lx - W / 2 / tf.K - 1, x1 = c.lx + W / 2 / tf.K + 1;
    for (const y of ys) {
      X.prof.strokeStyle = `rgb(${Math.round(0.55 * 255)},${MAT.paint},0)`; X.prof.lineWidth = Math.max(0.014, 1.2 / tf.K);
      X.prof.beginPath();
      for (let x = Math.floor(x0); x <= x1; x += 0.25) { const u = ((x % 9) + 9) % 9 / 9; const yy = y - 0.35 * 4 * u * (1 - u); x === Math.floor(x0) ? X.prof.moveTo(x, yy) : X.prof.lineTo(x, yy); }
      X.prof.stroke();
    }
  }
}

// ---------------------------------------------------------------- rain (taller than the demo's: the camera climbs to 12 m)
const NR = 4200, RH = 16;
const RAIN = Array.from({ length: NR }, (_, i) => [lerp(-6, 16, hsh(i * 1.13)), lerp(0.05, 12, Math.pow(hsh(i * 2.71 + 5), 0.9)), hsh(i * 3.97 + 1) * RH, 6.5 + hsh(i * 5.3) * 2.0]);
const rainAmt = t => 0.75;
function drawRain(c, t) {
  const R = X.rain; R.setTransform(1, 0, 0, 1, 0, 0); R.clearRect(0, 0, W, H);
  const amt = rainAmt(t);
  const c0 = H / 2 + c.K * (c.ly - c.E);
  R.lineCap = 'round';
  const buckets = [[], [], []], n = Math.floor(NR * amt);
  for (let i = 0; i < n; i++) {
    const [x, z, y0, v] = RAIN[i];
    const dist = c.D - z; if (dist < 0.15) continue;
    const y = RH - 0.2 - ((y0 + v * t) % RH);
    if (y < -0.05) continue;
    const kd = F / dist;
    const sx = W / 2 + (x - c.lx) * kd; if (sx < -20 || sx > W + 20) continue;
    const sy = c0 - (y - c.E) * kd, len = v * 0.018 * kd;
    if (sy < -len || sy - len > H) continue;
    const wpx = 0.0025 * kd, b = wpx < 1.6 ? 0 : wpx < 5 ? 1 : 2;
    buckets[b].push(sx, sy - len, sx, sy);
  }
  const al = [0.42, 0.22, 0.1];
  buckets.forEach((B, bi) => {
    if (!B.length) return;
    R.strokeStyle = `rgba(255,255,255,${al[bi]})`; R.lineWidth = bi === 0 ? Math.max(S * 1.4, 0.8) : bi === 1 ? 3 * S + 1 : 7 * S + 2;
    R.beginPath(); for (let i = 0; i < B.length; i += 4) { R.moveTo(B[i], B[i + 1]); R.lineTo(B[i + 2], B[i + 3]); } R.stroke();
  });
}

// ================================================================== frame
const cvs = document.getElementById('c'); cvs.width = W; cvs.height = H;
const gl = makeGL(cvs, W, H, TOP);
const bldU = new Float32Array(32), bldC = new Float32Array(24);
BUILDINGS.forEach(([b, c], i) => { bldU.set(b, i * 4); bldC.set(c, i * 3); });
function clearLayers() {
  for (const k of ['prof', 'tcol', 'add']) { const x = X[k]; x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'source-over'; x.globalAlpha = 1; x.fillStyle = '#000'; x.fillRect(0, 0, W, CHT); }
  X.ovl.setTransform(1, 0, 0, 1, 0, 0); X.ovl.clearRect(0, 0, W, CHT);
  X.emit.setTransform(1, 0, 0, 1, 0, 0); X.emit.globalCompositeOperation = 'source-over'; X.emit.fillStyle = '#000'; X.emit.fillRect(0, 0, EW, EH); X.emit.globalCompositeOperation = 'lighter';
}
function drawStreet(c, t) {
  drawFacade(c, t);
  X.emit.globalCompositeOperation = 'lighter';
  const pw = new Map(); for (const tb of ST.all) if (!pw.has(tb.circ)) pw.set(tb.circ, circuit(tb.circ, t));
  const tf = tfStreet(c, 0.05); if (!tf) return;
  const vx0 = c.lx - W / 2 / tf.K - 0.5, vx1 = c.lx + W / 2 / tf.K + 0.5;
  const vy0 = c.ly - 1.5 * H / tf.K - 1, vy1 = c.ly + (TOP + H) / tf.K + 1;
  const inView = tb => tb.bb[2] > vx0 && tb.bb[0] < vx1 && tb.bb[3] > vy0 && tb.bb[1] < vy1;
  // the answers are not on the wall until they strike (no grey glass giving the quiz away)
  const shown = tb => !/^s\d\.en$/.test(tb.circ) || t >= ON[tb.circ][0];
  for (const pass of [0, 1]) for (const tb of ST.all) if (inView(tb) && shown(tb)) drawTube(tb, tf, pw.get(tb.circ), pass);
  cables(c);
}
function uniformsFor(c, t) {
  const u = { mode: 0, K: c.K, t, F, gain: 2.5, envC: [0.1, 0.11, 0.14], bld: bldU, bldC, exposure: 1, lift: [0, 0, 0], vig: 0.5, bloomGain: 1.1, lightGain: 1.4, tubeD: 0.015,
    drop: [0, 0, -9, 0], floorAmb: [0.008, 0.01, 0.016], pud1: [2.2, 1.2, 3.0, 0.9], pud2: [6.5, 2.4, 2.0, 0.7], wet: 1, rain: rainAmt(t), calm: 0 };
  u.A = [1 / c.K, 0, 0, -1 / c.K]; u.B = [c.lx - W / 2 / c.K, c.ly + (TOP + H / 2) / c.K]; u.lx = c.lx; u.ly = c.ly; u.E = c.E;
  u.amb = [0.014, 0.016, 0.03];
  if (t >= T.go && t < T.go + 0.1) { u.exposure = 1.12; u.bloomGain = 1.5; }
  return u;
}
function motion(c, cp) { return { mT: [(c.lx - cp.lx) * cp.K, -(c.ly - cp.ly) * cp.K], mS: 1 - cp.K / c.K, mR: 0 }; }
function render(t) {
  t = clamp(t, 0, DUR);
  const c = cam(t), cp = cam(Math.max(0, t - 0.5 / 30));
  clearLayers();
  drawStreet(c, t);
  drawRain(c, t);
  const u = uniformsFor(c, t);
  Object.assign(u, motion(c, cp));
  gl.frame(C, u);
}
window.render = render;

// ================================================================== readable text and sound cues
function box(c, bb) { const tf = tfStreet(c, 0.05); if (!tf) return null; const a = proj(tf, bb[0], bb[3]), b = proj(tf, bb[2], bb[1]); return { x0: a[0], y0: a[1], x1: b[0], y1: b[1] }; }
window.TEXTS = t => {
  const c = cam(t), out = [];
  const add = (sg, which, t0) => { if (t < t0 + 0.3) return; const b = box(c, sg[which].bb); if (b && b.x0 > 0 && b.x1 < W && b.y0 > 0 && b.y1 < H) out.push({ id: sg.id + '.' + which, text: sg[which].text, ...b }); };
  add(SIGN.q, 'en', T.q);
  for (const id of ['s1', 's2', 's3', 's4', 's5']) { add(SIGN[id], 'ko', ON[id + '.ko'][0]); add(SIGN[id], 'en', ON[id + '.en'][0]); }
  add(SIGN.cta, 'en', T.cta); add(SIGN.go, 'en', T.go);
  return out;
};
window.EV = Object.entries(ON).map(([circ, [t]]) => ({ t, type: 'strike', circ, gas: ST.all.find(x => x.circ === circ)?.gas })).concat(
  [T.m2, T.m3, T.m4, T.m5, T.wide0].map(t => ({ t, type: 'move' }))).sort((a, b) => a.t - b.t);
window.T = T;
render(0);
window.READY = true;
