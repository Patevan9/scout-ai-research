const { chromium } = require('playwright');
const OUT = '/tmp/claude-0/-home-user/0c8db139-bc14-589e-9017-5645f1583458/scratchpad/hw/';
const B = 'http://localhost:8792/hearthwell-kitchen/';
const pages = ['', 'hearty-beef-stew/', 'chocolate-chip-cookies/', 'recipes/', 'about/'];
(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const links = new Set();
  for (const w of [320, 360, 412, 820, 1280, 1440]) {
    const ctx = await b.newContext({ viewport: { width: w, height: 860 }, deviceScaleFactor: 1 });
    const pg = await ctx.newPage();
    const errs = []; pg.on('pageerror', e => errs.push(e.message));
    pg.on('response', r => { if (r.status() >= 400) errs.push(r.status() + ' ' + r.url()); });
    for (const p of pages) {
      await pg.goto(B + p, { waitUntil: 'networkidle' });
      const r = await pg.evaluate(() => {
        const W = document.documentElement.clientWidth;
        const wide = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > W + 1 && !e.closest('.menu'); }).slice(0, 3).map(e => e.tagName + '.' + e.className);
        return { sw: document.documentElement.scrollWidth, W, wide, hrefs: [...document.querySelectorAll('a[href]')].map(a => a.href), small: [...document.querySelectorAll('a,button')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.height < 24 && getComputedStyle(e).display !== 'inline'; }).length };
      });
      r.hrefs.forEach(h => links.add(h));
      if (r.sw > r.W || r.wide.length) console.log('OVERFLOW', w, p, r.sw, r.wide);
    }
    if (errs.length) console.log('ERR', w, errs);
    await ctx.close();
  }
  // link check
  const ctx = await b.newContext(); const req = ctx.request; let bad = [];
  for (const h of links) {
    if (!h.startsWith('http://localhost')) { console.log('external link:', h); continue; }
    const r = await req.get(h.split('#')[0]); if (r.status() !== 200) bad.push(r.status() + ' ' + h);
    if (h.includes('#')) { const id = h.split('#')[1]; const t = await r.text(); if (!t.includes(`id="${id}"`)) bad.push('missing anchor ' + h); }
  }
  console.log('links checked', links.size, 'bad', bad);
  await ctx.close();
  // behaviour on phone
  const ph = await b.newContext({ viewport: { width: 412, height: 860 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await ph.addInitScript(() => {
    window.__printed = 0; window.print = () => { window.__printed++; };
    try { delete Navigator.prototype.share; } catch (e) {}
    Object.defineProperty(navigator, 'clipboard', { value: { writeText: t => { window.__copied = t; return Promise.resolve(); } } });
  });
  const pg = await ph.newPage();
  await pg.goto(B + 'hearty-beef-stew/', { waitUntil: 'networkidle' });
  await pg.screenshot({ path: OUT + 'phone-stew-top.png' });
  await pg.click('.menu-btn'); await pg.waitForTimeout(200);
  console.log('menu open', await pg.isVisible('#menu a[href$="/about/"]'));
  await pg.screenshot({ path: OUT + 'phone-menu.png' });
  await pg.click('.menu-btn');
  await pg.click('text=Jump to Recipe'); await pg.waitForTimeout(1200);
  console.log('jump', await pg.evaluate(() => { const r = document.getElementById('recipe').getBoundingClientRect(); return { top: Math.round(r.top), hdr: Math.round(document.querySelector('.site-head').getBoundingClientRect().bottom), hash: location.hash }; }));
  await pg.screenshot({ path: OUT + 'phone-stew-card.png' });
  await pg.click('.rcard [data-print]'); await pg.click('.post-head [data-print]');
  await pg.click('[data-share]'); await pg.waitForTimeout(200);
  console.log('print', await pg.evaluate(() => window.__printed), 'copied', await pg.evaluate(() => window.__copied), 'label', await pg.textContent('[data-share] span'));
  await pg.click('.ing li:first-child label');
  console.log('checkbox', await pg.isChecked('.ing li:first-child input'));
  await pg.click('.faq summary'); console.log('faq open', await pg.evaluate(() => document.querySelector('.faq details').open));
  await pg.screenshot({ path: OUT + 'phone-stew-full.png', fullPage: true });
  await pg.goto(B, { waitUntil: 'networkidle' }); await pg.screenshot({ path: OUT + 'phone-home.png' });
  await pg.goto(B + 'about/', { waitUntil: 'networkidle' }); await pg.screenshot({ path: OUT + 'phone-about.png', fullPage: true });
  await pg.goto(B + 'chocolate-chip-cookies/', { waitUntil: 'networkidle' }); await pg.screenshot({ path: OUT + 'phone-cookies-top.png' });
  await ph.close();
  const dk = await b.newContext({ viewport: { width: 1280, height: 860 } }); const d = await dk.newPage();
  await d.goto(B, { waitUntil: 'networkidle' }); await d.screenshot({ path: OUT + 'desk-home.png', fullPage: true });
  await d.goto(B + 'hearty-beef-stew/', { waitUntil: 'networkidle' }); await d.screenshot({ path: OUT + 'desk-stew.png', fullPage: true });
  await d.emulateMedia({ media: 'print' }); await d.screenshot({ path: OUT + 'desk-print.png', fullPage: true });
  await b.close();
})();
