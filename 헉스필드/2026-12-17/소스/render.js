const { chromium } = require('playwright');
(async()=>{
  const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1000,height:1000},deviceScaleFactor:+process.argv[3]||1});
  await p.goto('file://'+__dirname+'/banners.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
  const ids=(process.argv[4]||'1,2,3,4,5,6,7,8,9,10,11,12').split(',');
  for(const i of ids){ await p.locator('#b'+i).screenshot({path:process.argv[2]+'/b'+i+'.png'}); }
  await b.close();
})();
