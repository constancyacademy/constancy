// V310.165 · partie gardée dans SDK.data de CrazyGames : SDK simulé (données dans une clé à part), partie jouée, stockage local du jeu vidé, rechargement → partie retrouvée
// node tests/cg_data.js dossier_du_zip_cg sortie_
const { chromium } = require('playwright'); const path = require('path');
const FAKE = `window.CrazyGames={SDK:{init:function(){return new Promise(function(r){setTimeout(r,50);});},game:{loadingStart:function(){},loadingStop:function(){},gameplayStart:function(){},gameplayStop:function(){},getInviteParam:function(){return null;},happytime:function(){},inviteLink:function(){return "";}},user:{systemInfo:{device:{type:"mobile"}}},ad:{requestAd:function(t,c){c&&c.adError&&c.adError("no");}},data:{getItem:function(k){return localStorage.getItem("__cgdata_"+k);},setItem:function(k,v){localStorage.setItem("__cgdata_"+k,String(v));window.__cgSetN=(window.__cgSetN||0)+1;},removeItem:function(k){localStorage.removeItem("__cgdata_"+k);}}}};`;
(async () => { const dir = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/cgd_';
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:/, r => /sdk\.crazygames\.com/.test(r.request().url()) ? r.fulfill({ status: 200, contentType: 'application/javascript', body: FAKE }) : r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  await p.goto('file://' + dir + '/index.html?nostat=1');
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 });
  await p.waitForTimeout(3000); await p.evaluate(() => { const W = window.__W(); W.P.day = 3; W.P.earned = (W.P.earned || 0) + 25000; W.P.cash += 25000; try { window.__T().addCash(0); } catch (e) {} }); /* une partie avancée : jour 3, +25 000 $ */
  await p.waitForFunction(() => { const v = localStorage.getItem('__cgdata_cst-partie'); return v && JSON.parse(v).day === 3; }, null, { timeout: 120000 }).catch(() => {});
  const a = await p.evaluate(() => { const v = localStorage.getItem('__cgdata_cst-partie'), o = v ? JSON.parse(v) : null; return { copie: !!v, jour: o && o.day, cash: o && o.cash, ecritures: window.__cgSetN || 0, stats: (window.__stats || []).filter(s => /cg-data/.test(s)) }; });
  console.log('ECRITURE', JSON.stringify(a));
  // le navigateur perd la partie (navigation privée, iframe vidée) : seule la copie CrazyGames reste
  require('fs').writeFileSync(dir + '/vide.html', '<!doctype html><title>vide</title>');
  await p.goto('about:blank'); await p.waitForTimeout(500); await p.goto('file://' + dir + '/vide.html'); const av = await p.evaluate(() => { const had = !!localStorage.getItem('constancy-beta-v1'); localStorage.removeItem('constancy-beta-v1'); try { sessionStorage.clear(); } catch (e) {} return { avant: had, apres: !!localStorage.getItem('constancy-beta-v1'), copie: !!localStorage.getItem('__cgdata_cst-partie') }; }); console.log('VIDAGE', JSON.stringify(av));
  await p.goto('file://' + dir + '/index.html?nostat=1'); await p.waitForTimeout(3000);
  let r = null; for (let k = 0; k < 200; k++) { await p.waitForTimeout(1500); r = await p.evaluate(() => { const W = window.__W && window.__W(); return { mode: W && W.G && W.G.mode, restaure: window.__cgDataRestore || 0, local: !!localStorage.getItem('constancy-beta-v1'), cont: !!document.getElementById('cont'), pfast: W && W.G && W.G.pfast, stats: (window.__stats || []).filter(s => /cg-data|partie-lancee|retour|coffre|jour2/.test(s)) }; }).catch(() => null); if (r && (r.mode === 'play' || r.cont)) break; }
  await p.waitForTimeout(6000); r = await p.evaluate(() => { const W = window.__W && window.__W(); return { mode: W && W.G && W.G.mode, restaure: window.__cgDataRestore || 0, jour: W && W.P && W.P.day, cash: W && W.P && W.P.cash, pfast: W && W.G && W.G.pfast, stats: (window.__stats || []).filter(s => /cg-data|partie|retour|coffre|jour/.test(s)) }; });
  console.log('APRES RECHARGEMENT', JSON.stringify(r)); await p.screenshot({ path: out + 'retour.png' }).catch(() => {});
  console.log('ERR', errs.length ? errs.slice(0, 3).join(' | ') : 'none'); await b.close(); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
