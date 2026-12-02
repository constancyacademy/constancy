// V310.160 (sprint 2/12, suite du Jour 1) · porte cg, téléphone 390×844, Jour 1 joué en accéléré : livraisons 1 à 4 (taxi et incendie compris),
// puis la suite : liste des missions enchaînées après la 4e livraison (au moins 8, jamais 2 identiques d'affilée, jamais 2 en même temps),
// annonce de chaque étape, GPS sur la mission, bouton de la coupé caché pendant la suite puis rendu, erreurs de page, captures de 3 étapes.
// Usage : node tests/suite_j1.js <index.html déjà patché> [préfixe_des_captures]
//   (construit une copie de test avec window.__J1S, jamais publiée, puis le zip cg avec tools/mkportail.py · prérequis : /tmp/three128/package)
const { chromium } = require('playwright'); const fs = require('fs'), path = require('path'), http = require('http'), cp = require('child_process');
(async () => { const src = path.resolve(process.argv[2] || 'index.html'), out = process.argv[3] || '/tmp/suite_j1_', REPO = path.resolve(__dirname, '..'), W = fs.mkdtempSync(path.join(require('os').tmpdir(), 'sj1b_'));
  let s = fs.readFileSync(src, 'utf8'); const A = 'window.__W = () => ({'; if (s.split(A).length !== 2) throw new Error('ancre window.__W');
  s = s.replace(A, 'window.__J1S = () => ({ get G() { return G; }, get P() { return P; }, J1S, TX, FIRE, CT, REXE, CY, VOL, CINE, coupeGoalOn, j1sLock, j1sFaites, fireEnd, txEnd, ctEnd, endMission, rexEscEnd, gpsTarget, toggleCar, get destBeacon() { return destBeacon; } });\n' + A);
  fs.writeFileSync(W + '/index.html', s);
  cp.execFileSync('python3', [REPO + '/tools/mkportail.py', W + '/index.html', 'cg', 'test-suite-j1'], { env: { ...process.env, OUT: W }, stdio: 'inherit' });
  const B = W + '/build_cg', en = path.join(path.dirname(src), 'assets/i18n/en.json'); if (fs.existsSync(en)) fs.copyFileSync(en, B + '/assets/i18n/en.json'); /* le dictionnaire patché à côté de l'index.html testé */
  const MIME = { '.html': 'text/html; charset=utf-8', '.js': 'application/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.glb': 'model/gltf-binary', '.gltf': 'model/gltf+json', '.bin': 'application/octet-stream', '.mp3': 'audio/mpeg', '.ogg': 'audio/ogg', '.m4a': 'audio/mp4', '.wav': 'audio/wav', '.svg': 'image/svg+xml', '.css': 'text/css', '.woff2': 'font/woff2', '.ktx2': 'image/ktx2' };
  const srv = http.createServer((q, r) => { let f = decodeURIComponent(q.url.split('?')[0]); if (f.endsWith('/')) f += 'index.html'; const fp = path.join(B, f); if (!fp.startsWith(B) || !fs.existsSync(fp) || fs.statSync(fp).isDirectory()) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': MIME[path.extname(fp).toLowerCase()] || 'application/octet-stream' }); fs.createReadStream(fp).pipe(r); });
  await new Promise(z => srv.listen(0, '127.0.0.1', z)); const url = `http://127.0.0.1:${srv.address().port}/index.html`;
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 1 }); await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort());
  await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource|net::ERR/.test(m.text())) errs.push('console: ' + m.text()); });
  const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's', wait = ms => p.waitForTimeout(ms);
  await p.goto(url + '?nostat=1'); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 }); console.log('EN JEU', T());
  await p.touchscreen.tap(195, 420).catch(() => {});
  const miss0 = new Set(await p.evaluate(() => window.__i18nMiss ? window.__i18nMiss() : []));
  /* état : missions actives (pour « jamais deux à la fois »), suite, bandeau et bouton de la coupé */
  const S = () => p.evaluate(() => { const X = window.__J1S(), G = X.G, M = G.mission, act = [];
    if (M) act.push(M.type + (M.eclair ? '-express' : M.chain ? '#' + M.chain : '')); if (G.race) act.push('course'); if (X.TX.on) act.push('taxi'); if (X.FIRE.on && X.FIRE.st !== 'done') act.push('feu'); if (X.CT.on && X.CT.fin == null) act.push('citerne'); if (X.REXE.on) act.push('rex'); if (X.CY.on) act.push('cyclone'); if (X.VOL.on) act.push('volcan');
    const cb = document.getElementById('coupeBtn'); return { act, j1N: G.j1N || 0, on: X.J1S.on, done: X.J1S.done, k: X.J1S.k, cur: X.J1S.cur, log: X.J1S.log.slice(), pied: !!G.onFoot, cine: !!X.CINE.on, mode: G.mode, cash: Math.round(X.P.cash), lock: X.j1sLock(), btn: !!(cb && !cb.classList.contains('hidden')), mainT: (document.getElementById('mainT') || {}).textContent || '', aide: ((document.getElementById('help') || {}).textContent || '').slice(0, 120), look: !!document.getElementById('lookCard') }; });
  /* le joueur « accéléré » : il finit la mission en cours (téléportation sur la balise, ou fin réussie directe pour les poursuites) */
  const finish = () => p.evaluate(() => { const X = window.__J1S(), G = X.G, M = G.mission, c = G.car; const tp = (x, z) => { const o = G.onFoot ? G.me : c; o.x = x + 1.5; o.z = z + 1.5; if (!G.onFoot) c.v = 0; };
    if (M && M.type === 'livraison') { tp(M.dx, M.dz); return 'livraison'; } if (M && M.type === 'vtc') { if (M.stage === 0) tp(M.px - 1.5, M.pz - 1.5); else tp(M.dx - 1.5, M.dz - 1.5); return 'vtc' + M.stage; }
    if (M && (M.type === 'voisin' || M.type === 'mamie' || M.type === 'run' || M.type === 'club')) { X.endMission(true); return M.type; }
    if (G.race) { tp(G.race.x - 1.5, G.race.z - 1.5); return 'course'; } if (X.TX.on) { X.txEnd(true); return 'taxi'; } if (X.CT.on && X.CT.fin == null) { X.ctEnd(true); return 'citerne'; } if (X.REXE.on) { X.rexEscEnd(true); return 'rex'; }
    if (X.FIRE.on && X.FIRE.st !== 'done') { X.fireEnd(true); return 'feu'; } return null; });
  const remonte = () => p.evaluate(() => { const X = window.__J1S(), G = X.G; if (G.onFoot && !G.mission && !G.entering && G.mode === 'play' && !X.CINE.on) { try { X.toggleCar(); } catch (e) {} return true; } return false; });
  /* 1. Jour 1 jusqu'à la 4e livraison */
  await p.waitForFunction(() => { const G = window.__J1S().G; return G.mission && G.mission.type === 'livraison'; }, null, { timeout: 120000 }); await wait(6000);
  await p.evaluate(() => { window.__J1S().P.proloM1 = 1; }); /* la cinématique du drone est sautée */
  let two = 0, last = '', tA = Date.now(), seen = 0;
  while (Date.now() - tA < 600000) { const st = await S(); if (st.act.length > 1) two++; const key = st.act.join('+') + '|' + st.j1N + '|' + st.on; if (key !== last) { last = key; console.log('  J1', T(), JSON.stringify({ act: st.act, j1N: st.j1N, cash: st.cash, btn: st.btn, mainT: st.mainT, aide: st.aide })); }
    if (st.on) break; if (st.look) { await p.evaluate(() => { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); }); await wait(500); continue; }
    if (st.act.length && !st.cine && st.mode === 'play') { if (++seen > 3) { const r = await finish(); if (r) { seen = 0; console.log('  fini', r, T()); } } } else { seen = 0; if (st.pied && !st.cine) await remonte(); }
    await wait(500); }
  const st0 = await S(); console.log('SUITE LANCÉE', st0.on ? 'oui' : 'NON', 'après', st0.j1N, 'livraisons enchaînées (4e livraison = chaîne n°3)', T(), '· deux à la fois avant la suite :', two);
  /* 2. la suite : on relève chaque mission enchaînée */
  const steps = [], shots = [], gps = [], anns = []; let two2 = 0, btnPend = 0, k0 = 0, tS = Date.now(), lastAct = '', pied0 = 0, lastAnn = '';
  while (Date.now() - tS < 900000) { const st = await S(); if (st.act.length > 1) { two2++; console.log('  DEUX À LA FOIS', JSON.stringify(st.act)); }
    if (st.on && !st.done && st.btn) btnPend++; if (/^Mission \d\/\d ·/.test(st.aide) && st.aide !== lastAnn) { lastAnn = st.aide; anns.push(st.aide); }
    if (st.act.join('+') !== lastAct) { lastAct = st.act.join('+'); console.log('  SUITE', T(), JSON.stringify({ act: st.act, k: st.k, cur: st.cur, cash: st.cash, btn: st.btn, mainT: st.mainT, aide: st.aide })); }
    if (st.done) break;
    if (st.k > k0 && st.cur) { k0 = st.k; steps.push({ n: st.k, m: st.cur, t: T() }); await wait(1800);
      const g = await p.evaluate(() => { const X = window.__J1S(), G = X.G, M = G.mission, t = X.gpsTarget(), d = X.destBeacon; if (!t) return { ok: false, why: 'aucune cible' }; let ex = null; if (M && M.type === 'livraison') ex = [M.dx, M.dz]; else if (M && M.type === 'mamie') ex = [M.agent.x, M.agent.z]; else if (d && d.visible) ex = [d.position.x, d.position.z]; return { ok: !!ex && Math.hypot(t.x - ex[0], t.z - ex[1]) < 1, t: [Math.round(t.x), Math.round(t.z)] }; });
      gps.push({ n: st.k, m: st.cur, ...g });
      if (shots.length < 3 && !shots.some(x => x.m === st.cur)) { const f = out + 'etape' + st.k + '_' + st.cur + '.png'; await p.screenshot({ path: f }); shots.push({ m: st.cur, f }); }
      const r = await finish(); console.log('  fini', r, T()); await wait(800); continue; }
    if (st.cur && st.act.length) { const r = await finish(); if (r) console.log('  fini (encore)', r, T()); }
    if (st.pied && !st.act.length) { if (!pied0) pied0 = Date.now(); else if (Date.now() - pied0 > 3000) { await remonte(); pied0 = 0; } } else pied0 = 0;
    await wait(500); }
  await wait(1500); const fin = await S();
  const log = fin.log, rep = log.filter((m, i) => i && m === log[i - 1]).length, kinds = new Set(log).size;
  console.log('MISSIONS ENCHAÎNÉES APRÈS LA 4e LIVRAISON', log.length, JSON.stringify(log));
  console.log('  types différents :', kinds, '· deux identiques d\'affilée :', rep, '· deux missions en même temps :', two2, '· bouton coupé visible pendant la suite :', btnPend, 'fois');
  console.log('ANNONCES', anns.length, 'pour', log.length, 'missions', JSON.stringify(anns)); console.log('GPS', JSON.stringify(gps));
  console.log('FIN DE LA SUITE', JSON.stringify({ done: fin.done, cash: fin.cash, btn: fin.btn, mainT: fin.mainT, aide: fin.aide }), T());
  console.log('CAPTURES', JSON.stringify(shots.map(x => x.f)));
  console.log('STATS', JSON.stringify(await p.evaluate(() => (window.__stats || []).filter(x => /j1s|j1-|eclair|course|citerne|taxi|vtc|demenagement|rex/.test(x)))));
  console.log('FRANÇAIS NON TRADUIT (nouveau)', JSON.stringify((await p.evaluate(() => window.__i18nMiss ? window.__i18nMiss() : [])).filter(k => !miss0.has(k))));
  const okAll = log.length >= 8 && !rep && !two2 && !btnPend && fin.done && !errs.length && gps.every(g => g.ok);
  console.log('ERR', errs.length ? errs.slice(0, 6).join(' | ') : 'none'); console.log(okAll ? 'RÉSULTAT OK' : 'RÉSULTAT À REVOIR');
  await b.close(); srv.close(); try { fs.rmSync(W, { recursive: true, force: true }); } catch (e) {} process.exit(okAll ? 0 : 1); })().catch(e => { console.error('ÉCHEC', e); process.exit(2); });
