// V310.223b · Porte GameSnacks : SDK simulé (storage, game, audio, ad), en-tête de la porte (tools/mkportail.py) injecté avant le jeu
// Vérifie : firstFrameReady puis ready, aucune requête http(s), sauvegarde dans GameSnacks.storage, pub « next » après une livraison et la chaîne qui repart, pause/reprise
// node tests/gamesnacks.js page_test.html
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const GSH = /GSH = """<script>([\s\S]*?)<\/script>/.exec(fs.readFileSync(path.join(__dirname, '..', 'tools', 'mkportail.py'), 'utf8'))[1];
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 1280, height: 720 } }); const net = []; ctx.on('request', r => { if (/^https?:/.test(r.url())) net.push(r.url().slice(0, 90)); }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); window.CONSTANCY_PORTAIL = 'gs'; const L = window.__gsLog = []; const st = {};
    window.GameSnacks = { storage: { getItem: k => (k in st ? st[k] : null), setItem: (k, v) => { st[k] = String(v); L.push('set:' + k); }, removeItem: k => { delete st[k]; }, clear: () => {} },
      game: { firstFrameReady: () => L.push('firstFrameReady'), ready: () => L.push('ready'), onPause: f => { window.__gsP = f; }, onResume: f => { window.__gsR = f; } },
      audio: { isEnabled: true, subscribe: f => { window.__gsA = f; } },
      ad: { break: o => { L.push('break:' + o.type); setTimeout(() => { try { o.beforeAd && o.beforeAd(); } catch (e) {} setTimeout(() => { try { o.afterAd && o.afterAd(); o.adBreakDone && o.adBreakDone({ breakStatus: 'viewed' }); } catch (e) {} L.push('break-done'); }, 2500); }, 300); } } }; });
  await ctx.addInitScript(GSH);
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 140)));
  await p.goto('file://' + path.resolve(process.argv[2]) + '?portail=gs&noprologue=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 600000, polling: 300 }); const t0 = Date.now();
  let lastM = null, mT = 0;
  for (let k = 0; k < 160; k++) { const t = (Date.now() - t0) / 1000; const st = await p.evaluate(() => { const G = window.__CAP().G, M = G.mission; return { m: M ? M.type + (M.chain || '') : null }; });
    if (st.m !== lastM) { lastM = st.m; mT = t; } if (st.m && /^livraison/.test(st.m) && t - mT > 12) await p.evaluate(() => { const G = window.__CAP().G, M = G.mission; if (!M || M.dx == null) return; const o = G.onFoot ? G.me : G.car; o.x = M.dx + 3; o.z = M.dz + 1; o.v = 0; });
    await p.evaluate(() => { const bt = document.querySelector('#lookCard button, .chestc button'); if (bt) bt.click(); });
    if (k % 30 === 0) console.log(t.toFixed(0), JSON.stringify(await p.evaluate(() => [...new Set(window.__gsLog)].slice(0, 12))), JSON.stringify(await p.evaluate(() => (window.__stats || []).filter(s => /pub-gs|gs-|livraison-[0-9]|mission-enchainee|commande-auto/.test(s)))));
    await p.waitForTimeout(1000); }
  const pr = await p.evaluate(async () => { const G = window.__CAP().G; const m0 = G.mode; window.__gsP && window.__gsP(); await new Promise(r => setTimeout(r, 1500)); const m1 = G.mode; window.__gsR && window.__gsR(); window.__gsA && window.__gsA(false); const mute = !!window.__gsMute; window.__gsA && window.__gsA(true); return { avant: m0, pause: m1, muteQuandCoupe: mute, apres: !!window.__gsMute }; });
  console.log('PAUSE', JSON.stringify(pr));
  const L = await p.evaluate(() => window.__gsLog); console.log('SDK', JSON.stringify({ firstFrameReady: L.indexOf('firstFrameReady'), ready: L.indexOf('ready'), sauvegardes: L.filter(x => /^set:/.test(x)).length, pubs: L.filter(x => x === 'break:next').length, pubsFinies: L.filter(x => x === 'break-done').length }));
  console.log('RESEAU', net.length, JSON.stringify([...new Set(net)].slice(0, 6)));
  console.log('erreurs', errs.length, errs.slice(0, 2).join(' | ')); await b.close(); })();
