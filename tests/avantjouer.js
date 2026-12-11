const { chromium, devices } = require('/home/claude/pw/node_modules/playwright');
(async () => { const [url, joue] = process.argv.slice(2); const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=swiftshader','--enable-unsafe-swiftshader','--mute-audio'] });
 const ctx = await b.newContext({ ...devices['iPhone 13'] }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
 await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); let hid = false; Object.defineProperty(Document.prototype, 'visibilityState', { get: () => hid ? 'hidden' : 'visible', configurable: true }); Object.defineProperty(Document.prototype, 'hidden', { get: () => hid, configurable: true }); window.__setHid = h => { hid = h; document.dispatchEvent(new Event('visibilitychange')); }; });
 const p = await ctx.newPage(); const errs=[]; p.on('pageerror', e => errs.push(e.message.slice(0,90))); await p.goto(url);
 for (let i=0;i<120;i++){ await p.waitForTimeout(1000); if (await p.evaluate(()=>!!window.__sitePret)) break; }
 await p.waitForTimeout(3000);
 if (joue) { for (let k=0;k<12;k++) { const r = await p.evaluate(()=>{ const el=[...document.querySelectorAll('button,div,a')].filter(e=>e.getClientRects().length&&/Jouer maintenant|Touchez pour entrer|Tap to enter/.test(e.textContent)&&e.children.length<4).pop(); if(!el) return null; const q=el.getBoundingClientRect(); return [q.x+q.width/2,q.y+q.height/2,el.textContent.slice(0,20)]; }); if ((await p.evaluate(()=>(window.__stats||[]).includes('jouer')))) break; if (r) await p.touchscreen.tap(r[0],r[1]); await p.waitForTimeout(1500); } }
 await p.evaluate(()=>window.__setHid(true)); await p.waitForTimeout(800);
 console.log(joue?'avec Jouer :':'sans Jouer :', (await p.evaluate(()=>(window.__stats||[]).filter(x=>/^(jouer|site-)/.test(x)).join(' '))), '· erreurs', errs.length); await b.close(); })();
