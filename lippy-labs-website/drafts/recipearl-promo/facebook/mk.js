const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for(const [k,w,h,n] of [['sq',1080,1080,'recipearl-facebook-post-1080x1080'],['por',1080,1350,'recipearl-facebook-post-1080x1350'],['cov',1640,624,'recipearl-facebook-cover-1640x624']]){
const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+process.cwd()+'/fb.html?k='+k,{waitUntil:'networkidle'});await p.waitForTimeout(500);await p.screenshot({path:n+'.png'});await p.close();}
await b.close();})();
