// Ofisning 3D studiyasi: ssenariy (kino.json) → uzluksiz 3D dunyo. Har sahna — dunyodagi bekat; kamera bekatdan bekatga uchadi.
// Hamma narsa faqat t dan hisoblanadi. Bekatda kamera va harflar qimirlamaydi (egasi: «harflar o'ynamasin»).
import { THREE, Kadr, W, H, clamp, lerp, seg, eo5, eio, ss, rng, SHOVQIN } from './lib/kadr.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Shrift, joyla, okina } from './lib/harf.js';
import { BREND, YASHIL, QIZIL } from './brend.js';
import { BLOK } from './bloklar.js';
import { bezaklar } from './bezak.js';

export const POL = -1.62, ORALIQ = 13, UZOQ = 16.4;
const kol = (h) => new THREE.Color(h);

export async function qur(S, { asos = '/' } = {}) {
  const b = BREND[S.app], muhit = S.muhit || 'studio', r = rng(S.urug || 7), D = S.duration, tun = muhit === 'tun', osmon = muhit === 'osmon';
  const sh = await Shrift.yukla(b.shrift.map((n) => `/kino/shrift/${n}.ttf`));
  const K = new Kadr({ fps: S.fps || 30, bloom: tun ? 0.6 : 0.16, chegara: tun ? 0.85 : 1.15, eks: tun ? 1.12 : 1.0, vinyet: tun ? 0.38 : 0.14, don: tun ? 0.022 : 0.012, toy: 1.06, fokus: 1.7 });
  const sc = new THREE.Scene(), cam = new THREE.PerspectiveCamera(27, W / H, 0.5, 140); K.f.yn.value = 0.5; K.f.uz.value = 140; K.f.fz.value = UZOQ;
  const ranglar = b[muhit === 'osmon' ? 'osmon' : muhit], rangi = (i) => kol(ranglar[(i + (S.rang || 0)) % ranglar.length]);

  // ---- yorug'lik
  const rig = new THREE.Scene(), panel = (w, h, c, k, p) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: kol(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(...p); m.lookAt(0, 0, 0); rig.add(m); };
  rig.add(new THREE.Mesh(new THREE.SphereGeometry(40, 24, 16), new THREE.MeshBasicMaterial({ color: kol(tun ? ranglar[0] : '#ffffff').multiplyScalar(tun ? 0.55 : 0.82), side: THREE.BackSide })));
  panel(14, 5, '#ffffff', tun ? 9 : 5, [-4, 13, 9]); panel(3, 16, tun ? b.gt[0] : '#ffffff', tun ? 7 : 3, [-15, 2, 5]); panel(3, 16, tun ? b.gt[1] : b.gt[1], tun ? 7 : 2, [15, 3, 3]); panel(20, 1.2, '#ffffff', tun ? 5 : 3, [2, -3, 16]);
  const pm = new THREE.PMREMGenerator(K.r); sc.environment = pm.fromScene(rig, 0.02).texture; sc.environmentIntensity = tun ? 0.62 : 0.56;
  const key = new THREE.DirectionalLight(tun ? '#ffffff' : '#fff4e6', tun ? 1.6 : 2.75), keyT = new THREE.Object3D(); key.target = keyT; key.castShadow = true; key.shadow.mapSize.set(2048, 2048); Object.assign(key.shadow.camera, { left: -8, right: 8, top: 8, bottom: -7, near: 1, far: 46 }); key.shadow.bias = -0.0006; key.shadow.normalBias = 0.035; key.shadow.radius = 5; sc.add(key, keyT); K.r.shadowMap.type = THREE.PCFShadowMap;

  // ---- materiallar
  const M = (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: 0.36, metalness: 0, clearcoat: 0.55, clearcoatRoughness: 0.22, ...o });
  const oqMatn = tun, mat = {
    matn: M(oqMatn ? '#ffffff' : b.ink, { roughness: oqMatn ? 0.5 : 0.3, ...(tun ? { emissive: kol(b.oq), emissiveIntensity: 0.2, clearcoat: 0.3 } : {}) }), ink: M(b.ink, { roughness: 0.3 }), oq: M('#ffffff', { roughness: 0.42 }), xira: M(kol(b.ink).lerp(kol('#ffffff'), 0.42)), xiraT: M(kol(b.oq).lerp(kol(ranglar[0]), 0.35)),
    grad: M('#ffffff', { vertexColors: true, roughness: tun ? 0.26 : 0.46, clearcoat: tun ? 0.9 : 0.3, ...(tun ? { emissive: kol(b.gt[1]), emissiveIntensity: 0.16 } : {}) }),
    plita: tun ? M(kol(ranglar[0]).lerp(kol('#ffffff'), 0.1), { roughness: 0.28, clearcoat: 0.8 }) : M('#ffffff', { roughness: 0.4 }), matnPl: null, matnPlX: null, togri: M(YASHIL, { roughness: 0.3 }), xato: M(QIZIL, { roughness: 0.3 }), oltin: M(b.oltin, { roughness: 0.24, metalness: 0.35, clearcoat: 1 }),
  };
  mat.matnPl = tun ? mat.oq : mat.ink; mat.matnPlX = tun ? mat.xiraT : mat.xira;
  const gradRang = (g, x0, x1, [a, c] = tun ? b.gt : b.g) => { const p = g.attributes.position, A = kol(a), C = kol(c), o = new Float32Array(p.count * 3), q = new THREE.Color(); for (let i = 0; i < p.count; i++) { q.copy(A).lerp(C, clamp((p.getX(i) - x0) / (x1 - x0 || 1))).toArray(o, i * 3); } g.setAttribute('color', new THREE.BufferAttribute(o, 3)); return g; };
  const kesh = new Map(), yuk = new THREE.TextureLoader();

  const X = { S, D, b, r, sh, sc, mat, M, kol, tun, osmon, muhit, POL, K, THREE, okina, gradRang, ranglar, rangi, RoundedBoxGeometry,
    /** Hajmli yozuv. Qaytadi: {g, harf:[{o, ...}], eni, boy, size}. O'rtasi (0,0). */
    yozuv(matn, { bw = 3.9, bh = 3, maxS = 1.2, maxN = 6, minN = 1, lh = 1.16, depth = 0.26, bevel = 0.02, mat: m = mat.matn, matUr = mat.grad, soya = true, seg: cs = 7 } = {}) {
      const J = joyla(sh, matn, bw, bh, { maxS, maxN, minN, lh }), g = new THREE.Group(), harf = [];
      for (const h of J.harf) {
        let geo = sh.geo(h.c, depth, bevel, cs); if (!geo) continue; const mm = h.ur ? matUr : m;
        if (mm.vertexColors) { geo = geo.clone(); gradRang(geo, (-J.eni / 2 - h.x) / h.s, (J.eni / 2 - h.x) / h.s); }
        const o = new THREE.Group(), me = new THREE.Mesh(geo, mm); me.castShadow = soya; me.receiveShadow = false; me.position.x = -h.e / 2; me.scale.setScalar(h.s); o.add(me); o.position.set(h.x + h.e / 2, h.y - 0.36 * h.s, 0); o.userData = { ...h, x0: o.position.x, y0: o.position.y, me }; g.add(o); harf.push(o);
      }
      return { g, harf, eni: J.eni, boy: J.boy, size: J.size, n: J.n, soz: J.soz };
    },
    plita(w, h, d, m = mat.plita, rad = 0.26) { const k = `${w}|${h}|${d}|${rad}|${m.vertexColors ? 1 : 0}`; let g = kesh.get(k); if (!g) { g = new RoundedBoxGeometry(w, h, d, 6, Math.min(rad, d / 2 * 0.98, w / 2, h / 2)); if (rad > d / 2) { const s = new THREE.Shape(), R = Math.min(rad, w / 2, h / 2), bv = Math.min(0.05, d * 0.3); const a = w / 2 - bv, e = h / 2 - bv, q = Math.max(0.01, R - bv); s.moveTo(-a + q, -e); s.lineTo(a - q, -e); s.absarc(a - q, -e + q, q, -Math.PI / 2, 0); s.lineTo(a, e - q); s.absarc(a - q, e - q, q, 0, Math.PI / 2); s.lineTo(-a + q, e); s.absarc(-a + q, e - q, q, Math.PI / 2, Math.PI); s.lineTo(-a, -e + q); s.absarc(-a + q, -e + q, q, Math.PI, Math.PI * 1.5); const nq = s.getPoints(18).filter((v, i, m) => !i || v.distanceTo(m[i - 1]) > 1e-4); while (nq.at(-1).distanceTo(nq[0]) < 1e-4) nq.pop(); /* takror nuqta burchakni kemtik qiladi */ g = new THREE.ExtrudeGeometry(new THREE.Shape(nq), { depth: d - bv * 2, bevelEnabled: true, bevelThickness: bv, bevelSize: bv, bevelSegments: 4, curveSegments: 18 }); g.translate(0, 0, -d / 2 + bv); } if (m.vertexColors) gradRang(g, -w / 2, w / 2); kesh.set(k, g); } const o = new THREE.Mesh(g, m); o.castShadow = o.receiveShadow = true; return o; },
    async rasm(u) { const t = await yuk.loadAsync(u.startsWith('/') ? u : asos + u); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; return t; },
  };

  // ---- bekatlar
  const N = S.sahnalar.length, bek = S.sahnalar.map((s, i) => ({ s, i, a: s.t, z: i + 1 < N ? S.sahnalar[i + 1].t : D, x: i * ORALIQ, yaw: (i % 2 ? 1 : -1) * (0.07 + 0.07 * r()), bal: (r() - 0.5) * 0.3 }));
  for (const q of bek) {
    const g = new THREE.Group(); g.position.set(q.x, 0, 0); g.rotation.y = q.yaw; sc.add(g); q.g = g; const f = BLOK[q.s.tur]; if (!f) throw new Error('sahna turi noma\'lum: ' + q.s.tur);
    q.blok = await f(X, q.s, q); g.add(q.blok.g);
  }

  // ---- muhit
  const x0 = -34, x1 = (N - 1) * ORALIQ + 34; let fon = null;
  if (!osmon) {
    const pf = []; pf.push([26, POL]); pf.push([-9, POL]); for (let i = 1; i <= 12; i++) { const a = i / 12 * Math.PI / 2; pf.push([-9 - 6 * Math.sin(a), POL + 6 * (1 - Math.cos(a))]); } pf.push([-15, 30]);
    const nx = (N + 6) * 14, pos = [], cl = [], idx = [], m = pf.length; for (let i = 0; i <= nx; i++) { const x = lerp(x0, x1, i / nx), f = x / ORALIQ, k = Math.floor(f), c = rangi(Math.max(0, k + N * 5)).lerp(rangi(Math.max(0, k + 1 + N * 5)), ss(clamp(f - k))); for (const [z, y] of pf) { pos.push(x, y, z); const q = c.clone().multiplyScalar(tun ? lerp(1, 0.55, clamp((y - POL) / 16)) : lerp(1, 0.94, clamp((y - POL) / 14))); cl.push(q.r, q.g, q.b); } }
    for (let i = 0; i < nx; i++) for (let j = 0; j < m - 1; j++) { const a = i * m + j, c = a + m; idx.push(a, c, a + 1, a + 1, c, c + 1); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(cl, 3)); g.setIndex(idx); g.computeVertexNormals();
    fon = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: tun ? 0.52 : 0.92, metalness: tun ? 0.1 : 0, side: THREE.DoubleSide })); fon.receiveShadow = true; sc.add(fon); sc.background = rangi(N * 5).multiplyScalar(tun ? 0.5 : 1);
  } else {
    const u = { c0: { value: kol(ranglar[0]) }, c1: { value: kol(ranglar[1]) }, c2: { value: kol(ranglar[2]) }, tt: { value: 0 } };
    fon = new THREE.Mesh(new THREE.SphereGeometry(110, 40, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, uniforms: u, vertexShader: 'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}', fragmentShader: `varying vec3 p;uniform vec3 c0,c1,c2;uniform float tt;${SHOVQIN}void main(){vec3 d=normalize(p);float h=clamp(d.y*2.3+.42,0.,1.);vec3 c=mix(c2,c1,smoothstep(0.,.5,h));c=mix(c,c0,smoothstep(.45,1.,h));vec2 q=vec2(atan(d.x,-d.z)*3.,d.y*7.);float f=smoothstep(.45,.85,fbm(q*vec2(1.,1.6)+vec2(tt*.02,0.)));c=mix(c,vec3(1.),f*.5*smoothstep(1.,.2,h));gl_FragColor=vec4(c,1.);}` })); fon.onBeforeRender = () => {}; sc.add(fon); fon.userData.u = u;
  }
  const bz = await bezaklar(X, bek, { ORALIQ, x0, x1 });

  // ---- kamera
  const poz = (q) => ({ x: q.x, y: 0.42 + q.bal, yaw: q.yaw, d: UZOQ, p: -0.03 });
  const KIR = 0.42, CHIQ = 0.4;
  const kamera = (t) => {
    let i = 0; while (i + 1 < N && t >= bek[i + 1].a - KIR) i++; const q = bek[i], P = poz(q); let o = { ...P }, roll = 0, fov = 27, tz = 0;
    if (i > 0 && t < q.a + CHIQ) { const A = poz(bek[i - 1]), x = seg(t, q.a - KIR, q.a + CHIQ), e = eio(x), y = Math.sin(Math.PI * e), s = i % 2 ? 1 : -1; o = { x: lerp(A.x, P.x, e), y: lerp(A.y, P.y, e) + y * 0.9, yaw: lerp(A.yaw, P.yaw, e) - y * 0.2 * s, d: UZOQ + y * 2.6, p: lerp(A.p, P.p, e) - y * 0.035 }; roll = y * 0.035 * s; fov = 27 + y * 6; tz = y; }
    if (i === 0) { const e = eo5(seg(t, 0, 0.75)); o.d = lerp(UZOQ + 3.4, UZOQ, e); o.yaw = lerp(P.yaw + 0.3, P.yaw, e); tz = 1 - e; }
    if (S.sahnalar[N - 1].tur === 'logo' && i === N - 1) o.d += 0;
    return { ...o, roll, fov, tz, i };
  };
  const qoy = (t, j) => { const c = kamera(t), sy = Math.sin(c.yaw), cy = Math.cos(c.yaw); cam.fov = c.fov; cam.position.set(c.x + sy * c.d * Math.cos(c.p), c.y - Math.sin(c.p) * c.d, cy * c.d * Math.cos(c.p)); cam.up.set(Math.sin(c.roll), Math.cos(c.roll), 0); cam.lookAt(c.x, c.y, 0); cam.setViewOffset(W, H, j[0], j[1], W, H); cam.updateProjectionMatrix(); keyT.position.set(c.x, 0, 0); key.position.set(c.x - 6.5, 12, 11); return c; };
  const v0 = new THREE.Vector3(), siljish = (t) => { const q = kamera(t), o = []; for (const s of [-0.5, 0.5]) { qoy(Math.max(0, t + s / K.fps), [0, 0]); cam.updateMatrixWorld(); v0.set(q.x, 0, 0).project(cam); o.push(v0.x * W / 2, v0.y * H / 2); } return Math.hypot(o[2] - o[0], o[3] - o[1]) + 26 * q.tz; };

  const chizKadr = (t) => {
    const c = kamera(t), tez = siljish(t), ich = Math.max(...bek.map((q) => (Math.abs(q.i - c.i) < 2 && q.blok.tez ? q.blok.tez(t) : 0))), n = clamp(Math.ceil(Math.max(tez / 11, ich)), 1, S.namuna || 11);
    K.chiz(t, n, (s, target, j) => {
      const k = qoy(s, j); K.f.fz.value = k.d;
      for (const q of bek) { q.g.visible = Math.abs(q.x - k.x) < ORALIQ * 1.6; if (q.g.visible) q.blok.at?.(s, q); }
      bz.at(s, k); if (fon.userData.u) { fon.userData.u.tt.value = s; fon.position.copy(cam.position); } sc.environmentRotation.y = -0.35 + s * 0.16;
      K.r.setRenderTarget(target); K.r.render(sc, cam);
    });
    return n;
  };
  return { D, X, bek, kadr: chizKadr, kamera };
}
