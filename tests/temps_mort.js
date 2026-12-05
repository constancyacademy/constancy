// Tâche 3 de l'expert (4/12) · zéro temps mort entre les missions du Jour 1 (plateformes)
// Joue le Jour 1 d'un nouveau joueur (porte cg, téléphone) : chaque mission est finie par le test 3 s après son début (livraison : la voiture posée chez le client · taxi, incendie, citerne, Rex, course : leur fin gagnée · autres : endMission(true)),
// les cartes (« Make it yours », coffre) sont fermées 2 s après leur apparition, le message de Thomas est regardé.
// Mesure le temps « sans rien » (ni mission, ni carte, ni cinématique) entre deux missions, jusqu'à la fin de la suite du Jour 1.
// node tests/temps_mort.js page_test.html sortie_ [pc]
const { chromium } = require('playwright'); const path = require('path');
(async () => { const page = path.resolve(process.argv[2]), out = process.argv[3] || '/tmp/tm_', pc = process.argv.includes('pc');
  const b = await chromium.launch({ args: ['--allow-file-access-from-files', '--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio'] });
  const ctx = await b.newContext(pc ? { viewport: { width: 1280, height: 720 } } : { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true });
  await ctx.route(/^https?:/, r => r.abort()); await ctx.addInitScript(() => { Object.defineProperty(Navigator.prototype, 'webdriver', { get: () => false }); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message.slice(0, 200)));
  const POR = ((process.argv.find(a => /^portail=/.test(a)) || 'portail=cg').split('=')[1]), TXT = process.argv.includes('textes');
  if (TXT) await ctx.addInitScript(() => { const S = window.__TXS = new Map(); const add = (t, src) => { t = String(t || '').replace(/\s+/g, ' ').trim(); if (t.length < 2 || S.has(t)) return; S.set(t, src); }; window.__TXadd = add; for (const C of [CanvasRenderingContext2D.prototype, (typeof OffscreenCanvasRenderingContext2D !== 'undefined' ? OffscreenCanvasRenderingContext2D.prototype : null)]) { if (!C) continue; for (const f of ['fillText', 'strokeText']) { const o = C[f]; C[f] = function (t, ...a) { try { add(t, 'dessin'); } catch (e) {} return o.call(this, t, ...a); }; } } setInterval(() => { try { const b = document.body; if (!b) return; const w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) { const el = n.parentElement; if (!el || /^(SCRIPT|STYLE)$/.test(el.tagName)) continue; const cs = getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) continue; const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue; add(n.nodeValue, 'écran'); } document.querySelectorAll('[placeholder],[title],[aria-label]').forEach(e => { ['placeholder', 'title'].forEach(a => e.getAttribute(a) && add(e.getAttribute(a), 'attribut')); }); } catch (e) {} }, 400); });
  await p.goto('file://' + page + '?portail=' + POR + '&nostat=1' + (process.argv.includes('prologue') ? '' : '&noprologue=1'));
  await p.waitForFunction(() => (window.__stats || []).includes('partie-lancee'), null, { timeout: 900000, polling: 500 });
  console.log('EN JEU');
  // boucle de jeu dans la page : l'état est lu toutes les 100 ms, les missions finies 3 s après leur début
  await p.evaluate(() => { const J = window.__J1, L = window.__TM = { seg: [], cur: null, t0: performance.now(), log: [], fin: 0, n: 0 };
    const state = () => { const X = J(), G = X.G; if (X.CINE.on) return 'cinematique'; if (document.querySelector('#lookCard')) return 'carte-look'; if (document.querySelector('.chestc')) return 'carte-coffre';
      if (G.mission) return 'mission-' + G.mission.type + (G.mission.eclair ? '-eclair' : ''); if (X.TX.on) return 'mission-taxi'; if (X.FIRE.on && X.FIRE.st !== 'done') return 'mission-feu'; if (X.CT.on && X.CT.fin == null) return 'mission-citerne';
      if (X.REXE.on) return 'mission-rex'; if (G.race) return 'mission-course'; if (G.inside || G.entering) return 'interieur'; return 'rien'; };
    let since = 0, last = '';
    L.iv = setInterval(() => { try { const X = J(), G = X.G, now = performance.now(), s = state(); if (s !== last) { if (L.cur) { L.cur.d = now - L.cur.t; L.seg.push(L.cur); } L.cur = { s, t: now }; last = s; since = now; L.log.push(Math.round((now - L.t0) / 100) / 10 + 's ' + s); if (s === 'mission-livraison') setTimeout(() => { const h = document.getElementById('help'); (L.ann = L.ann || []).push(h ? h.innerText.replace(/\s+/g, ' ').slice(0, 90) : ''); }, 700); }
        if (G.mode !== 'play') return; const age = now - since;
        if (s === 'carte-look' && age > 2000) { const x = document.querySelector('#lookCard [data-lk="x"]'); if (x) x.click(); }
        if (s === 'carte-coffre' && age > 2000) { const c = document.querySelector('.chestc'); const bt = c && [...c.querySelectorAll('button')].pop(); if (bt) bt.click(); else if (c) c.remove(); }
        if (/^mission-/.test(s) && age > 3000 && !L.busy) { L.busy = 1; L.n++; setTimeout(() => { L.busy = 0; }, 600);
          if (G.mission && G.mission.type === 'livraison') { const c = G.onFoot ? G.me : G.car; c.x = G.mission.dx + 2; c.z = G.mission.dz + 2; c.v = 0; }
          else if (G.mission) X.endMission(true); else if (X.TX.on) X.txEnd(true); else if (X.FIRE.on && X.FIRE.st !== 'done') X.fireEnd(true); else if (X.CT.on && X.CT.fin == null) X.ctEnd(true); else if (X.REXE.on) X.rexEscEnd(true); else if (G.race) X.endRace(true); }
        if (G.onFoot && s === 'rien' && age > 1500 && !G.entering) { try { X.toggleCar(); } catch (e) {} }
        if (X.J1S.done || (X.P.cars || []).includes('coupe')) L.fin = L.fin || now; } catch (e) { L.err = String(e).slice(0, 200); } }, 100); });
  for (let k = 0; k < 240; k++) { await p.waitForTimeout(5000); const r = await p.evaluate(() => ({ fin: window.__TM.fin, n: window.__TM.n, t: Math.round((performance.now() - window.__TM.t0) / 1000), err: window.__TM.err })); if (k % 6 === 0) console.log('…', JSON.stringify(r)); if (r.fin) break; }
  await p.waitForTimeout(1500);
  const R = await p.evaluate(() => { const L = window.__TM; clearInterval(L.iv); if (L.cur) { L.cur.d = performance.now() - L.cur.t; L.seg.push(L.cur); } const X = window.__J1();
    const gaps = []; L.seg.forEach((g, i) => { if (g.s === 'rien' && i > 0 && L.seg.slice(i + 1).some(h => /^mission-/.test(h.s))) gaps.push({ d: Math.round(g.d / 100) / 10, avant: L.seg[i - 1].s, apres: (L.seg[i + 1] || {}).s, a: Math.round((g.t - L.t0) / 1000) }); });
    return { missions: L.n, j1s: X.J1S.log, fin: !!L.fin, gaps, max: gaps.reduce((m, g) => Math.max(m, g.d), 0), log: L.log, err: L.err || null, ann: L.ann || [], stats: (window.__stats || []).filter(x => /^(j1s|mission-enchainee|j1-|livraison-)/.test(x)) }; });
  console.log('JOURNAL', R.log.join(' | '));
  console.log('STATS', R.stats.join(' ')); console.log('ANNONCES', JSON.stringify(R.ann));
  console.log('TROUS (s)', JSON.stringify(R.gaps));
  console.log('MISSIONS finies par le test', R.missions, '· suite du Jour 1', JSON.stringify(R.j1s), '· fin', R.fin, '· plus long trou', R.max, 's');
  if (TXT) { for (const [nom, f] of [['menu', () => window.openMenu && openMenu()], ['carte', () => window.openMap && openMap()], ['carte 3D', () => { const b = [...document.querySelectorAll('button')].find(x => /3D/.test(x.innerText)); if (b) b.click(); }], ['téléphone', () => window.openPhone && openPhone()], ['boutique', () => window.openShop && openShop()]]) { try { await p.evaluate(() => { try { if (window.resume) resume(); } catch (e) {} }); await p.waitForTimeout(800); await p.evaluate(f); await p.waitForTimeout(2500); await p.screenshot({ path: out + 'ecran_' + nom.replace(/\W/g, '') + '.png' }); console.log('ÉCRAN VISITÉ', nom); } catch (e) { console.log('ÉCRAN', nom, 'ERREUR', e.message.slice(0, 100)); } }
    const all = await p.evaluate(() => [...window.__TXS.entries()]); const FR = /[éèêàùçôîâûëœ]|\b(le|la|les|des|du|ta|ton|tes|ton|votre|vos|une|est|pour|avec|dans|sur|pas|jour|livraison|voiture|argent|ville|maison|mission réussie|bravo|merci|touche|appuie|glisse|ouvre|fermer|retour|suivant|réessayer|continuer|commencer|partager|niveau|défi|série|prime|coffre)\b/i; const OK = /^(Constancy|Constancy City|[$€]?[\d\s.,:%+×x·/-]+[$€]?|[A-Z]{1,4}|OK|GPS)$/;
    const fr = all.filter(([t]) => FR.test(t) && !OK.test(t)); require('fs').writeFileSync(out + 'textes.json', JSON.stringify({ n: all.length, fr }, null, 1)); console.log('TEXTES RELEVÉS', all.length, '· EN FRANÇAIS', fr.length); fr.slice(0, 80).forEach(([t, s]) => console.log('  FR [' + s + ']', t.slice(0, 120))); }
  await p.screenshot({ path: out + 'fin.png' });
  console.log(R.max <= 8 && R.fin ? 'OK   aucun trou de plus de 8 s' : 'ÉCHEC trou de plus de 8 s ou Jour 1 pas fini'); console.log('ERR', errs.length ? errs.slice(0, 4).join(' | ') : 'none'); await b.close(); process.exit(R.max <= 8 && R.fin && !errs.length ? 0 : 1); })().catch(e => { console.log('ERREUR', e.message.slice(0, 300)); process.exit(1); });
