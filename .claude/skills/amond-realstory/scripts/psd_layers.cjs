// 사용: NODE_PATH=$(npm root -g) node psd_layers.cjs <index.html 절대경로> <출력폴더>  — 요소별 투명 PNG + manifest.json (2x)
// 폭·배율 변경: PSD_W=1080 PSD_SCALE=1 (인스타 스토리 1080x1920 등)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const [html,outdir]=process.argv.slice(2);const W=+(process.env.PSD_W||860),S=+(process.env.PSD_SCALE||2);fs.mkdirSync(outdir,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:1000},deviceScaleFactor:S});
 await p.goto('file://'+html,{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
 const H=await p.evaluate(()=>document.documentElement.scrollHeight);
 await p.setViewportSize({width:W,height:H});await p.waitForTimeout(500);
 const groups=await p.evaluate(()=>{
  const st=document.createElement('style');st.textContent=`html.iso,html.iso body{background:transparent!important}html.iso *{visibility:hidden!important}html.iso .iso-on,html.iso .iso-on *{visibility:visible!important}html.iso .iso-bg{visibility:visible!important}`;document.head.appendChild(st);
  const painted=el=>{const cs=getComputedStyle(el);return el.tagName==='IMG'||el.tagName.toLowerCase()==='svg'||cs.backgroundColor!=='rgba(0, 0, 0, 0)'||cs.backgroundImage!=='none'||parseFloat(cs.borderTopWidth)>0||cs.boxShadow!=='none'};
  const ownText=el=>[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  const zOf=(el,root)=>{let z=0,pos=0;for(let e=el;e&&e!==root;e=e.parentElement){const cs=getComputedStyle(e);if(cs.position!=='static'&&!pos)pos=1;if(cs.zIndex!=='auto'){z=parseInt(cs.zIndex);pos=1;}}return [z,pos]};
  let id=0;const res=[];
  const nameOf=el=>{const t=el.innerText&&el.innerText.trim().replace(/\s+/g,' ');
   if(el.dataset&&el.dataset.name)return el.dataset.name;
   if(el.tagName==='IMG')return '이미지 '+el.getAttribute('src').split('/').pop();
   const i=el.querySelector('i[style*="background-image"]');if(i)return '사진 '+i.style.backgroundImage.split('/').pop().replace(/["')]/g,'');
   if(t)return t.slice(0,28);return (el.tagName.toLowerCase()==='svg'?'도형 ':'')+(el.getAttribute('class')||el.tagName.toLowerCase())};
  const names={hero:'01 히어로',rbs:'02 Real Before Selfie',pre:'02 Real Before Selfie',tl:'03 Time Line',cl:'04 전후 요약',ba:'04 전후 요약',disc:'05 하단 고지',st:'인스타 스토리'};
  [...document.body.children].forEach((sec,si)=>{
   if(sec.tagName==='SCRIPT'||sec.tagName==='STYLE')return;
   const cls=(sec.getAttribute('class')||'').split(' ');const gname=names[cls.find(c=>names[c])]||('섹션 '+(si+1));
   sec.dataset.lid='L'+(id++);const layers=[{lid:sec.dataset.lid,bg:1,name:'배경',z:-1e6,pos:0,dom:-1}];
   if(!ownText(sec)){const out=[];const walk=el=>{for(const c of el.children){if(['STYLE','BR'].includes(c.tagName))continue;
      const atomic=ownText(c)||painted(c)||c.children.length===0;if(atomic)out.push(c);else walk(c);}};walk(sec);
    out.forEach((el,k)=>{el.dataset.lid='L'+(id++);const [z,pos]=zOf(el,sec);const sg=el.closest('.sg');const sgl=sg&&sg.querySelector('.sg__en, .pillw');const sub=sg?(sgl?sgl.innerText.trim():'단계'):(el.closest('.tl__head')?'헤더':'');layers.push({lid:el.dataset.lid,bg:0,name:nameOf(el),z,pos,dom:k,sub});});}
   else layers[0].name='하단 고지';
   layers.sort((a,b)=>a.z-b.z||a.pos-b.pos||a.dom-b.dom);
   const r=sec.getBoundingClientRect();res.push({name:gname,top:r.top+scrollY,height:r.height,layers});
  });return res;});
 const all=[];
 for(const g of groups){for(const L of g.layers){
  const rect=await p.evaluate(({lid,bg,W})=>{document.documentElement.classList.add('iso');document.querySelectorAll('.iso-on,.iso-bg').forEach(e=>e.classList.remove('iso-on','iso-bg'));
    const el=document.querySelector(`[data-lid="${lid}"]`);el.classList.add(bg?'iso-bg':'iso-on');
    const r=el.getBoundingClientRect();const pad=bg?0:36;
    let x=Math.max(0,r.left-pad),y=Math.max(0,r.top+scrollY-pad),x2=Math.min(W,r.right+pad),y2=Math.min(document.documentElement.scrollHeight,r.bottom+scrollY+pad);
    // 섹션 overflow 클립 안쪽으로 제한
    const sec=el.closest('body > *');const sr=sec.getBoundingClientRect();y=Math.max(y,sr.top+scrollY);y2=Math.min(y2,sr.bottom+scrollY);
    return {x:Math.floor(x),y:Math.floor(y),w:Math.ceil(x2-Math.floor(x)),h:Math.ceil(y2-Math.floor(y))};},{...L,W});
  if(rect.w<=0||rect.h<=0)continue;
  const f=path.join(outdir,L.lid+'.png');
  await p.screenshot({path:f,clip:{x:rect.x,y:rect.y,width:rect.w,height:rect.h},omitBackground:true});
  all.push({group:g.name,sub:L.sub||'',name:L.name,file:f,left:rect.x*S,top:rect.y*S,bg:L.bg});
 }}
 await p.evaluate(()=>document.documentElement.classList.remove('iso'));
 await p.screenshot({path:path.join(outdir,'composite.png'),fullPage:true});
 fs.writeFileSync(path.join(outdir,'manifest.json'),JSON.stringify({width:W*S,height:H*S,layers:all},null,1));
 console.log('layers',all.length,'H',H);await b.close();})();
