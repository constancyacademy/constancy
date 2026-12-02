// Octets chargés par un zip de porte jusqu'à l'entrée en jeu (partie-lancee), fichier par fichier · node tests/octets_cg.js http://127.0.0.1:PORT/index.html
const { chromium } = require('playwright');
(async () => { const url = process.argv[2];
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  const p = await ctx.newPage(); let bytes = 0, at = 0; const files = []; const base = url.replace(/index\.html.*$/, '');
  p.on('response', async r => { try { const bd = await r.body(); bytes += bd.length; files.push([r.url().replace(base, ''), bd.length, at]); } catch (e) {} });
  await p.goto(url + (url.includes('?') ? '&' : '?') + 'nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000 }); at = 1;
  const avant = files.filter(f => !f[2]); const tot = avant.reduce((s, f) => s + f[1], 0);
  console.log('JUSQU_A_PARTIE_LANCEE', (tot / 1e6).toFixed(2), 'Mo', avant.length, 'fichiers');
  const grp = {}; avant.forEach(([u, n]) => { const k = u.split('?')[0].replace(/\/[^/]+$/, '/') ; grp[k] = (grp[k] || 0) + n; });
  console.log('PAR_DOSSIER', Object.entries(grp).sort((a, c) => c[1] - a[1]).slice(0, 12).map(([k, n]) => k + ' ' + (n / 1e6).toFixed(2)).join(' · '));
  console.log('GROS', avant.sort((a, c) => c[1] - a[1]).slice(0, 25).map(f => f[0].split('?')[0] + ' ' + (f[1] / 1e3).toFixed(0) + 'k').join(' · '));
  await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
