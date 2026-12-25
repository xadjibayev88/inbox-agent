// 3D harflar: istalgan til (lotin, kirill, hangul, kana). Belgilar kerak bo'lganda yasaladi, shriftlar zanjir bilan qidiriladi.
import * as THREE from 'three';
import opentype from 'three/addons/libs/opentype.module.js';
import { toCreasedNormals } from 'three/addons/utils/BufferGeometryUtils.js';

export const okina = (s) => String(s).replace(/([oOgG])['’`‘ʻ]/g, '$1‘').replace(/(\p{L})['`ʼ](?=\p{L})/gu, '$1’');

export class Shrift {
  constructor(f) { this.f = f; this.sh = new Map(); this.gk = new Map(); }
  static async yukla(urls) { return new Shrift(await Promise.all(urls.map(async (u) => { const r = await fetch(u); if (!r.ok) throw new Error('shrift yo\'q: ' + u); return opentype.parse(await r.arrayBuffer()); }))); }
  font(c) { return this.f.find((f) => f.charToGlyphIndex(c) > 0); }
  bormi(s) { return [...okina(s)].filter((c) => c.trim() && !this.font(c)); }
  adv(c) { const f = this.font(c) || this.f[0]; return c === ' ' ? 0.27 : (f.charToGlyph(c).advanceWidth || 0) / f.unitsPerEm; }
  kern(a, b) { const f = this.font(a); if (!f || f !== this.font(b)) return 0; return f.getKerningValue(f.charToGlyph(a), f.charToGlyph(b)) / f.unitsPerEm; }
  eni(s) { const q = [...s]; return q.reduce((x, c, i) => x + this.adv(c) + (i ? this.kern(q[i - 1], c) : 0), 0); }
  shakl(c) {
    if (this.sh.has(c)) return this.sh.get(c);
    const f = this.font(c); let out = [];
    if (f && c.trim()) {
      const k = 1 / f.unitsPerEm, p = new THREE.ShapePath();
      for (const q of f.charToGlyph(c).path.commands) {
        if (q.type === 'M') p.moveTo(q.x * k, q.y * k); else if (q.type === 'L') p.lineTo(q.x * k, q.y * k);
        else if (q.type === 'Q') p.quadraticCurveTo(q.x1 * k, q.y1 * k, q.x * k, q.y * k); else if (q.type === 'C') p.bezierCurveTo(q.x1 * k, q.y1 * k, q.x2 * k, q.y2 * k, q.x * k, q.y * k);
      }
      out = p.toShapes();
    }
    this.sh.set(c, out); return out;
  }
  /** 1 birlik o'lchamdagi hajmli harf (keshlanadi). depth va bevel — shrift o'lchamiga nisbatan. */
  geo(c, depth = 0.28, bevel = 0.022, seg = 7) {
    const k = `${c}|${depth}|${bevel}|${seg}`; if (this.gk.has(k)) return this.gk.get(k);
    const s = this.shakl(c); let g = null;
    if (s.length) {
      g = new THREE.ExtrudeGeometry(s, { depth, curveSegments: seg, bevelEnabled: bevel > 0, bevelThickness: bevel, bevelSize: bevel, bevelOffset: -bevel * 0.8, bevelSegments: bevel > 0.012 ? 3 : 1 });
      g.translate(0, 0, -depth / 2); if (bevel > 0.012) g = toCreasedNormals(g, 0.7);
    }
    this.gk.set(k, g); return g;
  }
}

/** So'zlarni eng katta o'lchamda bw × bh qutiga joylaydi. '*' bilan o'ralgan so'zlar — urg'u. */
export function joyla(sh, matn, bw, bh, { lh = 1.16, maxS = 9, maxN = 6, minN = 1 } = {}) {
  let ur = false; const soz = [];
  for (const q of okina(matn).split(/(\n|\s+)/)) {
    if (q === '\n') { if (soz.length) soz[soz.length - 1].br = true; continue; } if (!q.trim()) continue;
    let w = q; const bosh = w.startsWith('*'); if (bosh) { ur = true; w = w.slice(1); } const oxir = /\*[.,!?…:;)»”]*$/.test(w); w = w.replace(/\*/g, ''); soz.push({ w, ur, e: sh.eni(w) }); if (oxir) ur = false;
  }
  const sp = 0.27, L = (i, j) => soz.slice(i, j).reduce((a, b) => a + b.e, 0) + sp * (j - i - 1); let top = null; const majbur = soz.some((s, i) => s.br && i < soz.length - 1);
  const baho = (q) => { const eni = Math.max(...q.map(([a, b]) => L(a, b))), size = Math.min(bw / eni, bh / (q.length * lh), maxS); if (!top || size > top.size * 1.02) top = { size, q }; };
  if (majbur) { const q = []; let a = 0; soz.forEach((s, i) => { if (s.br || i === soz.length - 1) { q.push([a, i + 1]); a = i + 1; } }); baho(q); }
  else for (let n = minN; n <= Math.min(maxN, soz.length); n++) {
    const m = soz.length, B = Array.from({ length: n + 1 }, () => Array(m + 1).fill([1e9, 0])); B[0][0] = [0, 0];
    for (let k = 1; k <= n; k++) for (let j = k; j <= m; j++) for (let i = k - 1; i < j; i++) { const c = Math.max(B[k - 1][i][0], L(i, j)); if (c < B[k][j][0]) B[k][j] = [c, i]; }
    const q = []; for (let k = n, j = m; k > 0; k--) { const i = B[k][j][1]; q.unshift([i, j]); j = i; } baho(q);
  }
  const s = top.size, n = top.q.length, harf = [];
  top.q.forEach(([a, b], k) => { let x = -L(a, b) * s / 2; const y = ((n - 1) / 2 - k) * lh * s; for (let i = a; i < b; i++) { const q = [...soz[i].w]; q.forEach((c, j) => { if (j) x += sh.kern(q[j - 1], c) * s; harf.push({ c, x, y, s, ur: soz[i].ur, soz: i, qator: k, e: sh.adv(c) * s }); x += sh.adv(c) * s; }); x += sp * s; } });
  return { harf, size: s, n, eni: Math.max(...top.q.map(([a, b]) => L(a, b))) * s, boy: n * lh * s, soz: soz.length };
}
