// index.html 의 각 요소 위치를 CSS px(96dpi)로 뽑아 JSON 으로 출력 — build_ai.py 가 AI 레이어로 옮긴다
// 사용: node measure.js A > layout_A.json
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const v = (process.argv[2] || 'A').toUpperCase();
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1512, height: 1701 } });
  await page.goto('file://' + path.join(__dirname, 'index.html') + `?v=${v}`);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  const data = await page.evaluate(() => {
    const sign = document.querySelector('.sign');
    const S = sign.getBoundingClientRect();
    const rel = r => ({ x: r.left - S.left, y: r.top - S.top, w: r.width, h: r.height });
    const css = el => getComputedStyle(el);
    const out = { width: S.width, height: S.height, background: css(sign).backgroundColor, texts: [], boxes: [], rules: [], arrow: null };
    const textSel = [['.head .en', 'en'], ['.head .name', 'name'], ['.head .branch', 'branch'], ['.title', 'title'],
                     ['.row span', 'label'], ['.row strong', 'value']];
    for (const [sel, role] of textSel) {
      document.querySelectorAll(sel).forEach((el, i) => {
        const range = document.createRange(); range.selectNodeContents(el);
        const rr = range.getBoundingClientRect();
        const mark = document.createElement('span');
        mark.style.cssText = 'display:inline-block;width:0;height:0;vertical-align:baseline;letter-spacing:0';
        el.appendChild(mark);
        const base = mark.getBoundingClientRect().top - S.top;
        mark.remove();
        const c = css(el);
        out.texts.push({ role, index: i, text: el.textContent, left: rr.left - S.left, right: rr.right - S.left, baseline: base,
          fontSize: parseFloat(c.fontSize), weight: parseInt(c.fontWeight), letterSpacing: parseFloat(c.letterSpacing) || 0,
          wordSpacing: parseFloat(c.wordSpacing) || 0, color: c.color });
      });
    }
    for (const [sel, role] of [['.A .band', 'title_box'], ['.B .card', 'cost_card']]) {
      const el = document.querySelector(sel); if (!el) continue;
      const c = css(el);
      out.boxes.push({ role, ...rel(el.getBoundingClientRect()), radius: parseFloat(c.borderTopLeftRadius) || 0, color: c.backgroundColor });
    }
    const rule = document.querySelector('.B .rule');
    if (rule) out.rules.push({ role: 'top_rule', ...rel(rule.getBoundingClientRect()), color: css(rule).backgroundColor });
    document.querySelectorAll('.row + .row').forEach((el, i) => {
      const r = el.getBoundingClientRect(); const c = css(el);
      out.rules.push({ role: 'divider', x: r.left - S.left, y: r.top - S.top, w: r.width, h: parseFloat(c.borderTopWidth), color: c.borderTopColor });
    });
    const svg = document.querySelector('.arrow svg');
    const p = svg.querySelector('path');
    out.arrow = { ...rel(svg.getBoundingClientRect()), viewBox: svg.getAttribute('viewBox'), d: p.getAttribute('d'),
                  fill: p.getAttribute('fill'), strokeWidth: parseFloat(p.getAttribute('stroke-width')) };
    return out;
  });
  console.log(JSON.stringify(data, null, 1));
  await browser.close();
})();
