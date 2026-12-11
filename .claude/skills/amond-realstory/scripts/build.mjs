#!/usr/bin/env node
// 아몬드 논현 REAL STORY 빌더
// 사용법: node build.mjs <content.json> [--no-png] [--scale 2]
// 결과: content.json 과 같은 폴더에 index.html, realstory.png
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);
const src = args.find(a => !a.startsWith('--'));
if (!src) { console.error('사용법: node build.mjs <content.json> [--no-png] [--scale 2]'); process.exit(1); }
const noPng = args.includes('--no-png');
const scale = Number(args[args.indexOf('--scale') + 1]) || 2;

const c = JSON.parse(fs.readFileSync(src, 'utf8'));
const dir = path.dirname(path.resolve(src));
const theme = c.theme || 'blue';
const procs = c.procedures || [];

const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const rich = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b class="hl">$1</b>');
// 사진 div: 파일이 없으면 자리표시
function photo(p, cls, label, focus, extraStyle = '') {
  if (p && fs.existsSync(path.resolve(dir, p))) {
    const url = p.split('/').map(encodeURIComponent).join('/');
    return `<div class="photo ${cls}" style="background-image:url('${url}');background-position:${focus || '50% 35%'};${extraStyle}"></div>`;
  }
  if (p) console.warn(`⚠ 사진 없음: ${p} (자리표시로 대체)`);
  return `<div class="ph ${cls}" style="${extraStyle}">${esc(label)}</div>`;
}
const heart = (x, y, s, o = .5, rot = 0) => `<svg class="deco" style="left:${x}px;top:${y}px;width:${s}px;opacity:${o};transform:rotate(${rot}deg)" viewBox="0 0 24 22"><path fill="var(--soft2)" d="M12 21.4 10.6 20C5.4 15.4 2 12.3 2 8.5 2 5.4 4.4 3 7.5 3c1.7 0 3.4.8 4.5 2.1C13.1 3.8 14.8 3 16.5 3 19.6 3 22 5.4 22 8.5c0 3.8-3.4 6.9-8.6 11.5z"/></svg>`;
const spark = (x, y, s, color = '#fff', o = .8) => `<svg class="deco" style="left:${x}px;top:${y}px;width:${s}px;opacity:${o}" viewBox="0 0 24 24"><path fill="${color}" d="M12 0c.6 6.6 5.4 11.4 12 12-6.6.6-11.4 5.4-12 12-.6-6.6-5.4-11.4-12-12C6.6 11.4 11.4 6.6 12 0z"/></svg>`;
const deco = (blue, other) => theme === 'blue' ? blue : other;
const band = (color) => `<div class="band" style="color:${color}">AMOND NONHYEON #REAL STORY &nbsp; AMOND NONHYEON #REAL STORY</div>`;

// ---------- 1. HERO ----------
const h = c.hero || {};
const chips = h.chips || procs;
let hero;
if (theme === 'blue') {
  const pos = [['left:90px;top:220px'], ['right:70px;top:330px'], ['left:90px;top:470px']];
  hero = `<section class="hero">
  ${heart(740, 180, 50, .9)}${heart(60, 330, 46, .7)}${heart(70, 560, 60, .6)}${heart(690, 520, 40, .7)}
  <div class="hero__eyebrow">${esc(h.eyebrow)}</div>
  <div class="hero__stage">
    <div class="hero__card">
      <div class="hero__head">${esc(h.headline)}</div>
      ${photo(h.photo, 'hero__photo', '수술 후 대표 셀카', h.focus)}
      <div class="hero__tagline">AMOND NONHYEON #REAL STORY</div>
    </div>
    <div class="hero__base"></div>
    <div class="hero__chips">${chips.slice(0, 3).map((t, i) => `<span class="pill" style="${pos[i]}">${esc(t)}</span>`).join('')}</div>
  </div>
</section>`;
} else if (theme === 'purple') {
  hero = `<section class="hero">
  ${spark(40, 560, 70, '#C9B5FA', 1)}${spark(700, 980, 80, '#C9B5FA', 1)}${spark(60, 60, 40, '#D9CCFB', 1)}
  <div class="hero__eyebrow">${esc(h.eyebrow)}</div>
  <div class="hero__head">${esc(h.headline)}</div>
  <div class="hero__stage"><div class="hero__frame">${photo(h.photo, 'hero__photo', '수술 후 대표 셀카', h.focus)}</div></div>
  <div class="hero__chiprow">${chips.map(t => `<span class="pill">${esc(t.startsWith('#') ? t : '#' + t.replace(/\s/g, ''))}</span>`).join('')}</div>
</section>`;
} else {
  const two = h.photo2;
  hero = `<section class="hero">
  ${spark(80, 100, 40, '#CFE6C4', .7)}${spark(760, 60, 30, '#CFE6C4', .6)}${spark(720, 300, 34, '#CFE6C4', .5)}
  <div class="hero__eyebrow">${esc(h.eyebrow)}</div>
  <div class="hero__head">${esc(h.headline)}</div>
  <div class="hero__env">
    ${two ? photo(h.photo2, 'hero__photo p1', '셀카 2', h.focus2) + photo(h.photo, 'hero__photo p2', '수술 후 대표 셀카', h.focus)
          : photo(h.photo, 'hero__photo solo', '수술 후 대표 셀카', h.focus)}
    <div class="hero__tags">${chips.map(t => esc(t.startsWith('#') ? t : '#' + t.replace(/\s/g, ''))).join('<br>')}</div>
  </div>
</section>`;
}

// ---------- 2. REAL BEFORE SELFIE ----------
const b = c.before || {};
const shots = b.photos || [{ photo: b.photo, focus: b.focus, eyeFocus: b.eyeFocus }];
const labels = b.labels || [];
const lpos = { left: ['left:40px;top:', 0], right: ['right:40px;top:', 0] };
const labelHtml = labels.map(l => {
  const side = l.side === 'right' ? 'right' : 'left';
  const top = 760 + (lpos[side][1]++) * 66;
  return `<span class="pill" style="${lpos[side][0]}${top}px">${esc(l.text)}</span>`;
}).join('');
const rbs = `<section class="rbs">
  ${theme === 'blue' ? '' : spark(90, 120, 40, 'rgba(255,255,255,.5)', 1) + spark(740, 380, 30, 'rgba(255,255,255,.5)', 1)}
  <h2 class="rbs__title en">Real<br>Before Selfie</h2>
  <p class="rbs__quote">${esc(b.quote)}</p>
  <div class="rbs__shots ${shots.length > 1 ? 'two' : ''}">
    ${shots.map((s, i) => {
      const ef = s.eyeFocus || '50% 38%';
      return `<div class="rbs__shot">${s.caption ? `<span class="rbs__cap">${esc(s.caption)}</span>` : ''}
      ${photo(s.photo, 'rbs__face', '수술 전 정면', s.focus)}
      ${photo(s.photo, 'rbs__eye', '눈 클로즈업', ef, 'background-size:100% auto;')}</div>`;
    }).join('')}
  </div>
  <div class="rbs__labels">${labelHtml}</div>
  <div class="rbs__outro">${esc(b.prefix || '아몬드 논현 눈성형')}<br>${esc(b.joiner || 'X')}<strong>${esc(procs.join(' & '))}</strong></div>
</section>`;

// ---------- 3. TIME LINE ----------
const tlItems = (c.timeline || []).map((s, i) => {
  const r = i % 2 === 1;
  const d = theme === 'blue' ? heart(r ? 20 : 730, 60, 90, .8) : spark(r ? 40 : 760, 90, 36, 'var(--soft2)', 1);
  return `<div class="st ${r ? 'r' : ''}">${d}
    <div class="st__lbl en">${esc(s.label)}</div><div class="st__sub">${esc(s.sub)}</div>
    <div class="st__card">${photo(s.photo, 'st__photo', s.label + ' 사진', s.focus)}
      <p class="st__txt">${s.text ? rich(s.text) : '[후기 필요]'}</p></div>
  </div>`;
}).join('');
const tl = `<section class="tl">
  ${band('var(--pt)')}
  <div class="tl__head"><span class="tl__tag">#SELFIE</span>
    <div class="tl__ko">아몬드 논현</div><div class="tl__en en">${theme === 'blue' ? 'TIME LINE' : 'Time Line'}</div>
    <div class="tl__proc">${esc((c.timelineProcedures || procs).join(' & '))}</div></div>
  ${tlItems}
</section>`;

// ---------- 4. CLOSING ----------
const cl = c.closing || {};
const closing = `<section class="cl">
  ${theme === 'blue' ? band('#fff') : ''}
  <p class="cl__hook">${esc(cl.hook)}</p>
  <div class="cl__name">${esc(cl.name || '아몬드성형외과 논현')}</div>
  <div class="cl__proc"><span class="pill">${esc(procs.join(theme === 'blue' ? ' · ' : ' & '))}</span></div>
  <div class="cl__ba">
    <span class="cl__lb">${theme === 'blue' ? 'BEFORE' : 'Before'}</span>
    ${photo(cl.before, 'cl__b', 'Before', cl.beforeFocus)}
    <span class="cl__arrow"></span>
    ${photo(cl.after, 'cl__a', 'After', cl.afterFocus)}
    <span class="cl__la">${theme === 'blue' ? 'AFTER' : 'After'}</span>
  </div>
  ${theme === 'blue' ? band('#fff') : ''}
</section>`;

// ---------- 5. VIDEO (선택) ----------
let video = '';
if (c.video && c.video.channel) {
  const v = c.video;
  const ch = theme === 'green'
    ? `<div class="vd__ch ransom">${[...v.channel.replace(/\s+/g, '')].map(ch => `<span>${esc(ch)}</span>`).join('')}</div>`
    : `<div class="vd__ch">${esc(v.channel)}</div>`;
  video = `<section class="vd">
  ${theme === 'green' ? '' : spark(60, 200, 50, '#fff', .8) + spark(760, 560, 40, '#fff', .8)}
  <span class="pill">${esc(v.pill || '영상으로 확인 가능한 아몬드 논현 찐후기')}</span>
  ${ch}
  ${photo(v.thumb, 'vd__thumb', '유튜브 썸네일', '50% 50%')}
</section>`;
}

const disc = c.disclaimer ? `<div class="disc">${esc(c.disclaimer)}</div>` : '';

const tpl = fs.readFileSync(path.join(here, '../templates/realstory.html'), 'utf8');
const html = tpl
  .replace('{{TITLE}}', esc(c.title || '아몬드 논현 REAL STORY'))
  .replace('{{THEME}}', theme)
  .replace('{{CONTENT}}', [hero, rbs, tl, closing, video, disc].join('\n'));
const outHtml = path.join(dir, 'index.html');
fs.writeFileSync(outHtml, html);
console.log('✔ HTML:', outHtml);

if (!noPng) {
  const require = createRequire(import.meta.url);
  let pw;
  try { pw = require('playwright'); } catch { pw = require(require.resolve('playwright', { paths: ['/usr/lib/node_modules', '/usr/local/lib/node_modules', process.cwd()] })); }
  const browser = await pw.chromium.launch();
  const page = await browser.newPage({ viewport: { width: 860, height: 1200 }, deviceScaleFactor: scale });
  await page.goto(pathToFileURL(outHtml).href, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const outPng = path.join(dir, c.output || 'realstory.png');
  await page.screenshot({ path: outPng, fullPage: true });
  await browser.close();
  console.log('✔ PNG :', outPng);
}
