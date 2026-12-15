// 청담피어봄의원 주차안내 40x45cm 렌더 스크립트
// 사용: node render.js [A|B ...] [--dir=left] [--draft]
// 결과: ../2026-12-15_청담피어봄_주차안내_40x45cm_{안}_v3.png (300dpi, 4724x5315) / .pdf (400x450mm 벡터)
const { chromium } = require('playwright');
const path = require('path');
const { execFileSync } = require('child_process');

const args = process.argv.slice(2);
const draft = args.includes('--draft');
const dirArg = (args.find(a => a.startsWith('--dir=')) || '--dir=right').slice(6);
const variants = args.filter(a => !a.startsWith('--'));
const list = variants.length ? variants : ['A', 'B'];
const DATE = '2026-12-15';
const VER = 'v3';
const OUT = path.resolve(__dirname, '..');

(async () => {
  const browser = await chromium.launch();
  for (const v of list) {
    const scale = draft ? 0.6 : 300 / 96;
    const page = await browser.newPage({ viewport: { width: 1512, height: 1701 }, deviceScaleFactor: scale });
    const url = 'file://' + path.join(__dirname, 'index.html') + `?v=${v}&dir=${dirArg}`;
    await page.goto(url);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(300);
    const suffix = (dirArg === 'left' ? `${v}_왼쪽화살표` : v) + `_${VER}`;
    const base = path.join(OUT, draft ? `_draft_${suffix}` : `${DATE}_청담피어봄_주차안내_40x45cm_${suffix}`);
    await page.locator('.sign').screenshot({ path: base + '.png' });
    if (!draft) {
      await page.pdf({ path: base + '.pdf', width: '400mm', height: '450mm', printBackground: true, pageRanges: '1' });
      // 정확한 300dpi 픽셀 크기로 맞추고 dpi 메타데이터 기록
      execFileSync('python3', ['-I', '-c',
        'import sys;from PIL import Image;im=Image.open(sys.argv[1]).convert("RGB");im=im.resize((4724,5315),Image.LANCZOS);im.save(sys.argv[1],dpi=(300,300))',
        base + '.png']);
    }
    await page.close();
    console.log('saved', base);
  }
  await browser.close();
})();
