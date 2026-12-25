// Ilovaning haqiqiy ekranlari (telefon sahnasi uchun): node office/kino/ekran.mjs <gotopic|voila|safar> <ilova repo papkasi> [chiqish papkasi]
// Ilovani shu kompyuterda ishga tushiradi (dist/ tayyor bo'lishi kerak), namuna holat bilan sahifalarni ochib 780×1680 rasm oladi.
// Safar uchun 4-parametr — o'rganilayotgan til (de, en, ru, ja, pl, fr). Serverga kirilmaydi, hisob ochilmaydi. Raqamlar (XP, seriya) — namuna, foydalanuvchiniki emas.
import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { spawn } from 'node:child_process'; import { fileURLToPath } from 'node:url'; import { createRequire } from 'node:module';
const [app, repo, chiqArg, til = 'de'] = process.argv.slice(2), KINO = path.dirname(fileURLToPath(import.meta.url)), chiq = path.resolve(chiqArg || path.join(KINO, 'ekran', app)), R = path.resolve(repo);
const SAHIFA = { // nom: marshrut yoki [marshrut, bosiladigan yozuv]
  gotopic: { darslar: 'learn', mashq: 'practice', yozish: 'write', kitob: 'books', oyin: 'games', topik: 'topik', lugat: 'dict', profil: 'profile', ustoz: 'tutor' },
  voila: { darslar: 'learn', mashq: 'practice', lugat: 'dict', oyin: 'games', profil: 'profile', ustoz: 'tutor', turnir: 'leagues' },
  safar: { darslar: 'learn', sozlar: 'practice', gaplashish: 'tutor', lugat: 'dict', profil: 'profile' },
}[app]; if (!SAHIFA) { console.error('ilova: gotopic | voila | safar'); process.exit(2); }
let chromium; for (const b of [process.env.KINO_MODULES && path.join(process.env.KINO_MODULES, 'x.js'), import.meta.url].filter(Boolean)) { try { chromium = createRequire(b)('playwright').chromium; break; } catch { /* keyingisi */ } }
const PORT = String(8900 + Math.floor(Math.random() * 90)), data = fs.mkdtempSync(path.join(os.tmpdir(), 'ekran-'));
const srv = spawn(process.execPath, ['server/main.ts'], { cwd: R, env: { PATH: process.env.PATH, HOME: process.env.HOME, SALUT_DATA_DIR: data, SESSION_SECRET: 'x'.repeat(40), PORT }, stdio: 'ignore' }), U = `http://127.0.0.1:${PORT}`;
const kut = (ms) => new Promise((r) => setTimeout(r, ms)); let ok = false; for (let i = 0; i < 60 && !ok; i++) { ok = await fetch(U).then((r) => r.ok, () => false); if (!ok) await kut(300); }
if (!ok) { srv.kill(); console.error('ilova serveri ochilmadi'); process.exit(1); }
const kun = (n) => { const d = new Date(Date.now() - n * 864e5); return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`; };
const holat = { version: 1, name: 'Malika', onboarded: true, dailyGoal: 50, createdAt: Date.now() - 40 * 864e5, xp: 1840, gems: 420, hearts: 5, heartsUpdatedAt: Date.now(), streak: 12, longestStreak: 21, lastActiveDay: kun(0), streakFreezes: 2, xpByDay: Object.fromEntries([60, 85, 40, 120, 75, 95, 50].map((x, i) => [kun(i), x])), lessonsCompleted: 9, perfectLessons: 4, levelSeen: 99, streakGoal: 30, outfitsSeen: ['uniform', 'summer', 'hanbok', 'detective', 'winter', 'graduation', 'space', 'champion', 'royal'] };
const b = await chromium.launch(process.env.KINO_CHROME ? { executablePath: process.env.KINO_CHROME } : {}), c = await b.newContext({ viewport: { width: 390, height: 840 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true, locale: 'uz-UZ', reducedMotion: 'reduce', colorScheme: 'light' });
await c.addInitScript(([h, k, TK, til]) => {
  try { for (const q of ['salut.state.v1', `safar.state.${til}.v1`]) if (!localStorage.getItem(q)) localStorage.setItem(q, h); for (const a of ['gotopic', 'voila', 'safar', 'salut']) { localStorage.setItem(`${a}.introSeen`, '1'); localStorage.setItem(`${a}.lang`, 'uz'); localStorage.setItem(`${a}.ui`, 'uz'); } localStorage.setItem('lang', 'uz'); if (!localStorage.getItem(TK)) localStorage.setItem(TK, til); } catch { /* bo'sh */ }
  const yo = Storage.prototype.getItem; Storage.prototype.getItem = function (q) { return /\.(pal|mood|say)[.:]/.test(q) ? k : yo.call(this, q); }; // maskot gapi suratga tushmasin
}, [JSON.stringify(holat), kun(0), 'safar.target', til]);
fs.mkdirSync(chiq, { recursive: true }); let p = await c.newPage(), n = 0;
// Bir martalik tabrik oynalari (hafta yakuni, yil yakuni, yangi libos…) pastki menyuni yopib tursa — o'tkazib yuboriladi. Ketma-ket chiqadi, shuning uchun menyu ikki marta ochiq ko'ringuncha.
const ochiqmi = () => p.evaluate(() => !!document.elementFromPoint(195, 806)?.closest('nav,[class*="tabbar"],[class*="tab-bar"]'));
async function tozala(tinch = 1, marta = 8) {
  for (let i = 0, ok = 0; i < marta && ok < tinch; i++) {
    if (await ochiqmi()) { ok++; if (ok < tinch) await kut(1500); continue; } ok = 0;
    for (const y of [/^yopish$|^close$/i, /haftani boshlash/i, /^davom etish$/i, /^keyinroq$/i]) { const q = p.getByRole('button', { name: y }).last(); if (await q.isVisible().catch(() => false)) { await q.click({ timeout: 1500 }).catch(() => {}); break; } }
    await kut(900);
  }
}
await p.goto(`${U}/#/learn`); await kut(3500); await tozala(3, 14);
for (const [nom, yol] of Object.entries(SAHIFA)) {
  try {
    if (p.isClosed()) p = await c.newPage(); // og'ir sahifa (3D) yopilib qolsa — yangisi
    await p.goto(`${U}/#/${yol}`); await p.reload({ waitUntil: 'load' }); await kut(2600);
    await tozala(2);
    await p.addStyleTag({ content: '[class*="toast"],[class*="cookie"],[class*="pal-say"],[class*="install"]{display:none!important}' }); await kut(150);
    await p.screenshot({ path: path.join(chiq, nom + '.jpg'), type: 'jpeg', quality: 88 }); n++;
  } catch (e) { console.error(nom, String(e.message).split('\n')[0]); }
}
await b.close(); srv.kill(); fs.rmSync(data, { recursive: true, force: true }); console.log(`${app}: ${n}/${Object.keys(SAHIFA).length} ekran → ${chiq}`); process.exit(n ? 0 : 1);
