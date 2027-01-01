// Sahna turlari. Har biri {g, at(t), tez(t)} qaytaradi. Vaqtlar mutlaq (videoning soniyasi). Matn o'rnida qimirlamaydi: harakat faqat kirish va ochilishda.
import { THREE, clamp, lerp, seg, eo, eo5, eio, eio3, ss, pr } from './lib/kadr.js';
import { YASHIL } from './brend.js';
import { yol, dasta, yigil, kayfiyat, bolaklar } from './usullar.js';

const G = () => new THREE.Group(), TEPA = 3.2; // TEPA — kontentning eng baland nuqtasi (yuqori xavfsiz zona)
const ichida = (t, a, d) => (t > a && t < a + d ? 1 : 0);
/** Kirish vaqti: birinchi sahna 0-kadrda tayyor turadi (muqova va ilmoq), qolganlari kamera yetib kelayotganda. */
const kirish = (q) => (q.i === 0 ? -1.5 : q.a - 0.12);

function podium(X, w, h, matn, y = X.POL) { // matn tagidagi supacha; old tomonida kichik yozuv bo'lishi mumkin
  const g = G(), d = 2.3, p = X.plita(w, h, d, X.mat.plita, Math.min(0.22, h / 2.2)); p.position.set(0, y + h / 2, -0.25); g.add(p);
  if (matn) { const z = X.yozuv(matn, { bw: w - 0.7, bh: h - 0.26, maxS: 0.42, maxN: 2, depth: 0.06, bevel: 0.006, mat: X.mat.matnPl }); z.g.position.set(0, y + h / 2, -0.25 + d / 2 + 0.03); g.add(z.g); }
  return g;
}
/** Harflar kirishi: 'tik' — yotgan joyidan turadi, 'chuqur' — ichkaridan uchib keladi, 'aylan' — o'qi atrofida ochiladi, 'tush' — tepadan qo'nadi, 'tiniq' — xira holatda oldindan kelib tiniqlashadi. */
function kir(Y, usul, t, t0, qadam) {
  const n = Y.harf.length, st = qadam ?? Math.min(0.035, 0.55 / n);
  Y.harf.forEach((o, i) => {
    const u = o.userData, x = t - t0 - i * st, p = pr(x, usul === 'tush' ? 10 : 9); o.visible = x > 0 || t0 < 0;
    if (usul === 'tik') { o.rotation.x = (1 - p) * -1.5; o.position.set(u.x0, u.y0, 0); }
    else if (usul === 'aylan') { o.rotation.y = (1 - p) * -1.9; o.position.set(u.x0, u.y0, (1 - p) * -1.2); }
    else if (usul === 'chuqur') { o.position.set(lerp(u.x0 * 1.7, u.x0, p), lerp(u.y0 * 1.3, u.y0, p), (1 - p) * -11); }
    else if (usul === 'tiniq') { const z = (1 - pr(x, 6.5)) * 7.5; o.position.set(u.x0 * (1 - z * 0.05), u.y0 * (1 - z * 0.05), z); o.scale.setScalar(t0 < 0 ? 1 : Math.max(0.001, pr(x, 16))); }
    else { o.position.set(u.x0, u.y0 + (1 - p) * 6.5, 0); o.rotation.z = (1 - p) * (i % 2 ? 0.5 : -0.5); }
  });
  return t0 + n * st + 0.55;
}
const USUL = ['tik', 'chuqur', 'aylan', 'tush', 'tiniq'];

async function sarlavha(X, s, q) {
  const g = G(), ostH = s.ost ? 0.86 : 0, Y = X.yozuv(s.matn, { bw: 3.95, bh: 3.35, maxS: s.olcham || 1.3, maxN: 5, depth: 0.34, bevel: 0.024 });
  const markaz = 0.62, past = markaz - Y.boy / 2, ph = Math.max(ostH || 0.34, past - X.POL - 0.02); if (!X.osmon || s.ost) g.add(podium(X, Math.min(4.5, Math.max(Y.eni + 0.6, 3.2)), ph, s.ost)); Y.g.position.set(0, X.POL + ph + Y.boy / 2 + 0.02, 0); g.add(Y.g);
  const u = s.usul || (q.i === 0 ? 'tik' : USUL[(q.i + (X.S.urug || 0)) % 5]), t0 = kirish(q); let oxir = t0 + 1;
  return { g, at: (t) => { oxir = kir(Y, u, t, t0); }, tez: (t) => (t > t0 && t < oxir ? 3 : 0) };
}

async function soz(X, s, q) {
  const g = G(), kar = G(), w = 3.95, h = 3.05, y0 = 0.42, oq = X.tun ? X.mat.oq : X.mat.ink; const old = X.plita(w, h, 0.3, X.mat.plita, 0.42), orqaG = G(), gradM = X.M('#ffffff', { vertexColors: true, roughness: 0.3, clearcoat: 0.8 }); kar.add(old);
  const A = X.yozuv(s.xorij, { bw: 3.25, bh: 1.5, maxS: 1.35, maxN: 2, depth: 0.12, bevel: 0.012, mat: oq }); A.g.position.set(0, s.oqilish ? 0.32 : 0.05, 0.2); kar.add(A.g);
  if (s.oqilish) { const B = X.yozuv(s.oqilish, { bw: 3.1, bh: 0.5, maxS: 0.4, maxN: 1, depth: 0.05, bevel: 0.005, mat: X.mat.matnPlX }); B.g.position.set(0, -0.78, 0.18); kar.add(B.g); }
  const orqa = X.plita(w - 0.02, h - 0.02, 0.1, gradM, 0.42); orqa.position.z = -0.115; kar.add(orqa); const C = X.yozuv(s.mano || '', { bw: 3.3, bh: s.izoh ? 1.45 : 2, maxS: 1.0, maxN: 3, depth: 0.12, bevel: 0.012, mat: X.mat.oq }); C.g.position.set(0, s.izoh ? 0.3 : 0.05, 0.22); orqaG.add(C.g);
  if (s.izoh) { const E = X.yozuv(s.izoh, { bw: 3.2, bh: 0.75, maxS: 0.34, maxN: 2, depth: 0.04, bevel: 0.004, mat: X.mat.oq }); E.g.position.set(0, -0.92, 0.19); orqaG.add(E.g); }
  orqaG.rotation.y = Math.PI; kar.add(orqaG); g.add(kar); kar.position.y = y0; const ph = y0 - h / 2 - X.POL - 0.03; g.add(podium(X, 3.1, Math.max(0.16, ph), null));
  if (s.raqam) { const R = X.yozuv(s.raqam, { bw: 1.2, bh: 0.44, maxS: 0.36, maxN: 1, depth: 0.05, bevel: 0.005, mat: X.mat.oq }), pl = X.plita(R.eni + 0.5, 0.56, 0.16, X.M('#ffffff', { vertexColors: true, roughness: 0.3 }), 0.27); const rg = G(); rg.add(pl); R.g.position.z = 0.1; rg.add(R.g); rg.position.set(-w / 2 + (R.eni + 0.5) / 2 + 0.05, y0 + h / 2 + 0.38, 0); g.add(rg); }
  // javobgacha qolgan vaqt halqasi
  const oc = s.ochil ?? q.z - 1.2, t0 = kirish(q), bosh = t0 + 0.7; let hal = null; if (oc - q.a > 1.4) { hal = new THREE.Mesh(new THREE.TorusGeometry(0.34, 0.075, 16, 90), X.M(X.tun ? X.b.gt[1] : X.b.g[1], { roughness: 0.3 })); hal.position.set(w / 2 - 0.4, y0 + h / 2 + 0.44, 0); hal.rotation.z = Math.PI / 2; g.add(hal); }
  const n = 90 * 16 * 6;
  return { g, at: (t) => { const p = pr(t - t0, 7), f = eio(seg(t, oc - 0.05, oc + 0.62)), l = Math.sin(Math.PI * f); kar.rotation.y = (1 - p) * -1.25 + f * Math.PI; kar.position.set(0, y0 + (1 - p) * -3.4 + l * 0.28, l * 1.5); if (hal) { const k = 1 - seg(t, bosh, oc); hal.visible = t > bosh && t < oc + 0.05; hal.geometry.setDrawRange(0, Math.floor(k * 90) * 6 * 16 > n ? n : 1e9); hal.scale.setScalar(clamp(pr(t - bosh, 12))); hal.userData.k = k; qism(hal, k); } }, tez: (t) => (ichida(t, oc - 0.02, 0.6) ? 11 : ichida(t, t0, 0.8) ? 3 : 0) };
}
/** Halqaning k (0..1) qismini ko'rsatadi: indeks bo'laklar tartibida qayta yig'iladi (bir marta). */
function qism(m, k) {
  const g = m.geometry; if (!g.userData.t) { const { radialSegments: R, tubularSegments: Tt } = g.parameters, src = g.index.array, o = []; for (let i = 0; i < Tt; i++) for (let j = 0; j < R; j++) { const a = (j * Tt + i) * 6; for (let q = 0; q < 6; q++) o.push(src[a + q]); } g.setIndex(o); g.userData.t = [R, Tt]; }
  const [R, Tt] = g.userData.t; g.setDrawRange(0, Math.round(clamp(k) * Tt) * R * 6);
}

const belgiCheck = (X, m) => { const g = G(), a = X.plita(0.13, 0.3, 0.13, m, 0.06), b = X.plita(0.13, 0.56, 0.13, m, 0.06); a.rotation.z = 0.785; a.position.set(-0.17, -0.06, 0); b.rotation.z = -0.62; b.position.set(0.1, 0.04, 0); g.add(a, b); return g; };

async function savol(X, s, q) {
  const g = G(), n = s.javoblar.length, S0 = X.yozuv(s.savol, { bw: 4.0, bh: n > 3 ? 1.0 : 1.35, maxS: 0.72, maxN: 3, depth: 0.2, bevel: 0.016 }), oral = 0.18, bor = Math.min(0.92, (TEPA - X.POL - S0.boy - 0.45) / n - oral), tepa = X.POL + 0.12 + n * (bor + oral) - oral; S0.g.position.set(0, tepa + 0.3 + S0.boy / 2, 0); g.add(S0.g);
  const oc = s.ochil ?? q.z - 1.2, t0 = kirish(q), P = s.javoblar.map((j, i) => {
    const o = G(), y = tepa - bor / 2 - i * (bor + oral), pl = X.plita(4.0, bor, 0.26, X.mat.plita, 0.3), ya = X.plita(4.0, bor, 0.27, X.mat.togri, 0.3); ya.visible = false; o.add(pl, ya); const T = X.yozuv(j, { bw: 2.3, bh: bor * 0.72, maxS: 0.46, maxN: 1, depth: 0.07, bevel: 0.007, mat: X.mat.matnPl }), T2 = X.yozuv(j, { bw: 2.3, bh: bor * 0.72, maxS: 0.46, maxN: 1, depth: 0.07, bevel: 0.007, mat: X.mat.oq }); for (const z of [T, T2]) { z.g.position.set(-1.12 + z.eni / 2, 0, 0.17); o.add(z.g); } T2.g.visible = false;
    const dm = X.M('#ffffff', { vertexColors: true, roughness: 0.3 }), dn = X.plita(0.56, 0.56, 0.14, dm, 0.27), L = X.yozuv('ABCD'[i], { bw: 0.4, bh: 0.4, maxS: 0.32, maxN: 1, depth: 0.05, bevel: 0.005, mat: X.mat.oq }); dn.position.set(-1.58, 0, 0.13); L.g.position.set(-1.58, 0, 0.24); o.add(dn, L.g); const ck = belgiCheck(X, X.mat.oq); ck.position.set(1.55, 0, 0.24); ck.visible = false; o.add(ck); g.add(o); return { o, y, pl, ya, T, T2, ck, togri: i === s.togri };
  });
  return { g, at: (t) => { kir(S0, 'chuqur', t, t0, 0.012); P.forEach((p, i) => { const k = pr(t - t0 - 0.12 - i * 0.09, 8), f = pr(t - oc, 9); p.o.position.set((1 - k) * 5.5, p.y, p.togri ? f * 0.85 : f * -0.9); p.o.rotation.y = (1 - k) * -0.7; if (p.togri) { const on = t >= oc; p.ya.visible = p.T2.g.visible = p.ck.visible = on; p.pl.visible = p.T.g.visible = !on; p.ck.scale.setScalar(Math.max(0.001, pr(t - oc - 0.08, 12))); } }); }, tez: (t) => (ichida(t, oc, 0.45) || ichida(t, t0, 0.95) ? 3 : 0) };
}

async function royxat(X, s, q) {
  const g = G(), n = s.qatorlar.length, oral = 0.18, bor = Math.min(1.12, (TEPA - X.POL - (s.matn ? 1.4 : 0.1)) / n - oral); let tepa = Math.max(n * (bor + oral) / 2 + 0.35, X.POL + 0.12 + n * (bor + oral)), H0 = null; const t0 = kirish(q);
  if (s.matn) { H0 = X.yozuv(s.matn, { bw: 4.0, bh: 1.0, maxS: 0.64, maxN: 2, depth: 0.2, bevel: 0.016 }); tepa = X.POL + 0.12 + n * (bor + oral); H0.g.position.set(0, tepa + 0.3 + H0.boy / 2, 0); g.add(H0.g); }
  const gm = X.M('#ffffff', { vertexColors: true, roughness: 0.28, clearcoat: 0.8 }), P = s.qatorlar.map((z, i) => { const o = G(), y = tepa - bor / 2 - i * (bor + oral), a = X.plita(4.0, bor, 0.26, X.mat.plita, 0.32), b = X.plita(4.0, bor, 0.27, z.tur === 'stop' ? X.mat.xato : z.tur === 'maqsad' ? X.mat.togri : gm, 0.32); b.visible = false; o.add(a, b); const yo = (m, w, mt, x, cap = 0.56) => { const T = X.yozuv(m, { bw: w, bh: bor - 0.34, maxS: cap, maxN: 1, depth: 0.07, bevel: 0.007, mat: mt }); T.g.position.set(x < 0 ? -1.72 + T.eni / 2 : 1.72 - T.eni / 2, 0, 0.17); o.add(T.g); return T.g; };
    const w1 = z.mano ? 1.75 : 3.3, w2 = 1.55; const A1 = yo(z.xorij, w1, X.mat.matnPl, -1), A2 = yo(z.xorij, w1, X.mat.oq, -1); let B = null; if (z.mano) B = yo(z.mano, w2, X.mat.oq, 1, 0.4); g.add(o); return { o, y, a, b, A1, A2, B, t: z.t ?? q.a + 0.6 + i * 1.1, ot: z.ochil ?? z.t ?? 0 }; });
  return { g, at: (t) => { if (H0) kir(H0, 'chuqur', t, t0, 0.012); P.forEach((p, i) => { const k = pr(t - t0 - 0.08 - i * 0.08, 8), kn = P[i + 1]?.t ?? 1e9, f = clamp(pr(t - p.t, 9) - (s.qolsin ? 0 : pr(t - kn, 9))), on = f > 0.45 || !!(s.qolsin && t > p.t); p.o.position.set((1 - k) * -5.5, p.y, f * 0.75); p.o.rotation.y = (1 - k) * 0.7; p.a.visible = p.A1.visible = !on; p.b.visible = p.A2.visible = on; if (p.B) p.B.visible = on && t >= p.ot; }); }, tez: (t) => (ichida(t, t0, 0.9) || P.some((p) => ichida(t, p.t, 0.35)) ? 3 : 0) };
}

async function telefon(X, s, q) {
  const g = G(), w = 2.02, h = w / 0.4645, tel = G(), rama = X.plita(w + 0.16, h + 0.16, 0.24, X.M(X.tun ? '#4a4566' : '#1b1926', { metalness: 0.8, roughness: 0.26, clearcoat: 1 }), 0.36); tel.add(rama);
  const R = 0.25, sp = new THREE.Shape(), a = w / 2, b = h / 2; sp.moveTo(-a + R, -b); sp.lineTo(a - R, -b); sp.absarc(a - R, -b + R, R, -Math.PI / 2, 0); sp.lineTo(a, b - R); sp.absarc(a - R, b - R, R, 0, Math.PI / 2); sp.lineTo(-a + R, b); sp.absarc(-a + R, b - R, R, Math.PI / 2, Math.PI); sp.lineTo(-a, -b + R); sp.absarc(-a + R, -b + R, R, Math.PI, Math.PI * 1.5);
  const geo = new THREE.ShapeGeometry(sp, 16), p = geo.attributes.position, uv = geo.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + a) / w, (p.getY(i) + b) / h);
  const rs = (Array.isArray(s.rasm) ? s.rasm : [s.rasm]).map((x) => (typeof x === 'string' ? { f: x, t: -1 } : x)); for (const x of rs) x.tx = await X.rasm(x.f);
  const u = { a: { value: rs[0].tx }, b: { value: rs[0].tx }, k: { value: 0 }, yo: { value: X.tun ? 1 : 0.98 }, sa: { value: 0 }, sb: { value: 0 }, ha: { value: 1 }, hb: { value: 1 }, bs: { value: new THREE.Vector3(0, 0, 9) } }, ek = new THREE.Mesh(geo, new THREE.ShaderMaterial({ uniforms: u, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 v;uniform sampler2D a,b;uniform float k,yo,sa,sb,ha,hb;uniform vec3 bs;
    vec3 ol(sampler2D t,float s,float h){return texture2D(t,vec2(v.x,1.-((1.-v.y)*h+s))).rgb;}
    void main(){float e=smoothstep(k-.02,k+.02,v.x);vec3 c=k<=0.?ol(a,sa,ha):k>=1.?ol(b,sb,hb):texture2D(a,vec2(v.x+k,1.-((1.-v.y)*ha+sa))).rgb*step(v.x,1.-k)+texture2D(b,vec2(v.x-1.+k,1.-((1.-v.y)*hb+sb))).rgb*step(1.-k,v.x);
      vec2 d=(v-bs.xy)*vec2(1.,${(1 / 0.4645).toFixed(4)});float l=length(d),w=bs.z;c+=vec3(.55,.45,1.)*.5*smoothstep(.03,.0,abs(l-w*.22))*(1.-w)*step(w,1.);gl_FragColor=vec4(c*yo,1.);}` }));
  ek.position.z = 0.126; tel.add(ek); const kam = X.plita(0.5, 0.13, 0.02, X.M('#0a0910', { roughness: 0.2 }), 0.06); kam.position.set(0, h / 2 - 0.17, 0.135); tel.add(kam);
  const sig = h > 0 ? (3.95 / (h + 0.16)) : 1; tel.scale.setScalar(s.matn ? sig : 1); const boy = (h + 0.16) * (s.matn ? sig : 1), y0 = X.POL + boy / 2 + 0.05; g.add(tel); let H0 = null; if (s.matn) { H0 = X.yozuv(s.matn, { bw: 4.05, bh: 0.98, maxS: 0.56, maxN: 2, depth: 0.18, bevel: 0.014 }); H0.g.position.set(0, y0 + boy / 2 + 0.2 + H0.boy / 2, 0); g.add(H0.g); }
  const C = (s.chip || []).map((c, i) => { const z = typeof c === 'string' ? { matn: c } : c, T = X.yozuv(z.matn, { bw: 1.35, bh: 0.36, maxS: 0.27, maxN: 1, depth: 0.05, bevel: 0.005, mat: X.mat.oq }), o = G(), pl = X.plita(T.eni + 0.42, 0.54, 0.2, X.M('#ffffff', { vertexColors: true, roughness: 0.28, clearcoat: 0.9 }), 0.3); T.g.position.z = 0.12; o.add(pl, T.g); const yon = i % 2 ? 1 : -1; o.userData = { x: yon * Math.min(2.08 - (T.eni + 0.42) / 2, w * tel.scale.x / 2 + (T.eni + 0.42) * 0.14), y: y0 + [0.95, -0.35, 0.3, -1.05][i % 4], t: z.t ?? q.a + 0.7 + i * 0.45 }; g.add(o); return o; });
  const t0 = kirish(q), egil = q.i % 2 ? 0.3 : -0.3, sr = s.surish || [], surH = (t) => { if (!sr.length) return 0; let v = sr[0][1]; for (let i = 0; i < sr.length; i++) { const [a0, y1] = sr[i]; if (i && t > a0 - 0.6) v = lerp(sr[i - 1][1], y1, eio3(seg(t, a0 - 0.6, a0))); } return v; }, bos = s.bos || [];
  return { g, at: (t) => { const k = pr(t - t0, 6.5); tel.position.set(0, y0 - (1 - k) * 4.6, 0); tel.rotation.set((1 - k) * -0.5, lerp(egil * 5, egil, k), 0); let i = 0; while (i + 1 < rs.length && t >= rs[i + 1].t) i++; const o = rs[Math.max(0, i - 1)], y = rs[i]; u.k.value = i ? eio3(seg(t, y.t, y.t + 0.42)) : 0; u.a.value = i ? o.tx : y.tx; u.b.value = y.tx; const hi = (x) => Math.min(1, (x.tx.image.width / 0.4645) / x.tx.image.height); u.ha.value = hi(i ? o : y); u.hb.value = hi(y); const sv = surH(t); u.sa.value = Math.min(1 - u.ha.value, i ? 0 : sv * u.ha.value); u.sb.value = Math.min(1 - u.hb.value, sv * u.hb.value); u.bs.value.z = 9; for (const z of bos) if (t >= z.t && t < z.t + 0.6) u.bs.value.set(z.x, 1 - z.y, seg(t, z.t, z.t + 0.6)); if (H0) kir(H0, 'chuqur', t, t0, 0.012); for (const c of C) { const d = c.userData, z = pr(t - d.t, 9); c.visible = t > d.t; c.position.set(d.x, d.y, lerp(-0.6, 0.95, z)); c.scale.setScalar(Math.max(0.001, z)); } }, tez: (t) => (ichida(t, t0, 1.0) ? 4 : C.some((c) => ichida(t, c.userData.t, 0.4)) || rs.some((x) => ichida(t, x.t, 0.42)) ? 3 : 0) };
}

async function raqam(X, s, q) { // odometr: har raqam aylanadigan barabanda
  const g = G(), str = String(s.son).replace(/\B(?=(\d{3})+(?!\d))/g, ' ') + (s.qosh || ''), t0 = kirish(q), bitta = X.sh.eni('0') * 1.06; let e = 0; const joy = [...str].map((c) => { const w = /\d/.test(c) ? bitta : c === ' ' ? 0.24 : X.sh.adv(c); const x = e + w / 2; e += w; return { c, x, w }; });
  const size = Math.min(3.9 / e, joy.length < 3 ? 2.1 : 1.5), I = s.izoh ? X.yozuv(s.izoh, { bw: 3.8, bh: 1.0, maxS: 0.5, maxN: 2, depth: 0.16, bevel: 0.012 }) : null, markaz = X.POL + 0.46 + (I ? I.boy + 0.2 : 0.1) + size * 0.62 + 0.35, rad = size * 1.62, gm = X.mat.grad.clone(), D0 = []; X.K.r.localClippingEnabled = true; gm.clippingPlanes = [new THREE.Plane(new THREE.Vector3(0, -1, 0), markaz + size * 0.56), new THREE.Plane(new THREE.Vector3(0, 1, 0), -(markaz - size * 0.56))]; gm.clipShadows = true; const N = G(); N.position.set(0, markaz, 0); g.add(N); const qirq = size * 0.78;
  joy.forEach((j, i) => { const x = (j.x - e / 2) * size; if (/\d/.test(j.c)) { const b = G(); b.position.set(x, 0, -rad); for (let d = 0; d < 10; d++) { const Y = X.yozuv(String(d), { bw: 9, bh: 9, maxS: size, maxN: 1, depth: 0.22, bevel: 0.02, mat: X.mat.matn }), u = G(); Y.harf[0].userData.me.material = gm; Y.harf[0].userData.me.geometry = X.gradRang(Y.harf[0].userData.me.geometry.clone(), (-e / 2 * size - x) / size, (e / 2 * size - x) / size); Y.g.position.z = rad; u.add(Y.g); u.rotation.x = -d * Math.PI / 5; u.userData.d = d; b.add(u); } N.add(b); D0.push({ b, d: +j.c, i }); } else if (j.c.trim()) { const Y = X.yozuv(j.c, { bw: 9, bh: 9, maxS: size, maxN: 1, depth: 0.22 }); Y.g.position.set(x, 0, 0); N.add(Y.g); } });
  if (I) { I.g.position.set(0, X.POL + 0.48 + I.boy / 2, 0.1); g.add(I.g); } g.add(podium(X, 4.2, 0.34, null));
  const davr = Math.min(1.7, Math.max(0.9, (q.z - q.a) * 0.6)); return { g, at: (t) => { D0.forEach((o, k) => { const p = eo5(seg(t, t0, t0 + davr + k * 0.09)), ay = lerp(0, o.d + 10 * (1 + (k % 3)), p); o.b.rotation.x = ay * Math.PI / 5; const tinch = Math.abs(ay - Math.round(ay)) < 0.03 && p > 0.9; for (const u of o.b.children) { const f = Math.cos(o.b.rotation.x + u.rotation.x); u.visible = f > (tinch ? 0.95 : 0.55); } }); if (I) kir(I, 'tik', t, t0 + 0.2, 0.012); }, tez: (t) => (ichida(t, t0, davr * 0.7) ? 6 : 0) };
}

async function izoh(X, s, q) { // «izohga yozing»: izoh maydoni, yozilayotgan matn va javob
  const g = G(), t0 = kirish(q), H0 = X.yozuv(s.matn, { bw: 4.0, bh: 1.9, maxS: 0.86, maxN: 3, depth: 0.24, bevel: 0.018 }); const pufak = (matn, y, gr, yon, tur) => { const o = G(), T = X.yozuv(matn, { bw: 2.75, bh: 0.62, maxS: 0.44, maxN: 1, depth: 0.06, bevel: 0.006, mat: gr ? X.mat.oq : X.mat.matnPl }), w = 3.75, pl = X.plita(w, 0.98, 0.26, gr ? X.M('#ffffff', { vertexColors: true, roughness: 0.28, clearcoat: 0.8 }) : X.mat.plita, 0.46), av = new THREE.Mesh(new THREE.SphereGeometry(0.27, 32, 20), gr ? X.mat.oq : X.M(X.b.gt[1], { roughness: 0.3 })); av.scale.z = 0.4; av.position.set(-w / 2 + 0.52, 0, 0.16); av.castShadow = true; T.g.position.set(-w / 2 + 1.0 + T.eni / 2, 0, 0.17); o.add(pl, av, T.g); o.position.set(yon * 0.12, y, 0); g.add(o); return { o, T, y, tur }; };
  const A = pufak(s.misol, 0.15, false, -1), B = s.javob ? pufak(s.javob, -1.05, true, 1) : null; H0.g.position.set(0, 0.15 + 0.49 + 0.35 + H0.boy / 2, 0); g.add(H0.g); const ta = s.yoz ?? q.a + 0.55, tb = s.javob_t ?? ta + Math.max(0.7, [...s.misol].length * 0.055) + 0.45, kr = X.plita(0.05, 0.46, 0.08, X.M(X.tun ? X.b.gt[1] : X.b.g[1]), 0.02); kr.position.z = 0.2; A.o.add(kr);
  return { g, at: (t) => { kir(H0, 'tik', t, t0, 0.02); const k = pr(t - t0 - 0.15, 8); A.o.position.set(-0.12, A.y, (1 - k) * -9); const n = A.T.harf.length, m = Math.floor(seg(t, ta, ta + n * 0.055) * n + 0.001); A.T.harf.forEach((o, i) => { o.visible = i < m; }); const oxirgi = A.T.harf[m - 1]; kr.position.x = A.T.g.position.x + (oxirgi ? oxirgi.userData.x + oxirgi.userData.e + 0.06 : -A.T.eni / 2); kr.visible = t < tb && (t * 2.2) % 1 < 0.62 || (t > ta && m < n); if (B) { const z = pr(t - tb, 8); B.o.visible = t > tb; B.o.position.set(0.12 + (1 - z) * 4.5, B.y, z * 0.3); B.o.rotation.y = (1 - z) * -0.6; } }, tez: (t) => (ichida(t, t0, 0.8) || ichida(t, tb, 0.5) ? 3 : 0) };
}

async function buyum(X, s, q) { // bitta katta 3D buyum + sarlavha
  const { buyumYasa } = await import('./buyum.js'), g = G(), t0 = kirish(q), O = buyumYasa(X, s.nom), Y = X.yozuv(s.matn, { bw: 4.0, bh: 1.35, maxS: 0.86, maxN: 2, depth: 0.24, bevel: 0.018 }); const ph = Math.max(0.34, s.ost ? 0.8 : 0.34); g.add(podium(X, 4.2, ph, s.ost)); Y.g.position.set(0, X.POL + ph + Y.boy / 2 + 0.02, 0.1); g.add(Y.g); O.g.position.set(0, X.POL + ph + Y.boy + 1.62, -0.6); g.add(O.g);
  return { g, at: (t) => { const k = pr(t - t0, 6); O.g.scale.setScalar(1.28 * Math.max(0.001, k)); O.g.rotation.y = (1 - k) * -4.2 + Math.sin((t - q.a) * 0.9) * 0.28; O.at?.(t); kir(Y, 'tik', t, t0 + 0.1, 0.022); }, tez: (t) => (ichida(t, t0, 0.9) ? 4 : 0) };
}

async function sham(X, s, q) { // Apexory: 3D sham grafik, darajalar bilan
  const g = G(), n = s.shamlar?.length || 11, r = X.r, t0 = kirish(q); let v = 0.32; const Q = s.shamlar || Array.from({ length: n }, (_, i) => { const yo = (s.yonalish === 'past' ? -1 : 1), o = v, d = (r() < 0.7 ? 1 : -0.6) * yo * (0.05 + 0.07 * r()); v = clamp(v + d, 0.08, 0.95); return [o, Math.max(o, v) + 0.03 + r() * 0.05, Math.min(o, v) - 0.03 - r() * 0.05, v]; });
  const [lo, hi] = s.chegara || [Math.min(...Q.map((z) => z[2])), Math.max(...Q.map((z) => z[1]))], y = (p) => X.POL + 0.3 + (p - lo) / (hi - lo) * 3.1, w = 3.9 / n, ys = X.M('#22C27A', { roughness: 0.28, clearcoat: 0.9 }), qz = X.M('#F0476A', { roughness: 0.28, clearcoat: 0.9 });
  const P = Q.map(([o, h, l, c], i) => { const m = c >= o ? ys : qz, k = G(), a = X.plita(w * 0.66, Math.max(0.12, Math.abs(y(c) - y(o))), 0.5, m, 0.07), f = X.plita(0.07, Math.max(0.2, y(h) - y(l)), 0.07, m, 0.03); a.position.y = (y(o) + y(c)) / 2; f.position.y = (y(h) + y(l)) / 2; k.add(a, f); k.position.x = -1.95 + w * (i + 0.5); g.add(k); return k; });
  let H0 = null; if (s.matn) { H0 = X.yozuv(s.matn, { bw: 4.0, bh: 1.2, maxS: 0.74, maxN: 2, depth: 0.2, bevel: 0.016 }); H0.g.position.set(0, y(hi) + 0.45 + H0.boy / 2, 0); g.add(H0.g); }
  const L = (s.darajalar || []).map((d, i) => { const m = X.M(d.tur === 'stop' ? '#F0476A' : d.tur === 'maqsad' ? '#22C27A' : X.b.g[0], { roughness: 0.35 }), o = G(), c = X.plita(4.3, 0.045, 0.045, m, 0.02), T = X.yozuv(d.matn, { bw: 1.7, bh: 0.34, maxS: 0.26, maxN: 1, depth: 0.05, bevel: 0.005, mat: X.mat.oq }), p = X.plita(T.eni + 0.34, 0.44, 0.16, m, 0.2); const x = -2.1 + (T.eni + 0.34) / 2; p.position.set(x, 0, 0.42); T.g.position.set(x, 0, 0.53); c.position.z = 0.36; o.add(c, p, T.g); o.position.y = y(lo + (hi - lo) * d.y); g.add(o); return { o, t: d.t ?? q.a + 0.9 + i * 0.35 }; });
  return { g, at: (t) => { P.forEach((k, i) => { const p = pr(t - t0 - 0.05 - i * 0.045, 9); k.scale.set(1, Math.max(0.001, p), 1); k.position.y = (1 - p) * X.POL; }); if (H0) kir(H0, 'chuqur', t, t0, 0.012); for (const l of L) { const p = pr(t - l.t, 8); l.o.visible = t > l.t; l.o.position.x = (1 - p) * -4.8; } }, tez: (t) => (ichida(t, t0, 1.1) || L.some((l) => ichida(t, l.t, 0.4)) ? 3 : 0) };
}

async function logo(X, s, q) {
  const g = G(), t0 = kirish(q), tx = await X.rasm(s.belgi || X.b.belgi), I = G(), w = 1.95, tana = X.plita(w, w, 0.34, X.M(X.b.g[0], { roughness: 0.25, clearcoat: 1 }), 0.46); I.add(tana);
  const a = w / 2 - 0.05, R = 0.42, sp = new THREE.Shape(); sp.moveTo(-a + R, -a); sp.lineTo(a - R, -a); sp.absarc(a - R, -a + R, R, -Math.PI / 2, 0); sp.lineTo(a, a - R); sp.absarc(a - R, a - R, R, 0, Math.PI / 2); sp.lineTo(-a + R, a); sp.absarc(-a + R, a - R, R, Math.PI / 2, Math.PI); sp.lineTo(-a, -a + R); sp.absarc(-a + R, -a + R, R, Math.PI, Math.PI * 1.5); const ge = new THREE.ShapeGeometry(sp, 20), p = ge.attributes.position, uv = ge.attributes.uv; for (let i = 0; i < p.count; i++) uv.setXY(i, (p.getX(i) + a) / (2 * a), (p.getY(i) + a) / (2 * a));
  for (const z of [1, -1]) { const m = new THREE.Mesh(ge, new THREE.MeshPhysicalMaterial({ map: tx, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.1 })); m.position.z = 0.176 * z; if (z < 0) m.rotation.y = Math.PI; I.add(m); }
  const Y = X.yozuv(s.matn || X.b.nom, { bw: 3.9, bh: 1.0, maxS: 0.92, maxN: 1, depth: 0.3, bevel: 0.022 }), hv = s.havola ?? X.b.havola; let H1 = null, y = X.POL + 0.12;
  if (hv) { const T = X.yozuv(hv, { bw: 3.2, bh: 0.46, maxS: 0.38, maxN: 1, depth: 0.06, bevel: 0.006, mat: X.mat.oq }); H1 = G(); const pl = X.plita(T.eni + 0.7, 0.74, 0.24, X.M('#ffffff', { vertexColors: true, roughness: 0.26, clearcoat: 0.9 }), 0.36); T.g.position.z = 0.15; H1.add(pl, T.g); H1.position.set(0, y + 0.37, 0.2); g.add(H1); y += 0.74 + 0.2; }
  if (X.S.app === 'apexory') { const V = X.yozuv('Savdo xavfli. Moliyaviy maslahat emas.', { bw: 4.1, bh: 0.24, maxS: 0.2, maxN: 1, depth: 0.03, bevel: 0.003 }); V.g.position.set(0, y + V.boy / 2, 0.1); g.add(V.g); y += V.boy + 0.1; }
  if (s.shior) { const Z = X.yozuv(s.shior, { bw: 3.8, bh: 0.7, maxS: 0.33, maxN: 2, depth: 0.08, bevel: 0.007 }); Z.g.position.set(0, y + Z.boy / 2, 0.1); g.add(Z.g); y += Z.boy + 0.08; }
  Y.g.position.set(0, y + Y.boy / 2, 0); y += Y.boy + 0.22; const ks = Math.min(1.12, (TEPA - y) / w); I.position.y = y + w * ks / 2; g.add(I, Y.g); const yig = (s.usul || ((X.S.urug || 0) % 2 ? 'yigil' : 'aylan')) === 'yigil', bo = yig ? bolaklar(X, g, w) : null;
  return { g, at: (t) => { const k = pr(t - t0, 5.5); if (yig) { const z = pr(t - t0 - 0.8, 10); I.visible = t > t0 + 0.8; I.scale.setScalar(ks * (0.82 + 0.18 * z)); bo(t, t0, 0, I.position.y, ks); } else { I.rotation.y = (1 - k) * -6.6; I.scale.setScalar(ks * Math.max(0.001, pr(t - t0, 8))); } kir(Y, 'tik', t, t0 + 0.2, 0.03); if (H1) { const z = pr(t - t0 - 0.55, 8); H1.visible = t > t0 + 0.55; H1.scale.setScalar(Math.max(0.001, z)); } }, tez: (t) => (ichida(t, t0, 1.0) ? 4 : 0) };
}

export const BLOK = { sarlavha, soz, savol, royxat, telefon, raqam, izoh, buyum, sham, logo, yol: (X, s, q) => yol(X, s, q, kir), dasta: (X, s, q) => dasta(X, s, q, kir, belgiCheck), yigil: (X, s, q) => yigil(X, s, q, telefon), kayfiyat: (X, s, q) => kayfiyat(X, s, q, kir) };
