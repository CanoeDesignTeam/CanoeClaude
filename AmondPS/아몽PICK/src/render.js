// 사용법: node render.js [파일.html ...]  → ../아몽PICK_<이름>.png (1080×1350)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const files = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +(process.env.W||1080), height: +(process.env.H||1350) }, deviceScaleFactor: 1 });
  for (const f of files) {
    await p.goto('file://' + path.resolve(__dirname, f));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const out = path.resolve(__dirname, process.env.OUT || '..', path.basename(f, '.html') + '.png');
    await p.screenshot({ path: out });
    console.log(out);
  }
  await b.close();
})();
