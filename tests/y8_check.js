// V310.153 · porte Y8 : zip servi en http, SDK Y8 simulé (même API que cdn.y8.com/minimal-sdk/2-0), en jeu sans toucher, pub « start » après l'entrée en jeu, jeu en pause puis repris, 0 exception · node tests/y8_check.js http://127.0.0.1:PORT/index.html [tel]
const { chromium, devices } = require('playwright');
const MOCK = `(function(){var ads=[];window.__y8Ads=ads;window.y8={sdk:function(){return{init:function(a,b){window.__y8Init=[a.appId,b.gameId];setTimeout(function(){b.onReady&&b.onReady()},50)},onAuth:function(){},showAd:function(o){ads.push(o.type+':'+o.name);o.beforeAd&&o.beforeAd();window.__y8Paused=1;return new Promise(function(r){setTimeout(function(){window.__y8ModeDuring=window.__y8Mode&&window.__y8Mode();o.afterAd&&o.afterAd();o.adBreakDone&&o.adBreakDone({breakStatus:'viewed'});r()},2500)})}}},emitReadyEvent:function(){window.dispatchEvent(new Event('y8sdk.ready'))}};window.dispatchEvent(new Event('y8sdk.ready'))})();`;
(async () => { const url = process.argv[2], tel = process.argv[3] === 'tel';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? devices['iPhone 13 landscape'] : { viewport: { width: 1280, height: 720 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => /cdn\.y8\.com/.test(r.request().url()) ? r.fulfill({ status: 200, contentType: 'application/javascript', body: MOCK }) : r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = [], cerr = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') cerr.push(m.text().slice(0, 120)); });
  const t0 = Date.now(); await p.goto(url + '?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('hype-debut'), null, { timeout: 400000 }); console.log('EN JEU', ((Date.now() - t0) / 1000).toFixed(1) + 's');
  await p.waitForTimeout(9000);
  const r = await p.evaluate(() => ({ init: window.__y8Init, ads: window.__y8Ads, stats: (window.__stats || []).filter(s => /pub|hype/.test(s)), lang: window.CST_LANG, txt: document.body.innerText.slice(0, 200).replace(/\s+/g, ' '), lien: /constancy\.fr|instagram|tiktok/i.test(document.body.innerText) }));
  console.log(JSON.stringify(r)); await p.screenshot({ path: '/home/claude/work/hype/y8_' + (tel ? 'tel' : 'pc') + '.png' });
  console.log('PAGEERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none', '· CONSOLE', cerr.filter(x => !/net::ERR|Failed to load resource/.test(x)).slice(0, 3).join(' | ') || 'none'); await b.close(); })();
