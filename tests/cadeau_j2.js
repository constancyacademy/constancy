// V310.178 (expert jeu 3/12, tâche 1 · ordre BUSINESS 19h06, point 2) · récompense du retour J2 bien visible
// Jour 1 : après la 1re livraison, la ligne « Tomorrow: $15,000 + your first scooter. » sous l'objectif, rien par-dessus ;
// carte du coffre avec le calendrier des 7 jours (jour 1 en rose) · Lendemain (dates de la sauvegarde reculées d'un jour) :
// écran de retour avec le calendrier (jour 2 en rose), « C'est parti » sans ouvrir, la ligne « Your Day 2 gift is waiting. »,
// le coffre ouvert en jeu : +15 000 $, le Scooter doré livré à côté de la voiture, jamais en vente.
// Page : zip cg construit depuis une copie de test avec window.__J2 (jamais publiée)
// node tests/cadeau_j2.js http://127.0.0.1:PORT/index.html sortie_ [tel] [fr]
const { chromium, devices } = require('playwright');
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/j2_', tel = process.argv[4] === 'tel', fr = process.argv.includes('fr'), q = '?nostat=1' + (fr ? '&lang=fr' : '');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(tel ? Object.assign({}, devices['iPhone 13'], { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1 }) : { viewport: { width: 1280, height: 720 } });
  await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) errs.push('console: ' + m.text()); });
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's', fails = []; const ok = (c, m) => { console.log((c ? 'OK   ' : 'ÉCHEC ') + m); if (!c) fails.push(m); };
  const tap = async () => { if (tel) await p.touchscreen.tap(200, 600); else await p.mouse.click(640, 500); };
  const st = () => p.evaluate(() => window.__stats || []);
  const line = () => p.evaluate(() => { const e = document.getElementById('j2L'), mg = document.getElementById('mainGoal'); if (!e) return null; const r = e.getBoundingClientRect(), cs = getComputedStyle(e), mcs = mg ? getComputedStyle(mg) : null;
    const vis = cs.display !== 'none' && r.width > 0 && (!mcs || (mcs.visibility !== 'hidden' && +mcs.opacity > 0.05));
    /* tout ce qui est affiché en même temps et passe sur la ligne */ const hit = [...document.querySelectorAll('#help.on,#mission,#zoneT,#minimap,.chestc,#talkie,#lookCard,#guide,#notes .note-bar,#r3Ban,#txBar,#voteInv,#joy,#actions')].filter(x => { if (!x.getClientRects().length) return false; const c = getComputedStyle(x); if (c.visibility === 'hidden' || +c.opacity < 0.05 || c.display === 'none') return false; const q = x.getBoundingClientRect(); return q.width > 0 && !(q.right <= r.left || q.left >= r.right || q.bottom <= r.top || q.top >= r.bottom); }).map(x => x.id || x.className);
    return { txt: e.textContent, vis, rect: [Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height)], hit, pe: cs.pointerEvents }; });
  const cal = sel => p.evaluate(s => { const c = document.querySelector(s + ' .cal7'); if (!c) return null; return [...c.children].map(i => ({ cls: i.className, t: i.innerText.replace(/\n+/g, ' ') })); }, sel);
  const deliver = async () => { await p.waitForFunction(() => { const G = window.__J2().G; return G.mission && G.mission.type === 'livraison' && G.mode === 'play' && !window.__W().CINE.on; }, null, { timeout: 120000 });
    await p.evaluate(async () => { const G = window.__J2().G, M = G.mission; const c = G.onFoot ? G.me : G.car; c.x = M.dx + 2; c.z = M.dz + 2; c.v = 0; await new Promise(z => setTimeout(z, 1500)); }); console.log('LIVRAISON', T()); };

  // ---------- JOUR 1 ----------
  await p.goto(url + q); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); console.log('EN JEU', T()); await tap();
  await p.waitForFunction(() => { const G = window.__J2().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 120000 }); await p.waitForTimeout(3000);
  let L = await line(); ok(L && !L.vis, 'pas de ligne pendant la 1re livraison (' + JSON.stringify(L && L.txt) + ')');
  await deliver(); await p.waitForTimeout(2500);
  /* le message de Thomas (passé comme un joueur, « Skip ») et la carte « Make it yours » (« Later ») passent d'abord : on attend la ligne visible, objectif affiché */
  const clear = async (ms) => { const e0 = Date.now(); while (Date.now() - e0 < ms) { const r = await p.evaluate(() => { const W = window.__W(), G = window.__J2().G; try { const sk = document.querySelector('.cskip'); if (W.CINE.on && sk && W.CINE.t > 3.5) sk.click(); } catch (e) {} const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); const gs = document.getElementById('gSkip'); if (gs) gs.click(); const e = document.getElementById('j2L'), mg = document.getElementById('mainGoal'); return !W.CINE.on && G.mode === 'play' && !document.getElementById('lookCard') && e && getComputedStyle(e).display !== 'none' && mg && getComputedStyle(mg).visibility !== 'hidden' && +getComputedStyle(mg).opacity > 0.5; }); if (r) return true; await p.waitForTimeout(700); } return false; };
  console.log('ÉCRAN LIBRE', await clear(150000), T()); await p.waitForTimeout(1500);
  for (let k = 0; k < 25; k++) { L = await line(); if (L && L.vis) break; await clear(3000); await p.waitForTimeout(800); } console.log('LIGNE J1', JSON.stringify(L));
  ok(L && L.vis && (fr ? /^Demain : 15\s000\s\$ \+ ton premier scooter\.$/.test(L.txt) : /^Tomorrow: \$15,000 \+ your first scooter\.$/.test(L.txt)), 'ligne sous l\'objectif : ' + JSON.stringify(L && L.txt));
  ok(L && !L.hit.length && L.pe === 'none', 'rien ne passe sur la ligne, aucun toucher pris (' + JSON.stringify(L && L.hit) + ')');
  ok((await st()).includes('j2-promesse-vue'), 'stat j2-promesse-vue'); await p.screenshot({ path: out + 'promesse.png' });
  const cp = await p.evaluate(() => { try { return window.__J2().coupePrice(); } catch (e) { return null; } }); console.log('PRIX COUPÉ', cp);
  // carte du coffre (fin du Jour 1) : celle que montre cj2Show
  console.log('MODE AVANT CARTE', await p.evaluate(() => window.__J2().G.mode + ' chestDay=' + window.__J2().P.chestDay)); await p.evaluate(() => { const X = window.__J2(); X.CJ2.go = 1; X.chestCard(); X.CJ2.go = 0; }); await p.waitForTimeout(900);
  const c1 = await cal('.chestc'), ct1 = await p.evaluate(() => { const d = document.querySelector('.chestc'); return d ? d.innerText.replace(/\n+/g, ' · ') : ''; });
  console.log('CARTE COFFRE', JSON.stringify(ct1)); console.log('CALENDRIER J1', JSON.stringify(c1)); await p.screenshot({ path: out + 'carte_coffre.png' });
  const calOk = (c, cur) => c && c.length === 7 && c[cur - 1].cls.includes('cur') && c.filter(x => x.cls.includes('cur')).length === 1 && /15[,\s]000/.test(c[1].t) && /🛵/.test(c[1].t) && /450/.test(c[2].t) && /600/.test(c[3].t) && /750/.test(c[4].t) && /900/.test(c[5].t) && /5[,\s]000/.test(c[6].t) && /◆100/.test(c[6].t);
  ok(calOk(c1, 1), 'calendrier des 7 jours sur la carte, jour 1 en rose, montants réels (15 000 $ + scooter, 450, 600, 750, 900, 5 000 $ + 100 Néons)');
  ok(fr ? /15\s000\s\$ \+ ton premier scooter/.test(ct1) : /\$15,000 \+ your first scooter/.test(ct1), 'la carte annonce 15 000 $ + le scooter');
  const cb = await p.evaluate(() => { const d = document.querySelector('.chestc'); if (!d) return [-1, 0, 0]; const r = d.getBoundingClientRect(); return [Math.round(r.left), Math.round(r.right), innerWidth]; }); ok(cb[0] >= 0 && cb[1] <= cb[2], 'carte dans l\'écran ' + JSON.stringify(cb));
  await p.waitForTimeout(6500);

  // ---------- LENDEMAIN : dates de la sauvegarde reculées d'un jour ----------
  const before = await p.evaluate(() => { const X = window.__J2(); const k = 'constancy-beta-v1', d = JSON.parse(localStorage.getItem(k)), t = X.todayStr(), y = X.yesterdayStr();
    for (const o of [d, X.P]) { ['lastDate', 'chestDay', 'chestPromise'].forEach(f => { if (o[f] === t) o[f] = y; }); o.playDates = (o.playDates || []).map(x => x === t ? y : x); if (o.history) o.history.forEach(h => { if (h.date === t) h.date = y; }); } localStorage.setItem(k, JSON.stringify(d)); return { cash: d.cash, chestDay: d.chestDay, deliveries: d.deliveries }; });
  console.log('SAUVEGARDE RECULÉE', JSON.stringify(before));
  await p.goto(url + q); const ecr = await p.waitForFunction(() => { const b = document.getElementById('chestGo'); return b && b.getClientRects().length && !document.getElementById('plLoad'); }, null, { timeout: 900000 }).then(() => true).catch(() => false);
  ok(ecr, 'écran de retour ouvert sur le coffre ' + T()); await p.waitForTimeout(1500);
  const c2 = await cal('#screen .chestw'), bt = await p.evaluate(() => (document.getElementById('chestGo') || {}).textContent || '');
  console.log('CALENDRIER RETOUR', JSON.stringify(c2), 'BOUTON', JSON.stringify(bt)); await p.screenshot({ path: out + 'retour.png' });
  ok(calOk(c2, 2) && c2[0].cls.includes('on'), 'calendrier sur l\'écran de retour, jour 2 en rose, jour 1 coché');
  ok(fr ? /15\s000\s\$ \+ scooter/.test(bt) : /\$15,000 \+ scooter/.test(bt), 'bouton : ' + JSON.stringify(bt));
  // « C'est parti » sans ouvrir : la ligne devient « Your Day 2 gift is waiting. »
  await p.evaluate(() => { const w = document.getElementById('wgo'); if (w) w.click(); });
  await p.waitForFunction(() => window.__J2().G.mode === 'play' && window.__J2().G.started, null, { timeout: 60000 }).catch(() => {}); await p.waitForTimeout(2500);
  console.log('ÉCRAN LIBRE RETOUR', await clear(90000), T());
  for (let k = 0; k < 25; k++) { L = await line(); if (L && L.vis && !L.hit.length) break; await clear(3000); await p.waitForTimeout(800); } console.log('LIGNE RETOUR', JSON.stringify(L));
  ok(L && L.vis && (fr ? L.txt === "Ton cadeau du Jour 2 t'attend." : L.txt === 'Your Day 2 gift is waiting.'), 'ligne au retour : ' + JSON.stringify(L && L.txt)); ok(L && !L.hit.length, 'rien sur la ligne au retour (' + JSON.stringify(L && L.hit) + ')');
  ok((await st()).includes('j2-retour-ligne-vue'), 'stat j2-retour-ligne-vue'); await p.screenshot({ path: out + 'retour_ligne.png' });
  // le coffre s'ouvre en jeu (carte en haut de l'écran) : +15 000 $, scooter livré à côté
  const toast = await p.waitForFunction(() => !!document.querySelector('.chestt #chestGo'), null, { timeout: 30000 }).then(() => true).catch(() => false);
  const cash0 = await p.evaluate(() => window.__J2().P.cash);
  if (toast) await p.evaluate(() => document.querySelector('.chestt #chestGo').click()); else await p.evaluate(() => window.__J2().chestOpen());
  console.log('COFFRE', toast ? 'carte en jeu' : 'ouvert à la main');
  await p.waitForFunction(() => (window.__stats || []).includes('j2-vehicule-livre'), null, { timeout: 30000 }).catch(() => {}); await p.waitForTimeout(1500);
  const o = await p.evaluate(() => { const X = window.__J2(), G = X.G, P = X.P, r = X.rentals.find(r => r.mine === 'scootj2'), c = G.onFoot ? G.me : G.car; return { cash: P.cash, veh: P.veh, r: r ? { d: Math.round(Math.hypot(r.x - c.x, r.z - c.z) * 10) / 10 } : null, aide: (document.getElementById('help') || {}).textContent || '', ligne: (document.getElementById('j2L') || {}).textContent }; });
  console.log('APRÈS OUVERTURE', JSON.stringify(o));
  ok(o.cash - cash0 >= 15000 && o.cash - cash0 < 15500, '+15 000 $ crédités (' + cash0 + ' → ' + o.cash + ')'); ok((o.veh || []).includes('scootj2'), 'Scooter doré au garage');
  ok(o.r && o.r.d > 1.8 && o.r.d < 5, 'scooter livré à côté (' + (o.r && o.r.d) + ' m)'); ok(/scooter/i.test(o.aide), 'message : ' + JSON.stringify(o.aide)); ok(!o.ligne, 'la ligne s\'efface une fois le coffre ouvert');
  const sts = await st(); ok(sts.includes('j2-coffre-ouvert') && sts.includes('coffre-j2-ouvert') && sts.includes('j2-vehicule-livre'), 'stats j2-coffre-ouvert, coffre-j2-ouvert, j2-vehicule-livre');
  await p.evaluate(() => { const X = window.__J2(), G = X.G, r = X.rentals.find(r => r.mine === 'scootj2'); if (!r) return; const c = G.car; G.camYaw = 0; }); await p.waitForTimeout(800); await p.screenshot({ path: out + 'scooter.png' });
  // monter dessus : stat j2-vehicule
  const ride = await p.evaluate(async () => { const X = window.__J2(), G = X.G, W = window.__W(); try { if (!G.onFoot) W.toggleCar(); } catch (e) {} await new Promise(z => setTimeout(z, 2500)); const r = X.rentals.find(r => r.mine === 'scootj2'); if (!r) return 'pas de scooter'; G.me.x = r.x + 0.8; G.me.z = r.z; await new Promise(z => setTimeout(z, 600)); try { W.toggleCar(); } catch (e) { return 'toggle ' + e.message; } await new Promise(z => setTimeout(z, 2500)); return { kind: G.ride && G.ride.kind, mine: G.ride && G.ride.mine, onFoot: G.onFoot }; });
  console.log('MONTÉ', JSON.stringify(ride)); ok((await st()).includes('j2-vehicule'), 'stat j2-vehicule (monté sur le scooter)'); await p.screenshot({ path: out + 'scooter_monte.png' });
  // jamais en vente : pas dans la concession pour un joueur qui ne l'a pas
  const vente = await p.evaluate(() => { const X = window.__J2(), P = X.P, v = P.veh.slice(); P.veh = P.veh.filter(x => x !== 'scootj2'); X.openAgency('2r'); const t = document.getElementById('screen').innerText; X.vehBuy('scootj2'); const bought = P.veh.includes('scootj2'); P.veh = v; X.resume(); return { liste: /Golden scooter|Scooter doré/.test(t), bought }; });
  ok(!vente.liste && !vente.bought, 'jamais en vente (concession, achat refusé) ' + JSON.stringify(vente));
  console.log('NON TRADUIT', JSON.stringify((await p.evaluate(() => window.__i18nMiss ? window.__i18nMiss() : [])).filter(k => /scooter|Demain|cadeau|coffre|Jour/i.test(k))));
  ok(!errs.length, 'erreurs de page : ' + (errs.length ? errs.slice(0, 5).join(' | ') : 'aucune'));
  console.log(fails.length ? 'RÉSULTAT : ' + fails.length + ' échec(s)' : 'RÉSULTAT : tout est bon', T()); await b.close(); process.exit(fails.length ? 1 : 0); })();
