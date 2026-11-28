// Sahna kadrlarini render qiladi: node office/render.cjs <scene.html> <chiqish_papka> <davomiylik_s> <fps> [kadrlar_soni_preview]
// Sahna window.ready (Promise) va window.seek(t) beradi; hamma narsa faqat t dan hisoblanadi.
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const [html, out, durS, fpsS, previewS] = process.argv.slice(2);
  const dur = +durS, fps = +fpsS, preview = +(previewS || 0);
  fs.mkdirSync(out, {recursive: true});
  const times = preview
    ? Array.from({length: preview}, (_, i) => +(0.15 + i * (dur - 0.3) / (preview - 1)).toFixed(3))
    : Array.from({length: Math.round(dur * fps)}, (_, i) => i / fps);
  const browser = await chromium.launch();
  const workers = preview ? 1 : 4, errs = [];
  let next = 0;
  async function work() {
    const page = await browser.newPage({viewport: {width: 1080, height: 1920}});
    page.on('pageerror', e => errs.push(e.message));
    await page.goto('file://' + path.resolve(html));
    await page.evaluate(() => window.ready);
    while (next < times.length) {
      const k = next++;
      await page.evaluate(t => window.seek(t), times[k]);
      await page.screenshot({path: `${out}/${String(k).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 92});
    }
    await page.close();
  }
  await Promise.all(Array.from({length: workers}, work));
  await browser.close();
  if (errs.length) { console.error('Sahna xatolari:', [...new Set(errs)].slice(0, 5).join(' | ')); process.exit(2); }
  console.log(`${times.length} kadr tayyor`);
})().catch(e => { console.error(e.message); process.exit(1); });
