// Seul, tun, yomg'ir: a narrow sign tower of two buildings, in metres. x along the facade, y up from the pavement, z out from the wall.
// Left column (x 0.2-3.9): 편의점, the question, 약국, 카페. Right column (x 4.5-8.2): 노래방, 치킨, IZOHGA YOZING. GO TOPIC on top.
import { tubeFromStrokes, hanzi, latin, latinWidth } from './lib.js';

export const GAS = {
  neon: [1.0, 0.11, 0.035], argon: [0.24, 0.46, 1.0],
  green: [0.22, 1.0, 0.36], white: [0.92, 0.9, 1.0], pink: [1.0, 0.24, 0.62], purple: [0.66, 0.28, 1.0],
  turq: [0.12, 0.95, 0.85], yellow: [1.0, 0.72, 0.16],
};
export const CLEAR = { neon: true, argon: true };
function T(strokes, gas, circ, opt = {}) { return tubeFromStrokes(strokes, { col: GAS[gas], coat: !CLEAR[gas], circ, gas, ...opt }); }
function tag(tubes, gas, circ) { for (const t of tubes) { t.col = GAS[gas]; t.coat = !CLEAR[gas]; t.circ = circ; t.gas = gas; } return tubes; }

export const COLX = { L: 2.05, R: 6.35 };
// id, column, base y, hangul, hangul gas, meaning, meaning gas, board colour, trim
export const SIGNS = [
  ['s1', 'L', 2.9, '편의점', 'green', "DO'KON", 'white', '#0b1f16', '#2c4a3c'],
  ['s2', 'R', 4.9, '노래방', 'pink', 'KARAOKE', 'turq', '#1a0a24', '#4a2a5a'],
  ['s3', 'L', 6.9, '약국', 'neon', 'DORIXONA', 'argon', '#0a1a14', '#2c4a3c'],
  ['s4', 'R', 8.9, '치킨', 'yellow', 'TOVUQ', 'pink', '#24120a', '#5a3a24'],
  ['s5', 'L', 10.9, '카페', 'turq', 'KAFE', 'pink', '#0a1626', '#2c4058'],
];

export function buildStreet(G) {
  const signs = [];
  for (const [id, col, base, ko, kg, en, eg, bc, tc] of SIGNS) {
    const cx = COLX[col], n = [...ko].length, s = n === 3 ? 0.8 : 0.9, gap = 0.12, w = n * s + (n - 1) * gap;
    const off = id === 's3' ? 0.42 : 0;              // the pharmacy keeps room for its green cross
    const x0 = cx - w / 2 + off, top = base + (n === 3 ? 1.36 : 1.42);
    const zh = [];
    [...ko].forEach((ch, i) => zh.push(...tag(hanzi(G, ch, x0 + i * (s + gap), top, s), kg, id + '.ko')));
    const eh = 0.2, ew = latinWidth(G, en, eh), ex = cx - ew / 2 + off;
    const lat = tag(latin(G, en, ex, base + 0.42, eh, { D: 0.012 }).tubes, eg, id + '.en');
    const extra = [];
    if (id === 's3') {        // green cross
      const c = [cx - 1.25, base + 0.78], a = 0.11, L = 0.36;
      const P = [[c[0] - a, c[1] + L], [c[0] + a, c[1] + L], [c[0] + a, c[1] + a], [c[0] + L, c[1] + a], [c[0] + L, c[1] - a], [c[0] + a, c[1] - a], [c[0] + a, c[1] - L],
        [c[0] - a, c[1] - L], [c[0] - a, c[1] - a], [c[0] - L, c[1] - a], [c[0] - L, c[1] + a], [c[0] - a, c[1] + a], [c[0] - a, c[1] + L - 0.02]];
      extra.push(T([P], 'green', 's3.ko', { fil: 0.02 }));
    }
    if (id === 's1' || id === 's4') {      // an inner border tube round the board
      const bx0 = cx - 1.78, bx1 = cx + 1.78, by0 = base + 0.08, by1 = base + 1.4;
      extra.push(T([[[bx0, by0 + 0.06], [bx0, by1], [bx1, by1], [bx1, by0], [bx0 + 0.06, by0]]], id === 's1' ? 'white' : 'pink', id + '.frame', { fil: 0.05, D: 0.011 }));
    }
    signs.push({ id, z: 0, backer: { x0: cx - 1.85, y0: base, x1: cx + 1.85, y1: base + 1.48, col: bc, trim: tc }, tubes: [...zh, ...lat, ...extra],
      ko: { text: ko, bb: [x0, top - s, x0 + w, top] }, en: { text: en, bb: [ex, base + 0.42 - eh, ex + ew, base + 0.42] }, cx, base, xf: [cx + (col === 'L' ? 1.95 : -1.95), base + 0.4] });
  }
  // the question, under the karaoke, over the convenience store
  {
    const txt = "O'QIY OLASIZMI?", eh = 0.24, ew = latinWidth(G, txt, eh), cx = COLX.L;
    const tubes = tag(latin(G, txt, cx - ew / 2, 5.13, eh, { D: 0.013 }).tubes, 'yellow', 'q.en');
    signs.push({ id: 'q', z: 0, backer: { x0: cx - 1.85, y0: 4.6, x1: cx + 1.85, y1: 5.3, col: '#101014', trim: '#3a3420' }, tubes, en: { text: txt, bb: [cx - ew / 2, 5.13 - eh, cx + ew / 2, 5.13] } });
  }
  // call to action beside the café
  {
    const txt = 'IZOHGA YOZING', eh = 0.24, ew = latinWidth(G, txt, eh), cx = COLX.R;
    const tubes = tag(latin(G, txt, cx - ew / 2, 11.62, eh, { D: 0.013 }).tubes, 'white', 'cta.en');
    const ar = T([[[cx - 0.35, 11.2], [cx, 10.98], [cx + 0.35, 11.2]]], 'white', 'cta.ar', { fil: 0.03, D: 0.012 });
    signs.push({ id: 'cta', z: 0, backer: { x0: cx - 1.85, y0: 10.85, x1: cx + 1.85, y1: 11.82, col: '#1a0a24', trim: '#4a2a5a' }, tubes: [...tubes, ar], en: { text: txt, bb: [cx - ew / 2, 11.62 - eh, cx + ew / 2, 11.62] } });
  }
  // GO TOPIC on the roofline
  {
    const txt = 'GO TOPIC', eh = 0.78, ew = latinWidth(G, txt, eh), cx = 4.2, top = 14.2;
    const tubes = tag(latin(G, txt, cx - ew / 2, top, eh, { D: 0.022 }).tubes, 'purple', 'go.en');
    const under = T([[[cx - ew / 2, top - eh - 0.2], [cx + ew / 2, top - eh - 0.2]]], 'pink', 'go.line', { D: 0.018 });
    signs.push({ id: 'go', z: 0, backer: { x0: cx - ew / 2 - 0.35, y0: top - eh - 0.42, x1: cx + ew / 2 + 0.35, y1: top + 0.25, col: '#120a1e', trim: '#3a2a4a' }, tubes: [...tubes, under],
      en: { text: txt, bb: [cx - ew / 2, top - eh, cx + ew / 2, top] } });
  }
  for (const sg of signs) sg.tubes.forEach(t => { if (t.z === undefined || t.z === 0.05) t.z = sg.z + 0.05; });
  return { signs, all: signs.flatMap(s => s.tubes) };
}

// buildings: [x0, x1, type (0 brick, 1 mosaic tile, 2 plaster), seed], tint (8 slots for the shader)
export const BUILDINGS = [
  [[-15, 0, 0, 2], [0.24, 0.14, 0.12]], [[0, 4.25, 1, 3], [0.36, 0.42, 0.42]], [[4.25, 8.45, 2, 4], [0.42, 0.38, 0.34]], [[8.45, 40, 0, 8], [0.22, 0.15, 0.13]],
  [[900, 901, 0, 1], [0, 0, 0]], [[902, 903, 0, 1], [0, 0, 0]], [[904, 905, 0, 1], [0, 0, 0]], [[906, 907, 0, 1], [0, 0, 0]],
];
// shopfronts: [x0, y0, x1, y1, kind, light colour]
export const FRONTS = [
  [0.25, 0.32, 2.7, 2.45, 'win', [0.42, 0.46, 0.46]], [2.85, 0.0, 3.9, 2.45, 'door', [0.4, 0.44, 0.44]],
  [4.6, 0.0, 5.6, 2.3, 'door', [0.22, 0.08, 0.26]], [5.8, 0.35, 8.1, 2.3, 'win', [0.14, 0.05, 0.18]],
  [-6.5, 0.0, -0.8, 2.4, 'shutter', null], [9.2, 0.0, 14.5, 2.4, 'shutter', null],
];
// upper windows: [x0, y0, x1, y1, lit colour | null]
export const UPPER = [];
for (const [a, b] of [[0.5, 1.8], [2.3, 3.6]]) for (const [y0, y1, lit] of [[5.65, 6.6, 1], [8.75, 10.25, 0], [12.65, 12.95, 2]]) UPPER.push([a, y0, b, y1, lit === 1 && a < 1 ? [0.3, 0.2, 0.1] : lit === 0 && a > 2 ? [0.12, 0.16, 0.2] : null]);
for (const [a, b] of [[4.8, 6.0], [6.7, 7.9]]) for (const [y0, y1, lit] of [[2.95, 4.5, 0], [6.75, 8.4, 1], [12.2, 12.9, 2]]) UPPER.push([a, y0, b, y1, lit === 1 && a > 6 ? [0.3, 0.18, 0.08] : lit === 0 && a < 6 ? [0.1, 0.14, 0.18] : null]);
for (let fl = 0; fl < 6; fl++) for (const x of [-4.6, -2.6, 9.8, 11.8, 13.8]) UPPER.push([x, 3.0 + fl * 2.0, x + 1.2, 4.2 + fl * 2.0, (fl * 3 + Math.round(x)) % 5 === 1 ? [0.28, 0.18, 0.09] : null]);
export const AC = [[3.3, 6.25], [5.3, 8.55], [0.8, 9.85], [7.6, 12.45]];
