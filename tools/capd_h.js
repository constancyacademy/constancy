// Daemon de capture HORIZONTALE (vidéo de chargement ordinateur, V310.195+) : la page reste ouverte, chaque job est un fichier .json déposé dans le dossier
// { "out": dossier, "setup": js, "cam": js renvoyant (T) => ({p:[x,y,z], t:[x,y,z], fov}), "pre": images avant, "n": images, "fps": 60, "wait": ms réels avant, "shot": bool (une seule image de contrôle) }
// node tools/capd_h.js page.html jobsdir [W H] [&cyclone=1…]
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), JD = process.argv[3], W = +(process.argv[4] || 960), H = +(process.argv[5] || 540); fs.mkdirSync(JD, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--disable-dev-shm-usage'] });
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false });
    const rP = performance.now.bind(performance), rD = Date.now, rRAF = window.requestAnimationFrame.bind(window); let fz = false, vt = 0, q = []; const d0 = rD(), p0 = rP();
    performance.now = () => fz ? vt : rP(); Date.now = () => fz ? Math.round(d0 + (vt - p0)) : rD();
    window.requestAnimationFrame = cb => { if (!fz) return rRAF(cb); q.push(cb); return q.length; };
    window.__freeze = () => { vt = rP(); fz = true; }; window.__unfreeze = () => { fz = false; const c = q; q = []; for (const f of c) rRAF(f); };
    window.__step = ms => { vt += ms; const c = q; q = []; for (const f of c) { try { f(vt); } catch (e) { console.log('STEPERR ' + e.message); } } return c.length; }; });
  const p = await ctx.newPage(); p.on('pageerror', e => console.log('PAGEERR', e.message)); p.on('console', m => { const t = m.text(); if (t.startsWith('LOG')) console.log(t); });
  await p.goto('file://' + page + '?portail=cg&nostat=1&noprologue=1' + (process.argv[6] || ''), { timeout: 300000 }); /* V310.201 : 6e argument = paramètres en plus (&cyclone=1, &volcan=1…) */
  for (let k = 0; k < 600; k++) { await p.waitForTimeout(1000); const st = await p.evaluate(() => { try { const G = window.__W().G; return G.mode + '|' + !document.getElementById('plLoad') + '|' + !!window.__zonesPretes + '|' + !!window.__terres; } catch (e) { return 'x'; } }); if (k % 10 === 0) console.log('attente', k, st); if (st === 'play|true|true|true') break; }
  await p.waitForTimeout(5000);
  await p.addStyleTag({ content: 'body *:not(#game){visibility:hidden!important} #game{visibility:visible!important}' });
  await p.evaluate(() => { const W = window.__W(), G = W.G; window.__auto = () => ({ fwd: 0, side: 0 }); document.body.classList.add('cinema'); });
  console.log('READY'); fs.writeFileSync(JD + '/READY', '1'); let frozen = false;
  while (true) { const js = fs.readdirSync(JD).filter(f => f.endsWith('.json')).sort(); if (!js.length) { await new Promise(r => setTimeout(r, 700)); continue; }
    const jf = JD + '/' + js[0]; let J; try { J = JSON.parse(fs.readFileSync(jf, 'utf8')); } catch (e) { await new Promise(r => setTimeout(r, 300)); continue; } fs.renameSync(jf, jf + '.run'); const t0 = Date.now();
    try { if (J.quit) { fs.writeFileSync(jf + '.done', 'bye'); break; } fs.mkdirSync(J.out, { recursive: true });
      if (frozen) { await p.evaluate(() => window.__unfreeze()); frozen = false; }
      if (J.setup) { const r = await p.evaluate(J.setup); if (r !== undefined) fs.writeFileSync(jf + '.res', JSON.stringify(r)); }
      await p.waitForTimeout(J.wait || 2500);
      await p.evaluate(cam => { window.__CAMF = cam ? eval(cam) : null; window.__T0 = null; window.__camK = window.__CAMF ? () => { const T = (performance.now() - (window.__T0 || performance.now())) / 1000; return window.__CAMF(T); } : null; }, J.cam || null);
      await p.evaluate(() => window.__freeze()); frozen = true; await p.evaluate(() => { window.__T0 = performance.now(); });
      const FS = 1000 / (J.fps || 60); for (let i = 0; i < (J.pre || 2); i++) await p.evaluate(fs_ => window.__step(fs_), FS);
      const n = J.shot ? 1 : (J.n || 60); for (let i = 0; i < n; i++) { await p.evaluate(fs_ => window.__step(fs_), FS); if (J.each) await p.evaluate(J.each); await p.screenshot({ path: `${J.out}/${J.name || 'f'}_${String(i).padStart(3, '0')}.jpg`, type: 'jpeg', quality: 93, timeout: 240000 }); }
    } catch (e) { console.log('JOBERR', e.message); fs.writeFileSync(jf + '.err', String(e.stack)); }
    fs.writeFileSync(jf + '.done', String((Date.now() - t0) / 1000)); console.log('done', js[0], (Date.now() - t0) / 1000); }
  await b.close(); })();
