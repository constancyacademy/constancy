// V310.148 · Playgama : game_ready envoyé même par un robot sans carte graphique (leur test automatique) · node tests/pg_ready.js dossier_build_pg
const { chromium } = require('playwright'); const path = require('path');
(async () => { const dir = path.resolve(process.argv[2]);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--disable-gpu', '--disable-software-rasterizer', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:/, r => r.abort());
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); const logs = []; p.on('console', m => { if (/error|warn/i.test(m.type())) logs.push(m.text().slice(0, 150)); });
  await p.goto('file://' + dir + '/index.html');
  for (let k = 0; k < 40; k++) { await p.waitForTimeout(1000); const r = await p.evaluate(() => ({ ready: window.__pgReady || null, t: window.__pgReadyT || null, bridge: window.__pgBridge || null, wd: navigator.webdriver })); if (r.ready) { console.log('GAME_READY à', r.t, 'ms', JSON.stringify(r)); break; } if (k === 39) console.log('PAS DE GAME_READY', JSON.stringify(r)); }
  console.log('ERR', errs.slice(0, 3).join(' | ') || 'none'); console.log('LOGS', logs.slice(0, 5).join(' | ')); await b.close(); })();
