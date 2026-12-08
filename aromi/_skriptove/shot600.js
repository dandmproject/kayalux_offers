// node shot600.js in.html out.png  -> section screenshot at 600 dpi
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:6.25});
await p.goto('file://'+process.argv[2]);await p.waitForFunction(()=>document.body.dataset.ready==='1');await p.waitForTimeout(300);
await (await p.$('section')).screenshot({path:process.argv[3]});await b.close()})();
