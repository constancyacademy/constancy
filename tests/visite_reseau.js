// Visite réelle d'un joueur qui arrive d'un réseau sur constancy.fr (sans autostart) : ce qu'il voit, seconde par seconde, jusqu'au jeu
// node tests/visite_reseau.js page_test.html sortie_ [ig|tt|yt|safari]   (page construite par mkt.sh)
const { chromium } = require('playwright'); const path = require('path');
const UA = { ig: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 Instagram 350.0.0.0', tt: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 musical_ly_36.0.0 BytedanceWebview/d8a21c6', yt: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148', safari: 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1' };
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/vr_', who = process.argv[4] || 'ig';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, hasTouch: true, isMobile: true, userAgent: UA[who] });
  await ctx.route(/^https?:/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(1) + 's';
  await p.goto('file://' + page + '?nostat=1' + (who === 'safari' ? '' : '&s=' + who));
  let last = '', taps = 0, shot = 0;
  for (let k = 0; k < 400; k++) { await p.waitForTimeout(1500);
    const st = await p.evaluate(() => { const W = window.__W && window.__W(); const vis = el => el && el.offsetParent !== null && getComputedStyle(el).visibility !== 'hidden' && +getComputedStyle(el).opacity > 0.05;
      const txt = [...document.querySelectorAll('button,.btn,h1,h2,#plLoad,#tapgo,.tap,.ovl')].filter(vis).map(e => (e.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 40)).filter(Boolean).slice(0, 6).join(' / ');
      return { mode: W && W.G && W.G.mode, dream: !!(W && W.DREAM && W.DREAM.on), em: vis(document.getElementById('em')), ok: vis(document.getElementById('ok')), choice: !!document.querySelector('.choice'), txt, stats: (window.__stats || []).slice(-3).join(',') }; });
    const sig = st.mode + '|' + st.dream + '|' + st.txt; if (sig !== last) { console.log(T(), JSON.stringify(st)); last = sig; if (shot < 14) await p.screenshot({ path: out + (shot++) + '.png' }); }
    // ce qu'un joueur ferait : il touche le bouton principal visible (une fois toutes les 6 s au plus), il choisit au miroir, il tape son mail
    if (st.mode === 'play') { console.log(T(), 'EN JEU'); break; }
    if (st.em) { console.log(T(), 'MUR (écran adresse)'); await p.screenshot({ path: out + 'mur.png' }); break; }
    if (k % 4 === 3 && !st.dream) { const did = await p.evaluate(() => { const vis = el => el && el.offsetParent !== null; const c = document.querySelector('.choice'); if (c && vis(c)) { c.click(); return 'choice'; } const ok = document.getElementById('ok'); if (vis(ok)) { ok.click(); return 'ok'; } for (const id of ['quick', 'tapgo', 'cont']) { const e = document.getElementById(id); if (vis(e)) { e.click(); return id; } } return ''; }); if (did) { taps++; console.log(T(), 'TOUCHE', did); } else if (taps === 0 && k > 6) { await p.touchscreen.tap(195, 500); console.log(T(), 'TOUCHE au centre'); taps++; } }
  }
  console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
