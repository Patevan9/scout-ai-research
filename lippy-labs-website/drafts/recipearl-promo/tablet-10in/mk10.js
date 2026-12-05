const { chromium } = require('playwright');
const cards=[
 ['01','Your recipes. Your kitchen. <em>Your way.</em>','Every favorite in one easy-to-read cookbook.','collection-light.jpg'],
 ['02','A clear page for <em>every recipe</em>','Big photos, big text and servings you can change.','recipe-light.jpg'],
 ['03','Recipe to grocery list <em>in one tap</em>','Untick what you already have.','addtolist.jpg'],
 ['04','Shopping made <em>simple</em>','Check items off as you shop.','shopping.jpg'],
 ['05','Every favorite, <em>beautifully organized</em>','Search, sort and browse with photos.','collection-dark.jpg'],
 ['06','Easy to read, <em>light or dark</em>','Recipearl follows your device, or pick the look you like.','recipe-dark.jpg'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2});
for(const [n,h,s,img] of cards){const u=new URL('file://'+process.cwd()+'/tab.html');u.searchParams.set('h',h);u.searchParams.set('s',s);u.searchParams.set('img',img);
 await p.goto(u.href,{waitUntil:'networkidle'});await p.waitForTimeout(400);await p.screenshot({path:`recipearl-tablet10-${n}-16x9.png`});}
await b.close();})();
