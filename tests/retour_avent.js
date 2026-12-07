// V310.204 · lot B : le joueur qui revient un autre jour réel voit sa carte du jour (coffre ou série) puis la case du calendrier de l'Avent, un toucher chacune, jamais d'achat
// Le jeu tourne tel quel (file://) · on lance la partie, puis on fait comme si la dernière partie datait d'hier (playDates, chestDay) et on remet la carte à zéro
// node tests/retour_avent.js dossier_build sortie_ [pc] [serie]   (serie = coffre déjà ouvert : carte « Ta série continue »)
const fs = require('fs'), path = require('path'); const { chromium } = require('playwright');
const dir = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/ra_', pc = process.argv.includes('pc'), serie = process.argv.includes('serie');
(async () => {
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 }, locale: 'en-US' } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, locale: 'en-US' }); await ctx.route(/^https?:/, r => r.abort());
  await ctx.addInitScript(() => Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }));
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('file://' + dir + '/index.html?nostat=1&noprologue=1', { timeout: 300000 });
  await p.waitForFunction(() => { try { return window.__W().G.mode === 'play' && !document.getElementById('plLoad'); } catch (e) { return false; } }, null, { timeout: 900000, polling: 1000 }).catch(() => {});
  await p.waitForTimeout(3000);
  const st0 = await p.evaluate(s => { const W = window.__W(), P = W.P, d = new Date(Date.now() - 864e5), y = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
    document.querySelectorAll('.chestc,#lookCard').forEach(e => e.remove()); P.playDates = [y]; P.chestDay = y; P.retDay = null; P.day = 2; P.deliveries = Math.max(1, P.deliveries || 0); P.chestOpen = s ? 1 : 0; P.advent = {}; window.__cash0 = P.cash; return { y, cash: P.cash }; }, serie);
  let card = null; for (let k = 0; k < 40 && !card; k++) { await p.waitForTimeout(500); card = await p.evaluate(() => { const c = document.querySelector('.retc'); return c ? c.innerText.replace(/\s+/g, ' ') : null; }); }
  await p.evaluate(() => { const g = document.getElementById('retGo'); if (g) g.click(); }); /* clic d'abord : sur ordinateur (rendu logiciel) la capture prend plus de 12 s et la carte se range toute seule avant le clic */
  await p.screenshot({ path: out + 'carte.png' }).catch(() => {});
  let adv = null; for (let k = 0; k < 20 && !adv; k++) { await p.waitForTimeout(500); adv = await p.evaluate(() => { const c = document.querySelector('.advc'); return c ? c.innerText.replace(/\s+/g, ' ') : null; }); }
  await p.evaluate(() => { const g = document.getElementById('advGo'); if (g) g.click(); }); await p.screenshot({ path: out + 'avent.png' }).catch(() => {}); await p.waitForTimeout(1200);
  const st1 = await p.evaluate(() => { const W = window.__W(), P = W.P; return { cash: P.cash, gain: P.cash - window.__cash0, chest: P.chestOpen, advent: P.advent, j2: (document.getElementById('j2L') || {}).textContent || '', stats: (window.__stats || []).filter(s => /jour2|coffre|avent/.test(s)) }; });
  await p.screenshot({ path: out + 'apres.png' }).catch(() => {});
  const fr = /Jour|Ton coffre|Ta série|Ouvrir|Calendrier|décembre|véhicule|Demain/;
  const advDay = (() => { const d = new Date(); return d.getMonth() === 11 && d.getDate() <= 24 ? d.getDate() : 0; })();
  console.log('CARTE', JSON.stringify(card)); console.log('AVENT', JSON.stringify(adv)); console.log('APRÈS', JSON.stringify(st1));
  let ok = !!card && !fr.test(card || '') && (!advDay || (!!adv && !fr.test(adv))) && (serie || st1.chest === 1) && (!advDay || (st1.advent || {})[advDay] === 1) && !errs.length;
  console.log((errs.length ? 'KO ' : 'OK ') + 'ERREURS ' + (errs.length ? errs.slice(0, 3).join(' | ') : '0'));
  console.log(ok ? 'RETOUR AVENT : VERT' : 'RETOUR AVENT : ROUGE'); await b.close(); process.exit(ok ? 0 : 1);
})().catch(e => { console.log('ERREUR', e.message); process.exit(1); });
