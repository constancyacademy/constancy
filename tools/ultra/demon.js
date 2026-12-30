// démon : charge le jeu, garde la page ouverte, exécute les fichiers .js déposés dans jobs/ (corps d'une fonction async (p, save))
const { chromium } = require('playwright'); const fs = require('fs'), http = require('http'), path = require('path');
const ROOT = '/home/user/jeu', TH = '/home/user/npm/node_modules/three/', JD = process.argv[2], PAGE = process.argv[3] || 'u.html', PORT = +(process.argv[4] || 8765);
const T = { '.html': 'text/html', '.js': 'application/javascript', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.mp3': 'audio/mpeg', '.glb': 'model/gltf-binary', '.css': 'text/css' };
http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': T[path.extname(f)] || 'application/octet-stream' }); r.end(b); }); }).listen(PORT, '127.0.0.1');
(async () => { fs.mkdirSync(JD, { recursive: true });
  const W = +(process.env.W || 540), H = +(process.env.H || 960);
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: W, height: H } }); const p = await ctx.newPage();
  await ctx.route(/^https?:/, r => { const u = r.request().url(); if (u.startsWith('http://127.0.0.1:' + PORT)) return r.continue(); let m;
    if (/three\.js\/r128\/three\.min\.js/.test(u)) return r.fulfill({ path: TH + 'build/three.min.js', contentType: 'application/javascript' });
    if ((m = /three@0\.128\.0\/(.+?)(\?|$)/.exec(u))) return r.fulfill({ path: TH + m[1], contentType: 'application/javascript' }); return r.abort(); });
  await p.addInitScript(() => { window.__MR = Math.random; let _s = 20261228; Math.random = () => { _s = (_s * 1664525 + 1013904223) >>> 0; return _s / 4294967296; }; const rP = performance.now.bind(performance), rD = Date.now, rRAF = window.requestAnimationFrame.bind(window); let fz = false, vt = 0, q = []; const d0 = rD(), p0 = rP(); window.__rP = rP;
    let off = 0; performance.now = () => fz ? vt : rP() + off; Date.now = () => Math.round(d0 + (performance.now() - p0));
    window.requestAnimationFrame = cb => { if (!fz) return rRAF(() => cb(performance.now())); q.push(cb); return q.length; };
    window.__freeze = () => { if (fz) return; vt = rP() + off; fz = true; }; window.__unfreeze = () => { if (fz) off = vt - rP(); fz = false; const c = q; q = []; for (const f of c) window.requestAnimationFrame(f); }; window.__step = ms => { vt += ms; const c = q; q = []; for (const f of c) { try { f(vt); } catch (e) { console.log('LOG STEPERR ' + e.message + e.stack); } } return c.length; }; });
  p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { const t = m.text(); if (m.type() === 'error' || /LOG|THREE/.test(t)) console.log(t.slice(0, 1500)); }); const t0 = Date.now(), S = () => ((Date.now() - t0) / 1000).toFixed(0);
  await p.goto(`http://127.0.0.1:${PORT}/${PAGE}?nostat=1&lang=en&${process.env.Q || 'neige=0&date=2027-01-20&menace=0&pr15=0'}`, { timeout: 300000 });
  await p.waitForSelector('#quick', { timeout: 400000 }); console.log('quick', S()); await p.click('#quick', { force: true, noWaitAfter: true, timeout: 600000 });
  await p.waitForSelector('#ok, .choice', { timeout: 600000 }); if (await p.$('#ok')) { await p.waitForTimeout(400); await p.evaluate(() => document.getElementById('ok').click()); }
  const c = await Promise.race([p.waitForSelector('.choice', { timeout: 600000 }).then(() => 1).catch(() => 0), p.waitForFunction(() => { try { const W = window.__W(); return W && W.G && W.G.started && !document.querySelector('#ok'); } catch (e) { return false; } }, null, { timeout: 600000, polling: 2000 }).then(() => 2).catch(() => 0)]); console.log('choice', c, S());
  if (c === 1) await p.click('.choice', { force: true, noWaitAfter: true, timeout: 600000 }); await p.waitForTimeout(2500); if (await p.$('#gSkip')) await p.click('#gSkip', { force: true, noWaitAfter: true, timeout: 600000 });
  await p.evaluate(() => { const W = window.__W(); if (W.P) W.P.storyI = 99; W.G.mission = null; window.__outHome = 1; W.G.inside = false; W.G.intro = null; W.G.afterCar = null; });
  await p.waitForTimeout(+(process.env.WAIT || 20000)); await p.addStyleTag({ content: 'body *:not(#game){visibility:hidden!important} #game{visibility:visible!important}' });
  console.log('READY', S()); fs.writeFileSync(JD + '/READY', '1');
  const save = (f, u) => { fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, Buffer.from(u.split(',')[1], 'base64')); };
  const AF = Object.getPrototypeOf(async function () { }).constructor;
  while (true) { const L = fs.readdirSync(JD).filter(f => f.endsWith('.js')).sort(); if (!L.length) { await new Promise(r => setTimeout(r, 300)); continue; }
    const f = JD + '/' + L[0], src = fs.readFileSync(f, 'utf8'); fs.renameSync(f, f + '.run'); const t = Date.now(); let o; try { o = await new AF('p', 'save', 'fs', src)(p, save, fs); } catch (e) { o = 'ERR ' + e.stack; }
    fs.writeFileSync(f + '.done', JSON.stringify(o === undefined ? null : o) + '\n' + ((Date.now() - t) / 1000) + ' s'); } })();
