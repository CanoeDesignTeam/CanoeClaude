#!/usr/bin/env node
/* 로고·엠블럼을 data URI 로 담은 templates/qa-brand.css 를 다시 만든다.
 * (file:// 로 연 페이지에서는 CSS mask 가 외부 파일을 못 읽기 때문에 data URI 로 넣는다)
 * 로고 파일(assets/logo/)을 교체했을 때만 실행:  node build-brand-css.cjs */
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
const b64 = f => fs.readFileSync(path.join(root, 'assets/logo', f)).toString('base64');
const css = `/* 자동 생성 파일 — 직접 고치지 말고 scripts/build-brand-css.cjs 를 실행 */
:root {
  --qa-logo-mask: url("data:image/png;base64,${b64('qa_logo_mask.png')}");
  --qa-emblem-mask: url("data:image/svg+xml;base64,${b64('qa_emblem.svg')}");
}
`;
fs.writeFileSync(path.join(root, 'templates/qa-brand.css'), css);
console.log('qa-brand.css', (css.length / 1024).toFixed(0) + 'KB');
