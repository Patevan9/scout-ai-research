const { chromium } = require('playwright');
const cards=[
 ['01','Your recipes. Your kitchen. <em>Your way.</em>','Every favorite in one easy-to-read cookbook.','rp-shot-recipe-light.jpg'],
 ['02','Save recipes from <em>anywhere</em>','Websites, photos, recipe cards or typed by hand.','rp-shot-add-light.jpg'],
 ['03','Every favorite, <em>beautifully organized</em>','Search, sort and browse with photos.','rp-shot-collection-light.jpg'],
 ['04','Big, clear steps <em>for cooking</em>','Tick off steps. Tap a time to start a timer.','rp-shot-cooking-light.jpg'],
 ['05','Recipe to grocery list <em>in one tap</em>','Untick what you already have.','rp-shot-addtolist-light.jpg'],
 ['06','Shopping made <em>simple</em>','Check items off as you shop.','rp-shot-shopping-light.jpg'],
 ['07','Turn recipe cards into <em>digital recipes</em>','Read right on your phone. You check every line.','rp-shot-photo-import-light.jpg'],
 ['08','Easy to read, <em>your way</em>','Light or dark, bigger text, screen stays on while you cook.','rp-extra-settings-dark.jpg'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [n,h,s,img] of cards){const u=new URL('file://'+process.cwd()+'/card.html');u.searchParams.set('h',h);u.searchParams.set('s',s);u.searchParams.set('img',img);
 await p.goto(u.href,{waitUntil:'networkidle'});await p.waitForTimeout(400);await p.screenshot({path:`recipearl-play-${n}.png`});}
await b.close();})();
