// Yangi sahna usullari (egasi 2027-01-01 yuborgan namunalardan: status-videos/docs/motion-vexio-usullari.md). Faqat usul olingan, shakllar o'zimizniki.
// Har biri bloklar.js dagidek {g, at(t), tez(t)} qaytaradi, hammasi faqat t dan hisoblanadi.
import { THREE, clamp, lerp, seg, eio, eio3, pr, SHOVQIN } from './lib/kadr.js';

const G = () => new THREE.Group(), TEPA = 3.2;
const ichida = (t, a, d) => (t > a && t < a + d ? 1 : 0), kirish = (q) => (q.i === 0 ? -1.5 : q.a - 0.12);
const gradM = (X) => X.M('#ffffff', { vertexColors: true, roughness: 0.28, clearcoat: 0.8 });
/** Yozuvli kichik plita (chip). */
function chip(X, matn, { bw = 1.7, s = 0.3, m = gradM(X), mt = X.mat.oq } = {}) {
  const o = G(), T = X.yozuv(matn, { bw, bh: s * 1.3, maxS: s, maxN: 1, depth: 0.05, bevel: 0.005, mat: mt }), e = T.eni + s * 1.5; T.g.position.z = 0.12; o.add(X.plita(e, s * 1.95, 0.2, m, s * 0.9), T.g); o.userData.e = e; return o;
}
const sarlavhaUst = (X, g, matn, y, bh = 1.0) => { if (!matn) return null; const H = X.yozuv(matn, { bw: 4.0, bh, maxS: 0.66, maxN: 2, depth: 0.2, bevel: 0.016 }); H.g.position.set(0, y + H.boy / 2, 0); g.add(H.g); return H; };

/** 3D xarita: yo'l chizilib boradi, nuqtalar yonadi, xarita tik holatdan yotib boradi, oxirida belgi qo'nadi. */
export async function yol(X, s, q, kir) {
  const g = G(), t0 = kirish(q), n = s.nuqtalar.length, eni = 4.1, boy = 4.3, xar = G(), r = X.r, tun = X.tun;
  const tag = X.plita(eni, boy, 0.24, tun ? X.M(X.kol(X.ranglar[0]).lerp(X.kol('#ffffff'), 0.07), { roughness: 0.95, clearcoat: 0 }) : X.mat.plita, 0.4); xar.add(tag); xar.position.set(0, X.POL + (s.matn ? 1.66 : 2.1), 0); xar.scale.setScalar(s.matn ? 0.9 : 1); g.add(xar);
  const J = s.nuqtalar.map((z, i) => new THREE.Vector3((i % 2 ? 1 : -1) * 1.12, lerp(-1.62, 1.35, n > 1 ? i / (n - 1) : 0), 0.24));
  const egri = new THREE.CatmullRomCurve3(J.flatMap((p, i) => (i ? [new THREE.Vector3((J[i - 1].x + p.x) / 2, (J[i - 1].y + p.y) / 2 - 0.12, 0.24), p] : [p])), false, 'catmullrom', 0.6);
  const yoli = (rad, m, z) => { const T = new THREE.Mesh(new THREE.TubeGeometry(egri, 240, rad, 12), m); T.position.z = z; xar.add(T); return T; };
  yoli(0.05, tun ? X.M(X.kol(X.ranglar[0]).lerp(X.kol('#ffffff'), 0.3)) : X.M(X.ranglar[3] || '#dddddd', { roughness: 0.7 }), -0.06);
  const nur = X.kol(tun ? X.b.gt[1] : X.b.g[0]), chiz = yoli(0.095, tun ? new THREE.MeshBasicMaterial({ color: nur.clone().multiplyScalar(1.9) }) : X.M(nur, { roughness: 0.25 }), 0);
  // binolar: yo'ldan uzoqroqda
  const namuna = egri.getPoints(60); for (let i = 0, k = 0; i < 160 && k < 46; i++) { const x = (r() - 0.5) * (eni - 0.5), y = (r() - 0.5) * (boy - 0.5); if (namuna.some((p) => Math.hypot(p.x - x, p.y - y) < 0.36)) continue; const h = 0.08 + r() * r() * 0.5, w = 0.16 + r() * 0.16, b = X.plita(w, 0.16 + r() * 0.16, h, X.M(X.kol(X.ranglar[k % X.ranglar.length]).lerp(X.kol('#ffffff'), tun ? 0.16 : 0.25), { roughness: 0.6 }), 0.03); b.position.set(x, y, 0.12 + h / 2); xar.add(b); k++; }
  const bosh = new THREE.Mesh(new THREE.SphereGeometry(0.17, 32, 20), tun ? new THREE.MeshBasicMaterial({ color: X.kol('#ffffff').multiplyScalar(1.7) }) : X.mat.oltin); bosh.castShadow = true; xar.add(bosh);
  const a0 = q.a + 0.45, a1 = s.nuqtalar[n - 1].t ?? Math.max(a0 + 0.8, q.z - 1.3), P = s.nuqtalar.map((z, i) => {
    const o = G(), oxir = i === n - 1, c = chip(X, z.matn, { bw: 2.3, s: 0.33, m: oxir ? X.mat.togri : gradM(X) }), d = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.2, 0.1, 40), oxir ? X.mat.togri : X.mat.oltin); d.rotation.x = Math.PI / 2; d.position.copy(J[i]).setZ(0.2); xar.add(d);
    o.add(c); o.position.set(clamp(J[i].x, -eni / 2 + c.userData.e / 2 - 0.02, eni / 2 - c.userData.e / 2 + 0.02), J[i].y + 0.44, 0.62); xar.add(o); return { o, d, t: z.t ?? lerp(a0, a1, n > 1 ? i / (n - 1) : 1) };
  });
  const H = sarlavhaUst(X, g, s.matn, X.POL + 3.82, 0.95);
  const u = (t) => { let k = 0; for (let i = 1; i < n; i++) k = t >= P[i - 1].t ? (i - 1 + eio3(seg(t, P[i - 1].t, P[i].t))) / (n - 1) : k; return n > 1 ? clamp(k) : seg(t, a0, a1); };
  return { g, at: (t) => { const k = pr(t - t0, 6), e = eio(seg(t, q.a + 0.1, a1)), v = u(t); xar.rotation.set(lerp(-0.06, -0.62, e) - (1 - k) * 0.9, 0, lerp(0.07, -0.05, e)); xar.position.y = X.POL + (s.matn ? 1.66 : 2.1) - (1 - k) * 4.4; chiz.geometry.setDrawRange(0, Math.round(v * 240) * 12 * 6); egri.getPoint(v, bosh.position); bosh.position.z += 0.12; if (H) kir(H, 'chuqur', t, t0, 0.012);
    for (const p of P) { const z = pr(t - p.t, 9); p.o.visible = t > p.t; p.o.scale.setScalar(Math.max(0.001, z)); p.o.rotation.x = -xar.rotation.x; p.d.scale.setScalar(0.7 + 0.3 * z); } }, tez: (t) => (ichida(t, t0, 0.9) ? 4 : P.some((p) => ichida(t, p.t, 0.35)) ? 3 : 0) };
}

/** Kartalar dastasi: taxlangan kartalar yoyiladi, keyin bittasi oldinga chiqib aylanadi va belgi oladi. */
export async function dasta(X, s, q, kir, belgi) {
  const g = G(), n = s.kartalar.length, t0 = kirish(q), w = 3.5, h = 1.95, oc = s.ochil ?? q.z - 1.5, T = s.tanla ?? n - 1, qad = Math.min(0.74, 2.0 / Math.max(1, n - 1)), y0 = X.POL + 0.14 + h / 2;
  const P = s.kartalar.map((m, i) => { const o = G(), yuz = (tanlangan) => { const o = G(), mm = tanlangan ? gradM(X) : X.tun ? X.mat.plita : X.M(X.kol(X.ranglar[i % X.ranglar.length]).lerp(X.kol('#ffffff'), 0.5), { roughness: 0.4 }), mt = tanlangan ? X.mat.oq : X.mat.matnPl, A = X.yozuv(m, { bw: 2.25, bh: 0.5, maxS: 0.42, maxN: 1, depth: 0.06, bevel: 0.006, mat: mt }); o.add(X.plita(w, h, 0.14, mm, 0.3)); A.g.position.set(-w / 2 + 0.3 + A.eni / 2, h / 2 - 0.4, 0.1); o.add(A.g);
    const c = X.plita(0.46, 0.34, 0.05, X.mat.oltin, 0.08); c.position.set(w / 2 - 0.5, h / 2 - 0.4, 0.08); o.add(c); for (let k = 0; k < 2; k++) { const l = X.plita(k ? 0.9 : 1.7, 0.1, 0.03, tanlangan ? X.mat.oq : X.mat.matnPlX, 0.05); l.position.set(-w / 2 + 0.3 + (k ? 0.45 : 0.85), -h / 2 + 0.52 - k * 0.22, 0.08); o.add(l); }
    return o; }; const A0 = yuz(false), A1 = i === T ? yuz(true) : null; o.add(A0); if (A1) { A1.visible = false; o.add(A1); } // javob aylangandan keyin rangga kiradi
    let b = null; if (A1) { b = G(); b.add(X.plita(0.78, 0.78, 0.16, X.mat.togri, 0.39)); const z = belgi(X, X.mat.oq); z.position.z = 0.14; b.add(z); b.position.set(w / 2 - 0.5, -h / 2 + 0.46, 0.2); o.add(b); } g.add(o); return { o, b, A0, A1, y: y0 + (n - 1 - i) * qad, z: i * 0.24 - 0.5 }; });
  const H = sarlavhaUst(X, g, s.matn, y0 + (n - 1) * qad + h / 2 + 0.22, TEPA - (y0 + (n - 1) * qad + h / 2 + 0.22) > 0.7 ? 1.0 : 0.72), my = y0 + (n - 1) * qad / 2;
  return { g, at: (t) => { const f = eio(seg(t, oc, oc + 0.7)); P.forEach((p, i) => { const k = pr(t - t0, 7), e = pr(t - t0 - 0.3 - i * 0.07, 7), tan = i === T; p.o.position.set(0, lerp(my, p.y, e) - (1 - k) * 5 - (tan ? 0 : f * 0.25), p.z + (tan ? f * 2.1 : -f * 1.1)); p.o.rotation.set(lerp(-0.1, -0.16, e), tan ? f * Math.PI * 2 : 0, lerp((i - n / 2) * 0.09, 0, e)); if (tan) { p.o.position.y = lerp(p.o.position.y, my, f); p.A1.visible = f >= 0.25; p.A0.visible = f < 0.25; p.b.visible = t > oc + 0.62; p.b.scale.setScalar(Math.max(0.001, pr(t - oc - 0.62, 11))); } }); if (H) kir(H, 'chuqur', t, t0, 0.012); }, tez: (t) => (ichida(t, oc, 0.7) ? 9 : ichida(t, t0, 1.1) ? 4 : 0) };
}

/** Telefon atrofidagi so'zlar birma-bir ekranga yig'iladi. */
export async function yigil(X, s, q, telefon) {
  const B = await telefon(X, { ...s, chip: [] }, q), t0 = kirish(q), m = s.sozlar, joy = [[-1.2, 1.35], [1.15, 0.95], [-1.15, 0.1], [1.2, -0.3], [-1.1, -1.0], [1.05, -1.25]], by = 0.3, d = Math.min(0.42, (q.z - q.a - 2.6) / m.length);
  const P = m.map((z, i) => { const o = chip(X, z, { bw: 1.6, s: 0.34, m: i % 2 ? X.mat.plita : gradM(X), mt: i % 2 ? X.mat.matnPl : X.mat.oq }), e = o.userData.e / 2; o.position.x = 0; B.g.add(o); return { o, x: clamp(joy[i][0], -2.08 + e, 2.08 - e), y: by + joy[i][1], t: q.a + 1.9 + i * Math.max(0.2, d) }; });
  return { g: B.g, at: (t) => { B.at(t); P.forEach((p, i) => { const k = pr(t - t0 - 0.35 - i * 0.09, 8), f = eio3(seg(t, p.t, p.t + 0.6)), a = f * 2.4 * (i % 2 ? 1 : -1); p.o.visible = k > 0.01 && f < 0.995; const x = p.x * (1 - f), y = (p.y - by) * (1 - f); p.o.position.set(x * Math.cos(a) - y * Math.sin(a) * 0.6, by + y * Math.cos(a) + x * Math.sin(a) * 0.6, lerp(-3 * (1 - k) + 1.05, 0.22, f)); p.o.scale.setScalar(Math.max(0.001, k * (1 - f * 0.86))); p.o.rotation.z = (i % 2 ? -1 : 1) * 0.06 * (1 - f); }); }, tez: (t) => Math.max(B.tez(t), P.some((p) => ichida(t, p.t, 0.6)) ? 5 : 0) };
}

/** Osmon kayfiyati: bitta deraza, ichida kun → yomg'ir → shom → tun; ostidagi yozuv har holatda ag'dariladi. */
const OB = { kun: [['#3E9BFF', '#BFE3FF'], 1, 0, 0, '#FFE28A'], yomgir: [['#4A5A78', '#9FB0C8'], 0, 1, 0, '#DDE6F2'], shom: [['#5B3FA8', '#FF9E6B'], 0.9, 0, 0.12, '#FFC46B'], tun: [['#0B1038', '#33407F'], 0.55, 0, 1, '#F4F0FF'] };
export const OBHAVO = Object.keys(OB);
export async function kayfiyat(X, s, q, kir) {
  const g = G(), t0 = kirish(q), n = s.holatlar.length, w = 3.95, h = s.matn ? 2.75 : 3.3, yk = X.POL + 0.16 + 0.55, yd = yk + 0.55 + 0.16 + h / 2, V = (c) => X.kol(c), dv = (q.z - q.a) / n;
  const L = s.holatlar.map((z, i) => ({ ...z, t: z.t ?? q.a + i * dv, p: OB[z.ob] })), rama = X.plita(w + 0.16, h + 0.16, 0.3, X.mat.plita, 0.4); rama.position.set(0, yd, -0.08); g.add(rama);
  const u = { a1: { value: V(L[0].p[0][0]) }, a2: { value: V(L[0].p[0][1]) }, qu: { value: new THREE.Vector4() }, qr: { value: V('#fff') }, tt: { value: 0 }, gy: { value: 0.5 } };
  const osm = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.ShaderMaterial({ transparent: true, uniforms: u, vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec2 v;uniform vec3 a1,a2,qr;uniform vec4 qu;uniform float tt,gy;${SHOVQIN}
    void main(){vec2 S=vec2(${w.toFixed(3)},${h.toFixed(3)}),p=(v-.5)*S;vec2 d=abs(p)-S*.5+.32;float ch=length(max(d,0.))+min(max(d.x,d.y),0.)-.32;if(ch>0.)discard;
    vec3 c=mix(a2,a1,smoothstep(0.,1.,v.y));float l=length(p-vec2(.95,mix(-1.1,.55,gy)));
    vec2 gq=floor(p*9.),gf=fract(p*9.)-.5;float yl=step(.86,hs(gq))*smoothstep(.16,.02,length(gf))*(.55+.45*sin(tt*2.+hs(gq+3.)*40.));c+=yl*qu.z*smoothstep(.2,.6,v.y)*smoothstep(.42,.46,l);
    c+=qr*qu.x*(smoothstep(.43,.4,l)*.9+.34*exp(-l*1.9));
    float f=fbm(p*vec2(.9,1.7)+vec2(tt*.09,0.)),b=smoothstep(.42,.8,f)*smoothstep(.05,.5,v.y);c=mix(c,mix(vec3(1.),a2,.35),b*mix(.75,.25,qu.z));
    vec2 y=vec2(p.x*13.+p.y*1.6,p.y*1.5+tt*6.);float yo=hs(floor(y));c+=qu.y*.5*step(.62,yo)*smoothstep(.1,.0,abs(fract(y.x)-.5))*smoothstep(.0,.5,fract(y.y));
    for(int k=0;k<2;k++){float kk=float(k),n=5.-1.6*kk,bi=floor(p.x*n+kk*.4),bx=fract(p.x*n+kk*.4),by=(k==0?.2:.07)+.22*hs(vec2(bi,kk+3.));float ic=step(v.y,by)*step(.04,bx)*step(bx,.96);vec3 dv=k==0?a1*.5+a2*.24:a1*.3+a2*.07;vec2 wq=vec2(bx*4.,v.y*26.),wf=fract(wq);float yn=step(.52,hs(floor(wq)+bi*7.+kk*31.))*step(.28,wf.x)*step(wf.x,.72)*step(.25,wf.y)*step(wf.y,.75)*step(v.y,by-.03)*step(.1,bx)*step(bx,.9);dv=mix(dv,vec3(1.,.78,.42),yn*clamp(1.-qu.x+qu.z*.7+qu.y*.3,.06,.9));c=mix(c,dv,ic);}gl_FragColor=vec4(c*c*.95+c*.05,1.);}` })); osm.position.set(0, yd, 0.085); g.add(osm);
  const kar = G(); kar.position.set(0, yk, 0.1); g.add(kar); const plit = X.plita(w + 0.1, 1.02, 0.26, gradM(X), 0.4); kar.add(plit); for (const z of L) { const Y = X.yozuv(z.matn, { bw: w - 0.6, bh: 0.8, maxS: 0.46, maxN: 2, depth: 0.07, bevel: 0.007, mat: X.mat.oq }); Y.g.position.z = 0.17; z.Y = Y; kar.add(Y.g); }
  const H = sarlavhaUst(X, g, s.matn, yd + h / 2 + 0.26, 0.9), A = new THREE.Color(), D = 0.7;
  return { g, at: (t) => { let i = 0; while (i + 1 < n && t >= L[i + 1].t) i++; const z = L[i], o = L[Math.max(0, i - 1)], k = i ? eio3(seg(t, z.t, z.t + D)) : 1; u.a1.value.copy(A.set(o.p[0][0])).lerp(A.set(z.p[0][0]), k); u.a2.value.copy(A.set(o.p[0][1])).lerp(A.set(z.p[0][1]), k); u.qr.value.copy(A.set(o.p[4])).lerp(A.set(z.p[4]), k); u.qu.value.set(lerp(o.p[1], z.p[1], k), lerp(o.p[2], z.p[2], k), lerp(o.p[3], z.p[3], k), 0); const bal = { kun: 1, yomgir: 0.9, shom: 0.25, tun: 0.95 }; u.gy.value = lerp(bal[o.ob], bal[z.ob], k); u.tt.value = t;
    const e = pr(t - t0, 7), f = i ? eio(seg(t, z.t, z.t + 0.5)) : 1; rama.position.z = -0.08 - (1 - e) * 11; osm.position.z = 0.085 - (1 - e) * 11; kar.position.y = yk - (1 - e) * 3; kar.rotation.x = f < 0.5 ? f * Math.PI : (f - 1) * Math.PI; L.forEach((x, j) => { x.Y.g.visible = f < 0.5 ? j === i - 1 : j === i; }); if (H) kir(H, 'chuqur', t, t0, 0.012); }, tez: (t) => (ichida(t, t0, 0.9) || L.some((z, j) => j && ichida(t, z.t, 0.5)) ? 5 : 0) };
}

/** Logo uchun: rangli bo'laklar har tomondan kelib ilova belgisiga yig'iladi. */
export function bolaklar(X, g, w) {
  const r = X.r, m = [X.M(X.b.g[0]), X.M(X.b.g[1]), X.mat.oltin, X.M(X.b.gt[0]), X.M(X.b.gt[1]), X.mat.oq], P = Array.from({ length: 16 }, (_, i) => { const s = 0.3 + r() * 0.3, o = X.plita(s, s, 0.16, m[i % 6], 0.11), a = i / 16 * Math.PI * 2 + r() * 0.3; g.add(o); return { o, a, R: 2.5 + r() * 1.3, x: ((i % 4) - 1.5) * w / 4, y: (Math.floor(i / 4) - 1.5) * w / 4, k: r() }; });
  return (t, t0, cx, cy, ks) => P.forEach((p, i) => { const k = pr(t - t0 + 0.1, 9), f = eio3(seg(t, t0 + 0.2 + p.k * 0.18, t0 + 0.82 + p.k * 0.1)), a = p.a + (1 - f) * 0.5 + f * 1.1; p.o.visible = k > 0.01 && t < t0 + 0.98; p.o.position.set(cx + lerp(Math.cos(a) * p.R * 0.62, p.x * ks, f), cy + lerp(Math.sin(a) * p.R * 0.55, p.y * ks, f), lerp(0.9, 0.1, f)); p.o.rotation.set((1 - f) * 2 * p.k, (1 - f) * 3, (1 - f) * (i % 2 ? 2 : -2)); p.o.scale.setScalar(Math.max(0.001, k)); });
}
