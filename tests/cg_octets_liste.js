// Ce qui est téléchargé avant l'entrée en jeu sur une plateforme (zip servi en http, téléphone, 4G simulée 10 Mbit/s) : les plus gros fichiers et le total
// node tests/cg_octets_liste.js http://127.0.0.1:PORT
const { chromium } = require('playwright');
(async () => { const base = process.argv[2];
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const cdp = await ctx.newCDPSession(p); await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 80, downloadThroughput: 10e6 / 8, uploadThroughput: 3e6 / 8 });
  const t0 = Date.now(); const files = []; p.on('response', async r => { try { const h = await r.headerValue('content-length'); files.push([r.url().replace(/^.*?:\d+\//, ''), +h || 0, (Date.now() - t0) / 1000]); } catch (e) {} });
  await p.goto(base + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); const tj = (Date.now() - t0) / 1000;
  const before = files.filter(f => f[2] <= tj), tot = before.reduce((a, f) => a + f[1], 0);
  console.log('EN JEU', tj.toFixed(1) + 's', '· avant :', (tot / 1e6).toFixed(1), 'Mo,', before.length, 'fichiers');
  const grp = {}; before.forEach(f => { const k = f[0].replace(/[0-9]+/g, '#').replace(/\?.*$/, ''); grp[k] = (grp[k] || 0) + f[1]; });
  console.log('TOP', JSON.stringify(before.slice().sort((x, y) => y[1] - x[1]).slice(0, 30).map(f => f[0].slice(0, 36) + ' ' + (f[1] / 1e6).toFixed(2))));
  if (process.argv[3]) require('fs').writeFileSync(process.argv[3], JSON.stringify({ tj, tot, before, after: files.filter(f => f[2] > tj) }));
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
