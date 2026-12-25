// Bekatlar atrofidagi bezaklar: ilovaga xos hajmli harflar, sharlar, halqa/arka. Matn ustiga chiqmaydi — hammasi orqada yoki ikki yonda.
import { THREE, clamp, lerp, eo5, seg } from './lib/kadr.js';

export async function bezaklar(X, bek, { ORALIQ }) {
  const { r, sc, tun, osmon, b, POL } = X, H = [], D = [], harflar = [...b.harf], pick = () => harflar[Math.floor(r() * harflar.length)];
  const rang = (k) => (tun ? [b.gt[0], b.gt[1], X.ranglar[0]][k % 3] : osmon ? ['#ffffff', b.gt[1], b.gt[0]][k % 3] : [b.g[0], b.g[1], '#ffffff', b.gt[0], b.gt[1]][k % 5]);
  const qosh = (o, x, y, z, s, k) => { o.position.set(x, y, z); o.scale.setScalar(s); sc.add(o); H.push({ o, y, k: r() * 7, w: 0.35 + r() * 0.4, a: 0.05 + r() * 0.1, rx: (r() - 0.5) * 0.5, ry: (r() - 0.5) * 0.9, rz: (r() - 0.5) * 0.5, sx: x, tik: k }); return o; };
  const harf = (c, m) => { const geo = X.sh.geo(c, 0.42, 0.05, 8); if (!geo) return null; const g = new THREE.Group(), me = new THREE.Mesh(geo, m); me.castShadow = true; me.position.set(-X.sh.adv(c) / 2, -0.36, 0); g.add(me); return g; };
  const shar = (m) => { const s = new THREE.Mesh(new THREE.SphereGeometry(0.5, 40, 28), m); s.castShadow = true; return s; };
  const halqa = (m) => { const s = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.2, 24, 56), m); s.castShadow = true; return s; };
  const kapsula = (m) => { const s = new THREE.Mesh(new THREE.CapsuleGeometry(0.28, 0.6, 10, 28), m); s.castShadow = true; return s; };
  const par = (n) => X.M(n, { roughness: 0.42, clearcoat: 0.4 });

  for (const q of bek) {
    const x = q.x, kalit = q.i;
    // orqa dekor: disk, arka yoki pog'onalar — har bekatda boshqacha
    if (!osmon) {
      const tur = (q.i + (X.S.urug || 0)) % 3, rn = X.rangi(q.i + 2);
      if (tun) { // neon halqa
        const hl = new THREE.Mesh(new THREE.TorusGeometry(4.0, 0.05, 16, 140), new THREE.MeshBasicMaterial({ color: X.kol(b.gt[q.i % 2]).multiplyScalar(2.1) })); hl.position.set(x, 0.95, -5.2); sc.add(hl); D.push({ o: hl, x, neon: true, c: X.kol(b.gt[q.i % 2]) });
        const pl = new THREE.PointLight(b.gt[q.i % 2], 60, 26, 1.7); pl.position.set(x + (q.i % 2 ? -3.4 : 3.4), 2.4, -4.2); sc.add(pl); const p2 = new THREE.PointLight(b.gt[(q.i + 1) % 2], 26, 20, 1.8); p2.position.set(x + (q.i % 2 ? 4 : -4), 0.4, -1.5); sc.add(p2); q.chiroq = [pl, p2];
      } else if (tur === 0) { const m = new THREE.Mesh(new THREE.CylinderGeometry(3.3, 3.3, 0.5, 90), X.M(rn, { roughness: 0.8, clearcoat: 0 })); m.rotation.x = Math.PI / 2; m.position.set(x, 1.3, -6.4); m.castShadow = m.receiveShadow = true; sc.add(m); D.push({ o: m, x }); }
      else if (tur === 1) { const s = new THREE.Shape(), a = 2.75, bb = 1.7, ic = 1.95; s.moveTo(-a, 0); s.lineTo(-a, bb + 1); s.absarc(0, bb + 1, a, Math.PI, 0, true); s.lineTo(a, 0); s.lineTo(ic, 0); s.lineTo(ic, bb + 1); s.absarc(0, bb + 1, ic, 0, Math.PI, false); s.lineTo(-ic, 0); s.closePath(); const m = new THREE.Mesh(new THREE.ExtrudeGeometry(s, { depth: 0.8, bevelEnabled: true, bevelSize: 0.06, bevelThickness: 0.06, bevelSegments: 4, curveSegments: 40 }), X.M(rn, { roughness: 0.8, clearcoat: 0 })); m.position.set(x, POL, -6.6); m.castShadow = m.receiveShadow = true; sc.add(m); D.push({ o: m, x }); }
      else for (let i = 0; i < 3; i++) { const m = X.plita(1.7, 2.0 + i * 1.5, 1.4, X.M(X.rangi(q.i + 1 + i), { roughness: 0.8, clearcoat: 0 }), 0.12); m.position.set(x + (i - 1) * 2.1 * (q.i % 2 ? -1 : 1), POL + (2.0 + i * 1.5) / 2, -6.8); sc.add(m); D.push({ o: m, x }); }
    }
    // yon tomondagi hajmli harf va shakllar
    const S1 = kalit % 2 ? 1 : -1, z = (o) => o;
    const h1 = harf(pick(), par(rang(kalit))), h2 = harf(pick(), par(rang(kalit + 1))); if (h1) qosh(h1, x + S1 * 3.05, 2.9, -4.6, 1.8, 1); if (h2) qosh(h2, x - S1 * 3.35, 0.2, -4.4, 1.9, 1);
    qosh(shar(par(rang(kalit + 2))), x - S1 * 3.0, 4.15, -5.2, 1.15); qosh(kalit % 2 ? halqa(par(rang(kalit + 3))) : kapsula(par(rang(kalit + 3))), x + S1 * 2.7, -0.75, -2.6, 0.95);
    if (!osmon) { const yer = shar(par(rang(kalit + 1))); yer.position.set(x + S1 * 2.45, POL + 0.27, -1.7); yer.scale.setScalar(0.54); sc.add(yer); const y2 = shar(par(rang(kalit + 4))); y2.position.set(x - S1 * 2.35, POL + 0.14, -1.5); y2.scale.setScalar(0.28); sc.add(y2); }
    // bekatlar orasida kamera yonidan o'tadigan katta harflar (uchish paytida chuqurlik beradi)
    if (q.i + 1 < bek.length) for (let i = 0; i < 4; i++) { const c = harf(pick(), par(rang(i + kalit))); if (c) qosh(c, x + ORALIQ * (0.36 + 0.1 * i), [3.1, -0.6, 1.6, 3.9][i], [3.2, 1.2, -4.5, -2][i], [1.5, 1.3, 2.2, 1.6][i], 1); }
  }
  if (osmon) { // yumaloq 3D bulutlar
    const m = new THREE.MeshStandardMaterial({ color: '#ffffff', roughness: 1, emissive: X.kol(X.ranglar[1]), emissiveIntensity: 0.1 }), g = new THREE.SphereGeometry(1, 26, 18), n = bek.length * 46, im = new THREE.InstancedMesh(g, m, n), M4 = new THREE.Matrix4(), v = new THREE.Vector3(), qv = new THREE.Quaternion(), sv = new THREE.Vector3(); im.castShadow = im.receiveShadow = true;
    for (let i = 0; i < n; i++) { const k = Math.floor(i / 46), yon = i % 46; let x, y, z, s; if (yon < 30) { x = k * ORALIQ + (r() - 0.5) * ORALIQ * 1.15; z = -8 + r() * 11; s = 0.7 + r() * 1.25; y = POL - 0.35 - s * 0.55 - Math.max(0, z) * 0.22 + (z < -5 ? 0.7 : 0); } else { const u = (yon < 38 ? -1 : 1), a = r() * 6.28; x = k * ORALIQ + u * (3.6 + r() * 1.6) + Math.cos(a) * 0.9; y = (yon < 38 ? 2.7 : 0.9) + Math.sin(a) * 0.42; z = -7 - r() * 2; s = 0.55 + r() * 0.65; } sv.set(s * 1.25, s * 0.86, s); im.setMatrixAt(i, M4.compose(v.set(x, y, z), qv, sv)); } sc.add(im);
  }
  return { at(t, c) { for (const h of H) { const yaqin = Math.abs(h.sx - c.x) < ORALIQ * 1.5; h.o.visible = yaqin; if (!yaqin) continue; h.o.position.y = h.y + Math.sin(t * h.w + h.k) * h.a; h.o.rotation.set(h.rx + Math.sin(t * h.w * 0.8 + h.k) * 0.1, h.ry + t * 0.12 * (h.k > 3.5 ? 1 : -1), h.rz + Math.cos(t * h.w * 0.7 + h.k) * 0.08); }
    for (const d of D) { d.o.visible = Math.abs(d.x - c.x) < ORALIQ * 1.6; } for (const q of bek) if (q.chiroq) for (const l of q.chiroq) l.visible = Math.abs(q.x - c.x) < ORALIQ * 0.8; } };
}
