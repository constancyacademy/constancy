// V310.157 (sprint 2/12, coffre J2) · porte cg : la carte « Demain : Jour 2 et ton coffre » attend la fin de l'incendie, passe seule au moins 6 s,
// puis le lendemain (dates de la sauvegarde reculées d'un jour), l'écran de retour s'ouvre sur le coffre, un toucher l'ouvre (+3 000 $).
// Page : zip cg construit avec window.__CJ2X (copie de test, jamais publiée), voir le rapport · node tests/coffre_j2.js http://127.0.0.1:PORT/index.html sortie_ [tel]
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/cj2_', tel = process.argv[4] === 'tel';
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? Object.assign({}, devices['iPhone 13'], { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }) : { viewport: { width: 1280, height: 720 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) errs.push('console: ' + m.text()); });
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's', fails = []; const ok = (c, m) => { console.log((c ? 'OK   ' : 'ÉCHEC ') + m); if (!c) fails.push(m); };
  const tap = async () => { if (tel) await p.touchscreen.tap(200, 600); else await p.mouse.click(640, 500); };
  const st = () => p.evaluate(() => window.__stats || []);
  // état de l'écran : tout ce qui pourrait passer en même temps que la carte du coffre
  const S = () => p.evaluate(() => { const X = window.__CJ2X(), G = X.G, P = X.P, _a = (G.idle = 0), /* joueur actif : il roule, la police de l'inertie ne vient pas */ vis = sel => [...document.querySelectorAll(sel)].filter(e => e.getClientRects().length && getComputedStyle(e).opacity > 0.05 && getComputedStyle(e).visibility !== 'hidden').length;
    const zt = document.getElementById('zoneT'), sc = document.getElementById('screen');
    return { mis: G.mission ? G.mission.type + (G.mission.chain ? '#' + G.mission.chain : '') : null, tx: !!X.TX.on, feu: !!(X.FIRE.on && X.FIRE.st !== 'done'), feuSt: X.FIRE.st || '', cine: !!window.__W().CINE.on, mode: G.mode,
      coffre: vis('.chestc'), coffreIn: !!document.querySelector('.chestc.in'), cj2: !!document.querySelector('.chestc.cj2d'), autres: { guide: vis('#guide'), look: vis('#lookCard'), bulles: vis('#notes .note-bar'), aide: !!(document.getElementById('help') || {}).classList?.contains('on'), titreZone: zt ? +getComputedStyle(zt).opacity > 0.05 && getComputedStyle(zt).visibility !== 'hidden' : false, ecran: sc ? !sc.classList.contains('hidden') && sc.getClientRects().length > 0 : false, bandeaux: vis('#r3Ban,#txBar,#rexGauge,#cyGauge,#ctBar') },
      aideTxt: ((document.getElementById('help') || {}).textContent || '').slice(0, 70), promesse: P.chestPromise || null, jourCoffre: P.chestDay || null, cash: P.cash, j1N: G.j1N || 0 }; });
  const noOther = a => !a.guide && !a.look && !a.bulles && !a.aide && !a.titreZone && !a.ecran && !a.bandeaux;
  const deliver = async (k) => { await p.waitForFunction(() => { const X = window.__CJ2X(), G = X.G; return G.mission && G.mission.type === 'livraison' && G.mode === 'play' && !window.__W().CINE.on; }, null, { timeout: 120000 });
    await p.evaluate(async () => { const X = window.__CJ2X(), G = X.G, M = G.mission; const c = G.onFoot ? G.me : G.car; c.x = M.dx + 2; c.z = M.dz + 2; c.v = 0; await new Promise(z => setTimeout(z, 1500)); }); console.log('LIVRAISON', k, T()); };
  let early = 0; const watchEarly = async ms => { const e = Date.now() + ms; while (Date.now() < e) { const s = await S(); if (s.coffre) early++; await p.waitForTimeout(300); } };

  // ---------- JOUR 1 ----------
  await p.goto(url + '?nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); console.log('EN JEU', T()); await tap();
  await p.waitForFunction(() => { const G = window.__CJ2X().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 120000 }); await p.waitForTimeout(4000);
  await p.evaluate(() => { window.__CJ2X().P.proloM1 = 1; }); const miss0 = new Set(await p.evaluate(() => window.__i18nMiss ? window.__i18nMiss() : []));
  await deliver(1); await watchEarly(9000); let s = await S();
  ok(!early && !(await st()).includes('coffre-j2-vu'), 'pas de carte du coffre après la 1re livraison (avant : 2,6 s après)');
  ok(!!s.promesse && !s.jourCoffre, 'promesse gardée dans la sauvegarde dès la 1re livraison (chestPromise ' + s.promesse + ')');
  await p.waitForFunction(() => !!document.getElementById('lookCard'), null, { timeout: 60000 }).catch(() => {}); await p.evaluate(() => { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); });
  await p.evaluate(() => { const X = window.__CJ2X(), G = X.G; if (G.onFoot) { try { window.__W().toggleCar(); } catch (e) {} } });
  const txOn = await p.waitForFunction(() => window.__CJ2X().TX.on, null, { timeout: 60000 }).then(() => true).catch(() => false); console.log('TAXI', txOn ? 'lancé' : 'pas lancé', T()); await watchEarly(3000);
  if (txOn) await p.evaluate(() => window.__CJ2X().txEnd(true));
  await deliver(2); await watchEarly(2000); await deliver(3);
  const feuOn = await p.waitForFunction(() => { const F = window.__CJ2X().FIRE; return F.on && F.st !== 'done'; }, null, { timeout: 60000 }).then(() => true).catch(() => false); console.log('INCENDIE', feuOn ? 'lancé' : 'pas lancé', T());
  await watchEarly(6000); if (feuOn) await p.screenshot({ path: out + 'incendie.png' });
  ok(!early, 'aucune carte du coffre avant la fin de l\'incendie (' + early + ' relevés)');
  await p.evaluate(() => { const T = window.__cj2T = {}; setInterval(() => { const d = document.querySelector('.chestc.cj2d'), on = !!(d && d.classList.contains('in')); if (on && !T.a) { T.a = performance.now(); T.txt = d.innerText.replace(/\n+/g, ' · '); } if (!on && T.a && !T.b) T.b = performance.now(); }, 100); }); /* durée mesurée dans la page (les relevés et captures sont lents dans le cloud) */
  await p.evaluate(() => window.__CJ2X().fireEnd(true)); const tf = Date.now(); console.log('FIN DE L\'INCENDIE', T());
  let txt = '', seen = null, shot = false, gone = null, misDuring = 0, othersAt = null, lastIn = null; const log = new Set();
  while (Date.now() - tf < 150000) { s = await S(); const k = JSON.stringify([s.mis, s.coffreIn, s.autres]); if (!log.has(k)) { log.add(k); console.log('  ', ((Date.now() - tf) / 1000).toFixed(1) + 's', JSON.stringify(s)); }
    if (s.cj2 && !seen) { seen = Date.now(); othersAt = s; }
    if (seen && s.coffreIn) { lastIn = Date.now(); if (s.mis || s.tx || s.feu || !noOther(s.autres)) misDuring++; if (!shot) { shot = true; await p.waitForTimeout(600); await p.screenshot({ path: out + 'coffre_j1.png' }); } }
    if (seen && !s.coffreIn && !gone && lastIn) gone = Date.now(); if (gone && s.mis) break; await p.waitForTimeout(200); }
  const PT = await p.evaluate(() => window.__cj2T); txt = PT.txt || ''; const dur = PT.a && PT.b ? PT.b - PT.a : 0;
  ok(!!seen, 'carte du coffre affichée après la fin de l\'incendie' + (seen ? ' (' + ((seen - tf) / 1000).toFixed(1) + ' s après)' : ''));
  if (seen) { ok(!othersAt.mis && !othersAt.tx && !othersAt.feu && !othersAt.cine && noOther(othersAt.autres), 'seule à l\'écran à l\'apparition ' + JSON.stringify(othersAt.autres));
    ok(!misDuring, 'rien d\'autre pendant qu\'elle est à l\'écran (' + misDuring + ' relevés)'); ok(dur >= 6000, 'affichée ' + (dur / 1000).toFixed(1) + ' s (au moins 6 s, mesuré dans la page)'); }
  const sts = await st(); ok(sts.includes('coffre-j2-vu') && sts.includes('coffre-j2-vu-feu'), 'stats coffre-j2-vu et coffre-j2-vu-feu');
  ok(!!s.mis, 'la suite du Jour 1 reprend après la carte (' + s.mis + ')');
  console.log('TEXTE CARTE', JSON.stringify(txt)); ok(/Rex/.test(txt) && /3,000/.test(txt), 'la carte dit ce que le Jour 2 apporte (coffre +$3,000, Rex)');
  const geo = await p.evaluate(() => { const X = window.__CJ2X(), h = X.LM.home, g = X.JUNGLE.gate; return h && g ? Math.round(Math.hypot(h.x - g[0], h.z - g[1])) : null; }); console.log('DISTANCE MAISON → PORTAIL DU PARC (Rex)', geo, 'm');

  // ---------- LENDEMAIN : dates de la sauvegarde reculées d'un jour ----------
  const before = await p.evaluate(() => { const X = window.__CJ2X(); const k = 'constancy-beta-v1', d = JSON.parse(localStorage.getItem(k)), t = X.todayStr(), y = X.yesterdayStr();
    for (const o of [d, X.P]) { ['lastDate', 'chestDay', 'chestPromise'].forEach(f => { if (o[f] === t) o[f] = y; }); o.playDates = (o.playDates || []).map(x => x === t ? y : x); if (o.history) o.history.forEach(h => { if (h.date === t) h.date = y; }); } /* la partie en mémoire aussi : elle est réécrite en quittant la page */ localStorage.setItem(k, JSON.stringify(d)); return { cash: d.cash, chestDay: d.chestDay, lastDate: d.lastDate, playDates: d.playDates }; });
  console.log('SAUVEGARDE RECULÉE', JSON.stringify(before));
  await p.goto(url + '?nostat=1'); const ecr = await p.waitForFunction(() => { const b = document.getElementById('chestGo'); return b && b.getClientRects().length && !document.getElementById('plLoad'); }, null, { timeout: 900000 }).then(() => true).catch(() => false);
  ok(ecr, 'écran de retour ouvert sur le coffre (écran de chargement retiré, pas passé tout seul)' + ' ' + T()); await p.waitForTimeout(1200);
  const pre = await p.evaluate(() => { const X = window.__CJ2X(), pn = document.querySelector('#screen .panel'); return { cash: X.P.cash, premier: pn && pn.firstElementChild ? pn.firstElementChild.className : '', mode: X.G.mode, txt: pn ? pn.innerText.slice(0, 300) : '' }; });
  console.log('ÉCRAN DE RETOUR', JSON.stringify(pre)); ok(/chestw/.test(pre.premier), 'le coffre est le premier bloc de l\'écran'); await p.screenshot({ path: out + 'retour_coffre.png' });
  const bx = await p.evaluate(() => { const r = document.getElementById('chestGo').getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2]; }); if (tel) await p.touchscreen.tap(bx[0], bx[1]); else await p.mouse.click(bx[0], bx[1]);
  await p.waitForTimeout(700); await p.screenshot({ path: out + 'retour_ouvert.png' });
  const post = await p.evaluate(() => { const X = window.__CJ2X(); return { cash: X.P.cash, open: X.P.chestOpen, stats: (window.__stats || []).filter(x => /coffre|ecran-retour|portail-libere/.test(x)), rexJour: X.P.playDates.length >= 2, rex: (X.P.day || 1) }; });
  console.log('APRÈS LE TOUCHER', JSON.stringify(post)); ok(post.stats.includes('coffre-j2-ouvert'), 'stat coffre-j2-ouvert'); ok(post.cash - pre.cash === 3000, '+3 000 $ crédités (' + pre.cash + ' → ' + post.cash + ')');
  ok(post.stats.includes('coffre-j2-ecran') && !post.stats.slice(post.stats.indexOf('coffre-j2-ecran')).some(x => /portail-libere/.test(x)), 'stat coffre-j2-ecran, l\'écran de chargement ne passe pas l\'écran du coffre (pas de portail-libere après)');
  const jeu = await p.waitForFunction(() => window.__CJ2X().G.started && document.getElementById('screen').classList.contains('hidden') || window.__CJ2X().G.mode === 'play' || !!document.getElementById('guide'), null, { timeout: 20000 }).then(() => true).catch(() => false); ok(jeu, 'la partie démarre seule après l\'ouverture (un seul geste)');
  await p.waitForTimeout(3000); ok(!(await p.evaluate(() => !!document.getElementById('chestGo'))), 'pas de 2e coffre en jeu'); await p.screenshot({ path: out + 'jour2_jeu.png' });
  ok(await p.evaluate(() => { const X = window.__CJ2X(), P = X.P; return ((P.day || 1) >= 2 || (P.playDates || []).length >= 2); }), 'Rex possible au Jour 2 réel (condition de jour remplie)');
  console.log('FRANÇAIS NON TRADUIT (nouveau)', JSON.stringify((await p.evaluate(() => window.__i18nMiss ? window.__i18nMiss() : [])).filter(k => !miss0.has(k) && /coffre|Rex|Demain|Jour|chaîne|collection/i.test(k))));
  ok(!errs.length, 'erreurs de page : ' + (errs.length ? errs.slice(0, 5).join(' | ') : 'aucune'));
  console.log(fails.length ? 'RÉSULTAT : ' + fails.length + ' échec(s)' : 'RÉSULTAT : tout est bon', T()); await b.close(); process.exit(fails.length ? 1 : 0); })();
