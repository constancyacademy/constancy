// V310.156 (sprint 2/12, début propre) · porte CrazyGames : relevé toutes les 0,5 s des rectangles de tous les éléments d'interface visibles (opacité > 0.05) pendant les 60 premières secondes de jeu, puis jusqu'à la 1re livraison (et 12 s après),
// puis le retour d'un joueur qui recharge la page sans avoir livré (mission « kebab delivery » + « Mission 1 · … ») · chevauchements entre éléments qui ne doivent pas se couvrir = 0, en 390×844, 844×390 et 1280×720 · captures · 0 erreur de page
// Usage : OUT=/tmp/z python3 tools/mkportail.py <copie patchée de index.html> cg V310.xxx ; servir build_cg en http ; node tests/debut_propre.js http://127.0.0.1:PORT/index.html /tmp/dp_ [390x844,844x390,1280x720]
// Code de sortie 0 = aucun chevauchement, aucune erreur, montant de la carte NEON COUPE = compteur, 1re livraison faite à chaque format.
const { chromium } = require('playwright');
const SAMPLER = () => {
  /* collecte dans la page : boîtes visibles (fond, bordure, svg, image, canvas) et textes (rectangles exacts des nœuds texte), découpées par les parents qui masquent le débordement */
  const alpha = c => { const m = /rgba?\(([^)]+)\)/.exec(c || ''); if (!m) return 0; const p = m[1].split(/[ ,/]+/).filter(Boolean); return p.length > 3 ? parseFloat(p[3]) : 1; };
  const inter = (a, b) => ({ l: Math.max(a.l, b.l), t: Math.max(a.t, b.t), r: Math.min(a.r, b.r), b: Math.min(a.b, b.b) });
  const name = e => { if (e.id) return '#' + e.id; let a = e.parentElement, path = e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className.trim() ? '.' + e.className.trim().split(/\s+/)[0] : (e.getAttribute && e.getAttribute('class') ? '.' + e.getAttribute('class').split(/\s+/)[0] : '')); while (a && a !== document.body && !a.id) a = a.parentElement; return (a && a.id ? '#' + a.id + ' ' : '') + path; };
  const items = () => { const W = innerWidth, H = innerHeight, out = [];
    const walk = (e, op, clip, modal) => { const tg = e.tagName; if (/^(SCRIPT|STYLE|LINK|META|NOSCRIPT|TEMPLATE|BR)$/.test(tg)) return; const cs = getComputedStyle(e); if (cs.display === 'none') return; op *= +cs.opacity; if (op <= 0.05) return;
      if (e.classList && e.classList.contains('cashfly')) return; if (e.id === 'plLoad') return; /* écran de chargement qui s'efface à l'entrée en jeu : pas un élément du jeu */ /* billets qui volent vers le compteur : effet voulu, pas un élément d'interface */
      const q = e.getBoundingClientRect(), r = { l: q.left, t: q.top, r: q.right, b: q.bottom }; const isSvg = tg.toLowerCase() === 'svg'; let m = modal;
      const big = q.width * q.height > 0.6 * W * H;
      if (!m && big && /fixed|absolute/.test(cs.position) && (alpha(cs.backgroundColor) >= 0.3 || cs.backdropFilter && cs.backdropFilter !== 'none')) m = name(e); /* fond plein écran d'une carte ou d'un menu : couvre le jeu exprès */
      const vis = cs.visibility !== 'hidden';
      if (vis && !big) { const box = alpha(cs.backgroundColor) > 0.05 || cs.backgroundImage !== 'none' || (parseFloat(cs.borderTopWidth) > 0 && alpha(cs.borderTopColor) > 0.05) || (parseFloat(cs.borderBottomWidth) > 0 && alpha(cs.borderBottomColor) > 0.05) || isSvg || /^(IMG|CANVAS|VIDEO)$/.test(tg);
        if (box) { const c = inter(r, clip); if (c.r - c.l > 1 && c.b - c.t > 1) out.push({ e, k: 'box', n: name(e), c, m, op }); } }
      let c2 = clip; if (cs.overflowX !== 'visible' || cs.overflowY !== 'visible') c2 = inter(clip, r);
      if (vis && !isSvg) for (const n of e.childNodes) if (n.nodeType === 3 && n.textContent.trim()) { const rg = document.createRange(); rg.selectNodeContents(n); for (const t of rg.getClientRects()) { const e2 = t.height * 0.12; const c = inter({ l: t.left, t: t.top + e2, r: t.right, b: t.bottom - e2 }, c2); /* sans l'interlignage de la police (deux lignes qui se suivent ne se touchent pas) */ if (c.r - c.l > 1 && c.b - c.t > 1) out.push({ e, k: 'txt', n: name(e), c, m, op, s: n.textContent.trim().slice(0, 30) }); } }
      if (isSvg) return; for (const ch of e.children) walk(ch, op, c2, m); };
    walk(document.body, 1, { l: 0, t: 0, r: W, b: H }, null); return out; };
  window.__dpItems = items;
  window.__dpOverlaps = () => { const it = items(), res = [];
    for (let i = 0; i < it.length; i++) for (let j = i + 1; j < it.length; j++) { const a = it[i], b = it[j]; if (a.e === b.e || a.e.contains(b.e) || b.e.contains(a.e)) continue; const ba = a.e.closest && a.e.closest('button'); if (ba && ba === (b.e.closest && b.e.closest('button'))) continue; /* pastille posée sur son propre bouton (point rouge du téléphone) */ if (a.m !== b.m) continue; /* sous une carte plein écran : couvert exprès */
      const c = inter(a.c, b.c), w = c.r - c.l, h = c.b - c.t; if (w < 2 || h < 2) continue; if (a.k === 'box' && b.k === 'box' && w * h < 20) continue;
      const ka = a.n + (a.k === 'txt' ? ' «' + a.s + '»' : ''), kb = b.n + (b.k === 'txt' ? ' «' + b.s + '»' : ''); res.push({ p: ka < kb ? ka + ' ⟂ ' + kb : kb + ' ⟂ ' + ka, w: Math.round(w), h: Math.round(h) }); }
    return { n: it.length, o: res }; };
  window.__dpLog = { seen: {}, pairs: {}, samples: 0, phase: '', t0: 0, maxItems: 0, money: [] };
  window.__dpPhase = (ph) => { const L = window.__dpLog; L.phase = ph; L.t0 = performance.now(); };
  window.__dpRun = () => { if (window.__dpTimer) return; const L = window.__dpLog; L.t0 = performance.now();
    window.__dpTimer = setInterval(() => { try { const W = window.__W && window.__W(); if (!W || !W.G || W.G.mode !== 'play') return; const r = window.__dpOverlaps(); L.samples++; L.maxItems = Math.max(L.maxItems, r.n); const t = ((performance.now() - L.t0) / 1000).toFixed(1);
      for (const id of ['r3Ban', 'notes', 'lookCard', 'plKeys', 'zoneT', 'mainGoal']) { const e = document.getElementById(id); if (e && e.getClientRects().length && +getComputedStyle(e).opacity > 0.05 && (id !== 'notes' || e.children.length)) L.seen[id] = (L.seen[id] || 0) + 1; } if (document.querySelector('.chestc')) L.seen.chestc = (L.seen.chestc || 0) + 1; if (document.querySelector('.dpsous')) L.seen.efface = (L.seen.efface || 0) + 1;
      const seen = new Set(); for (const o of r.o) { const k = L.phase + ' | ' + o.p; if (seen.has(k)) continue; seen.add(k); const P = L.pairs[k] || (L.pairs[k] = { n: 0, first: t, last: t, w: o.w, h: o.h }); P.n++; P.last = t; P.w = Math.max(P.w, o.w); P.h = Math.max(P.h, o.h); }
      /* carte NEON COUPE : le montant affiché doit être celui du compteur */
      const mg = document.getElementById('mainGoal'), mt = document.getElementById('mainT'), mo = document.getElementById('money'); if (mg && mt && mo && mg.classList.contains('cpg') && getComputedStyle(mg).visibility !== 'hidden') { const num = s => +((/[\d][\d,.   ]*/.exec(s) || ['0'])[0].replace(/[^\d]/g, '')); const a = num(mt.textContent), b = num(mo.textContent); if (a !== b && Math.min(a, b) < 12000) L.money.push(t + 's ' + mt.textContent + ' ≠ ' + mo.textContent); }
    } catch (e) { L.err = String(e).slice(0, 120); } }, 500); };
};
(async () => { const url = process.argv[2], out = process.argv[3] || '/tmp/dp_', fm = (process.argv[4] || '390x844,844x390,1280x720').split(',');
  const b = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] }); let bad = 0;
  const UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1';
  for (const f of fm) { const [vw, vh] = f.split('x').map(Number), mob = Math.min(vw, vh) < 500, tag = f;
    const run = async (retour) => { const lbl = tag + (retour ? ' retour' : ' nouveau');
      const ctx = await b.newContext(mob ? { viewport: { width: vw, height: vh }, deviceScaleFactor: 1, hasTouch: true, isMobile: true, userAgent: UA } : { viewport: { width: vw, height: vh } });
      await ctx.route(/^https?:\/\/(?!127\.0\.0\.1)/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); }); await ctx.addInitScript(SAMPLER);
      const p = await ctx.newPage(); const errs = [], fails = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push('console: ' + m.text().slice(0, process.env.LONG ? 3000 : 200)); });
      p.on('requestfailed', r => { if (/^https?:\/\/127\.0\.0\.1/.test(r.url())) fails.push(r.url().slice(-80)); }); p.on('response', r => { if (r.status() >= 400 && /127\.0\.0\.1/.test(r.url())) fails.push(r.status() + ' ' + r.url().slice(-80)); });
      const t0 = Date.now(), T = () => ((Date.now() - t0) / 1000).toFixed(0) + 's'; await p.goto(url + '?nostat=1');
      await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 });
      if (retour) { await p.waitForTimeout(4000); await p.reload(); await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000 });
        /* le joueur revient sans avoir livré : le guide (« Passer »), puis « Mission 1 · … » et la mission du kebab */ const g = await p.waitForSelector('#gSkip', { timeout: 30000 }).then(() => true).catch(() => false); if (g) { await p.evaluate(() => document.getElementById('gSkip').click()); } console.log('[' + tag + ' retour] guide', g ? 'passé' : 'absent'); }
      console.log('[' + lbl + '] en jeu', T()); const sh = async (n) => { await p.screenshot({ path: out + tag + (retour ? '_retour_' : '_') + n + '.png' }); };
      await p.evaluate(() => { window.__dpPhase('debut'); window.__dpRun(); }); const ts = Date.now(); const shots = retour ? [1, 3, 6, 15] : [1, 3, 6, 15, 30, 59]; const dur = retour ? 30 : 60;
      for (const s of shots) { const w = ts + s * 1000 - Date.now(); if (w > 0) await p.waitForTimeout(w); await sh('t' + s); }
      { const w = ts + dur * 1000 - Date.now(); if (w > 0) await p.waitForTimeout(w); }
      await p.evaluate(() => { const P = window.__W().P; if (P) P.proloM1 = 1; window.__dpPhase('livraison'); }); /* la cinématique du drone après la 1re livraison est sautée */
      const m = await p.evaluate(() => { const G = window.__W().G; return G.mission ? { t: G.mission.type, x: G.mission.dx, z: G.mission.dz, k: (document.querySelector('#mission .k') || {}).textContent } : null; }); console.log('[' + lbl + '] mission', JSON.stringify(m));
      let livre = false;
      if (m && m.t === 'livraison') { const tp = (d) => p.evaluate(([m, d]) => { const G = window.__W().G; const o = G.onFoot ? G.me : G.car; if (G.mission && G.mission.dx != null) m = { x: G.mission.dx, z: G.mission.dz }; /* le client peut avoir été rapproché (V310.152) : toujours le point actuel */ const a = Math.atan2(o.x - m.x, o.z - m.z); o.x = m.x + Math.sin(a) * d; o.z = m.z + Math.cos(a) * d; G.snapCam = true; if (G.car) G.car.v = 0; }, [m, d]);
        await tp(60); await p.waitForTimeout(3000); await sh('approche'); await tp(18); await p.waitForTimeout(3000); await sh('arrivee');
        const d0 = await p.evaluate(() => window.__W().P.deliveries || 0);
        for (let k = 0; k < 30 && !livre; k++) { await tp(1.5); await p.waitForTimeout(1000); livre = await p.evaluate(d0 => (window.__W().P.deliveries || 0) > d0, d0); }
        if (!livre) { await p.evaluate(() => { const W = window.__W(); if (!W.G.onFoot) try { W.toggleCar(); } catch (e) {} }); for (let k = 0; k < 15 && !livre; k++) { await tp(1.2); await p.waitForTimeout(1000); livre = await p.evaluate(d0 => (window.__W().P.deliveries || 0) > d0, d0); } }
        await p.waitForTimeout(1000); await sh('livre_1s'); await p.waitForTimeout(3000); await sh('livre_4s'); await p.waitForTimeout(8000); await sh('livre_12s'); }
      console.log('[' + lbl + '] 1re livraison', livre ? 'faite' : 'PAS FAITE', T());
      const L = await p.evaluate(() => { const W = window.__W(); return { ...window.__dpLog, cash: W.P && W.P.cash, k: window.__dpItems().length }; });
      const pairs = Object.entries(L.pairs).sort((a, b) => b[1].n - a[1].n);
      console.log('[' + lbl + '] relevés', L.samples, '· éléments visibles au plus', L.maxItems, '· chevauchements', pairs.length ? pairs.reduce((s, x) => s + x[1].n, 0) + ' (' + pairs.length + ' paires)' : 0);
      pairs.forEach(([k, v]) => console.log('   ⟂', k, '· ' + v.n + ' relevés de', v.first + 's à', v.last + 's · ' + v.w + '×' + v.h + ' px'));
      console.log('[' + lbl + '] vus (relevés)', JSON.stringify(L.seen)); console.log('[' + lbl + '] carte NEON COUPE ≠ compteur', L.money.length ? L.money.length + ' fois · ' + L.money.slice(0, 3).join(' | ') : 0);
      console.log('[' + lbl + '] erreurs de page', errs.length ? errs.slice(0, 4).join(' | ') : 0, '· fichiers locaux manquants', fails.length ? fails.slice(0, 4).join(' | ') : 0, L.err ? '· erreur du relevé ' + L.err : '');
      if (pairs.length || L.money.length || errs.length || !livre || L.err) bad++; await ctx.close(); };
    await run(false); if (process.env.RETOUR !== '0') await run(true); }
  console.log(bad ? 'ÉCHEC ' + bad : 'OK début propre : 0 chevauchement, 0 erreur'); await b.close(); process.exit(bad ? 1 : 0); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(2); });
