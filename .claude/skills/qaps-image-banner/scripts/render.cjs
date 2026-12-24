#!/usr/bin/env node
/* 큐에이성형외과 이미지배너 렌더러
 *
 *   node render.cjs <html폴더> <출력폴더> [--only 문자열] [--guides] [--no-2x] [--sheet]
 *
 * - <html폴더> 안의 *.html 을 하나씩 열어 body 크기(기본 1080x1080)대로 캡처한다.
 * - 출력: <출력폴더>/<html이름>.png (1배, 업로드용)
 *         <출력폴더>/고해상도/<html이름>@2x.jpg (2배, 보관·재활용용)   ← --no-2x 로 생략
 * - --guides : 4:5(빨강)·3:4(파랑) 크롭 시 잘리는 영역을 덧씌운 검수본을 <출력폴더>/_검수/ 에 만든다.
 * - --sheet  : 전체를 한 장에 모은 검수용 시트(_검수/sheet.jpg)를 만든다.
 * - 글자가 안전영역(x 140~940) 밖으로 나가면 ✗ 로 알려 준다. 일부러 넘기는 요소에는 data-nosafe 속성을 준다.
 */
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

(async () => {
  const args = process.argv.slice(2);
  const flags = new Set(args.filter(a => a.startsWith('--')));
  const onlyIdx = args.indexOf('--only');
  const only = onlyIdx >= 0 ? args[onlyIdx + 1] : null;
  const pos = args.filter((a, i) => !a.startsWith('--') && !(onlyIdx >= 0 && i === onlyIdx + 1));
  const [inDir, outDir] = pos;
  if (!inDir || !outDir) { console.error('usage: node render.cjs <html폴더> <출력폴더> [--only str] [--guides] [--no-2x] [--sheet]'); process.exit(1); }

  const files = fs.readdirSync(inDir).filter(f => f.endsWith('.html') && (!only || f.includes(only))).sort();
  if (!files.length) { console.error('html 파일이 없습니다:', inDir); process.exit(1); }
  fs.mkdirSync(outDir, { recursive: true });
  const hiDir = path.join(outDir, '고해상도');
  const chkDir = path.join(outDir, '_검수');
  if (!flags.has('--no-2x')) fs.mkdirSync(hiDir, { recursive: true });
  if (flags.has('--guides') || flags.has('--sheet')) fs.mkdirSync(chkDir, { recursive: true });

  const browser = await chromium.launch();
  const open = async (file, dsf) => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1080 }, deviceScaleFactor: dsf });
    const errors = [];
    page.on('requestfailed', r => errors.push('불러오기 실패: ' + decodeURI(r.url())));
    page.on('pageerror', e => errors.push('스크립트 오류: ' + e.message));
    await page.goto(pathToFileURL(path.resolve(inDir, file)).href, { waitUntil: 'load' });
    await page.evaluate(async () => {
      await document.fonts.ready;
      await Promise.all([...document.images].map(i => i.decode().catch(() => {})));
    });
    const size = await page.evaluate(() => { const r = document.body.getBoundingClientRect(); return { width: Math.round(r.width), height: Math.round(r.height) }; });
    await page.setViewportSize(size);
    const broken = await page.evaluate(() => [...document.images].filter(i => !i.naturalWidth).map(i => i.getAttribute('src')));
    broken.forEach(s => errors.push('이미지 깨짐: ' + s));
    // 글자가 안전영역(x 140~940) 밖으로 나갔는지 검사: 4:5·3:4 로 올렸을 때 잘리는 글자를 미리 잡는다
    const out = await page.evaluate(() => {
      const bad = [], W = document.body.getBoundingClientRect().width, L = 140, R = W - 140;
      const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      for (let n = tw.nextNode(); n; n = tw.nextNode()) {
        if (!n.nodeValue.trim() || n.parentElement.closest('[data-nosafe]')) continue;
        const r = document.createRange(); r.selectNodeContents(n);
        for (const b of r.getClientRects()) {
          if (b.width && (b.left < L - .5 || b.right > R + .5)) { bad.push(`"${n.nodeValue.trim().slice(0, 18)}" x ${Math.round(b.left)}~${Math.round(b.right)}`); break; }
        }
      }
      return bad;
    });
    out.forEach(s => errors.push('안전영역 밖 글자: ' + s));
    return { page, size, errors };
  };

  const sheetItems = [];
  let failed = false;
  for (const file of files) {
    const base = file.replace(/\.html$/, '');
    const { page, size, errors } = await open(file, 1);
    const png = path.join(outDir, base + '.png');
    await page.screenshot({ path: png });
    sheetItems.push({ base, png });
    if (flags.has('--guides')) {
      await page.evaluate(() => document.body.classList.add('guides'));
      await page.screenshot({ path: path.join(chkDir, base + '_guides.jpg'), type: 'jpeg', quality: 80 });
    }
    await page.close();
    if (!flags.has('--no-2x')) {
      const hi = await open(file, 2);
      await hi.page.screenshot({ path: path.join(hiDir, base + '@2x.jpg'), type: 'jpeg', quality: 93 });
      await hi.page.close();
    }
    if (errors.length) failed = true;
    console.log(`${errors.length ? '✗' : '✓'} ${base}  ${size.width}x${size.height}` + (errors.length ? '\n    ' + [...new Set(errors)].join('\n    ') : ''));
  }

  if (flags.has('--sheet')) {
    const page = await browser.newPage({ viewport: { width: 1000, height: 800 }, deviceScaleFactor: 1 });
    const cells = sheetItems.map(i => `<figure><img src="${pathToFileURL(path.resolve(i.png)).href}"><figcaption>${i.base}</figcaption></figure>`).join('');
    // about:blank 에서는 file:// 이미지를 못 읽으므로 임시 html 파일로 저장해 연다
    const tmp = path.join(chkDir, '_sheet.html');
    fs.writeFileSync(tmp, `<meta charset="utf-8"><style>body{margin:0;padding:16px;background:#222;display:grid;grid-template-columns:repeat(3,1fr);gap:14px;font:12px sans-serif;color:#ccc}
      figure{margin:0}img{width:100%;display:block}figcaption{padding:4px 0}</style>${cells}`);
    await page.goto(pathToFileURL(tmp).href, { waitUntil: 'load' });
    await page.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
    await page.screenshot({ path: path.join(chkDir, 'sheet.jpg'), type: 'jpeg', quality: 82, fullPage: true });
    await page.close();
    fs.unlinkSync(tmp);
  }
  await browser.close();
  process.exit(failed ? 2 : 0);
})();
