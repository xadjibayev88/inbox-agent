// 3D studiya render: node office/kino/render.mjs <JOB papkasi> <chiqish.mp4 | papka> [--rasm 12 | --rasm 0.5,3,8] [--dan 0 --gacha 5 | --bolak 0 --jami 6] [--ishchi 2]
// --rasm: faqat kadrlar (kontakt varaq uchun). Aks holda ovozsiz mp4. Yo'llar kino.json ichida repo ildizidan (masalan apps/gotopic/public/...) yoki job papkasidan.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import os from 'node:os'; import { spawn, execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const A = process.argv.slice(2), opt = (k, d) => { const i = A.indexOf('--' + k); return i >= 0 ? A[i + 1] : d; };
const KINO = path.dirname(fileURLToPath(import.meta.url)), ROOT = path.resolve(KINO, '../..'), JOB = path.resolve(A[0]), chiq = path.resolve(A[1]), FF = process.env.FFMPEG || 'ffmpeg';
const NM = [process.env.KINO_MODULES, path.join(KINO, 'node_modules'), path.join(ROOT, 'node_modules')].filter(Boolean).find((p) => fs.existsSync(path.join(p, 'three'))); if (!NM) { console.error("three topilmadi: (cd office/kino && npm ci)"); process.exit(2); }
let chromium; for (const b of [path.join(NM, 'x.js'), import.meta.url, '/opt/node22/lib/x.js']) { try { chromium = createRequire(b)('playwright').chromium; break; } catch { /* keyingisi */ } }
const S = JSON.parse(fs.readFileSync(path.join(JOB, 'kino.json'), 'utf8')), fps = +opt('fps', S.fps || 30); S.fps = fps;
const wf = path.join(JOB, 'voice.words.json'); if (!S.subtitr && fs.existsSync(wf)) { const w = JSON.parse(fs.readFileSync(wf, 'utf8')); const q = (Array.isArray(w) ? w : w.words || []).map((x) => ({ w: x.w ?? x.word ?? x.text, a: +(x.a ?? x.start ?? x.t) + 0.1, b: x.b ?? x.end })).filter((x) => x.w && x.w !== '—'); S.subtitr = q.map((x, i) => ({ w: x.w, a: x.a, b: x.b != null ? +x.b + 0.1 : Math.min(q[i + 1]?.a ?? x.a + 0.5, x.a + 0.9) })); }
const MT = { '.js': 'text/javascript', '.mjs': 'text/javascript', '.html': 'text/html; charset=utf-8', '.json': 'application/json', '.ttf': 'font/ttf', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const srv = http.createServer((q, s) => {
  const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/ish.json') { s.writeHead(200, { 'content-type': 'application/json' }); return s.end(JSON.stringify(S)); }
  const nz = u.startsWith('/node_modules/') ? [[NM, u.slice(14)]] : u.startsWith('/kino/') ? [[KINO, u.slice(6)]] : [[JOB, u.slice(1)], [ROOT, u.slice(1)]];
  for (const [a, k] of nz) { const f = path.resolve(a, k); if (f.startsWith(path.resolve(a) + path.sep) && fs.existsSync(f) && fs.statSync(f).isFile()) { s.writeHead(200, { 'content-type': MT[path.extname(f).toLowerCase()] || 'application/octet-stream' }); return fs.createReadStream(f).pipe(s); } }
  s.writeHead(404); s.end();
});
await new Promise((r) => srv.listen(0, '127.0.0.1', r)); const U = `http://127.0.0.1:${srv.address().port}/kino/sahna.html`, ARG = ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-watchdog'];
async function sahifa() {
  const b = await chromium.launch({ args: ARG, ...(process.env.KINO_CHROME ? { executablePath: process.env.KINO_CHROME } : {}) }), p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.setDefaultTimeout(240000); let x = null; // GitHub mashinasida birinchi kadr (shaderlar yig'ilishi) 30 s dan oshadi
  p.on('pageerror', (e) => { x ??= e.message; }); p.on('console', (m) => { if (m.type() === 'error') x ??= m.text() + ' ' + (m.location()?.url || ''); }); await p.goto(U);
  await p.waitForFunction('window.READY===true', null, { timeout: 240000 }).catch(() => { throw new Error('sahna ochilmadi: ' + (x || 'vaqt tugadi')); }); return { b, p, x: () => x };
}
const t0 = Date.now(), sek = () => ((Date.now() - t0) / 1000).toFixed(1), D = S.duration;
if (opt('rasm')) {
  const q = opt('rasm'), T = q.includes(',') || q.includes('.') ? q.split(',').map(Number) : Array.from({ length: +q }, (_, i) => +(0.05 + i * (D - 0.25) / (+q - 1)).toFixed(3)), { b, p, x } = await sahifa(); fs.mkdirSync(chiq, { recursive: true });
  for (const [i, t] of T.entries()) { const s = Date.now(), n = await p.evaluate((z) => window.kadr(z), t); await p.screenshot({ path: path.join(chiq, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 }); console.log(`${t}s: ${Date.now() - s} ms, namuna ${n}`); }
  if (x()) console.error('XATO', x()); await b.close(); srv.close(); process.exit(x() ? 1 : 0);
}
const JK = Math.round(D * fps), JM = +opt('jami', 0), BL = +opt('bolak', 0), F0 = JM ? Math.floor(JK * BL / JM) : Math.round(+opt('dan', 0) * fps), N = (JM ? Math.floor(JK * (BL + 1) / JM) : Math.round(+opt('gacha', D) * fps)) - F0, IS = Math.min(+opt('ishchi', Math.max(1, Math.floor(os.cpus().length / 2))), N), per = Math.ceil(N / IS), TMP = fs.mkdtempSync(path.join(os.tmpdir(), 'kino-'));
await Promise.all(Array.from({ length: IS }, async (_, w) => {
  const a = w * per, z = Math.min(N, a + per); if (a >= z) return; const { b, p, x } = await sahifa();
  const ff = spawn(FF, ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-vf', 'scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', path.join(TMP, `b${w}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
  const tugadi = new Promise((r, e) => { ff.on('close', (c) => (c ? e(new Error('ffmpeg ' + c)) : r())); ff.on('error', e); });
  for (let f = a; f < z; f++) { await p.evaluate((t) => { window.kadr(t); }, (F0 + f) / fps); if (!ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 95 }))) await new Promise((r) => ff.stdin.once('drain', r)); if (f === a && x()) throw new Error('sahna xatosi: ' + x()); if ((f - a) % 60 === 0) console.log(`ishchi ${w}: ${f - a}/${z - a} ${sek()}s`); }
  ff.stdin.end(); await tugadi; await b.close();
}));
fs.writeFileSync(path.join(TMP, 'r.txt'), Array.from({ length: Math.ceil(N / per) }, (_, w) => `file 'b${w}.mp4'`).join('\n')); fs.mkdirSync(path.dirname(chiq), { recursive: true });
execFileSync(FF, ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(TMP, 'r.txt'), '-c', 'copy', chiq], { stdio: 'inherit' }); fs.rmSync(TMP, { recursive: true, force: true }); srv.close(); console.log(`tayyor ${chiq} ${N} kadr ${sek()}s`); process.exit(0);
