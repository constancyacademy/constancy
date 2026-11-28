// V310.141 · lignes de data envoyées par un zip de plateforme (script Google simulé) : 1re ligne immédiate, &dv, &os, &nl, &fps, entonnoir
const { chromium } = require('playwright');
(async () => { const url = process.argv[2]; const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); const hits = []; const t0 = Date.now();
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => { const u = r.request().url(); if (/script\.google/.test(u)) { hits.push(((Date.now() - t0) / 1000).toFixed(1) + ' ' + decodeURIComponent(u.split('?')[1] || '')); return r.fulfill({ status: 200, body: '{}' }); } return r.abort(); });
  if (!process.env.BOT) await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto(url);
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); await p.waitForTimeout(15000);
  hits.slice(0, 14).forEach(h => console.log('PING', h.slice(0, 220))); console.log('TOTAL', hits.length, 'avec dv', hits.filter(h => /dv=(pc|mob|tab)/.test(h)).length, 'avec os', hits.filter(h => /os=\w+/.test(h)).length, 'avec bot', hits.filter(h => /bot=1/.test(h)).length);
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })();
