# V310.186 · tâche 1 de l'expert (4/12) : la barre figée à 95-97 %
# 1) la fin de la barre suit la vraie construction de la ville (étapes notées dans buildWorld, compileSliced, upNear), avec une décimale de 90 à 99 % et « Starting your engine… » : elle avance à chaque pause de la construction, plus jamais au seul rythme d'une horloge
# 2) les plus longs morceaux de la construction sont recoupés : forêts des terres par espèce (mêmes arbres, même tirage), pauses entre échangeur, périurbain, temples, herbe
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)

# A · progression de la construction (0 → 1), avancée un peu à chaque pause vers l'étape suivante
rep('const BWS = { t: 0, n: 0 };',
    'const BWS = { t: 0, n: 0 }; const BWP = { f: 0, c: 0 }; function bwp(f, c) { if (f > BWP.f) BWP.f = f; BWP.c = Math.max(c || f, BWP.f); window.__bwF = BWP.f; } /* V310.186 : avancement réel de la construction, lu par la barre des plateformes */')
rep('const go = () => { BWS.t = performance.now(); BWS.n++;',
    'const go = () => { if (BWP.c > BWP.f) { BWP.f += (BWP.c - BWP.f) * 0.25; window.__bwF = BWP.f; } BWS.t = performance.now(); BWS.n++;')

# B · étapes de buildWorld
rep('pause au besoin entre deux pâtés de maisons (même ordre, même tirage) */ await bwSlice();',
    'pause au besoin entre deux pâtés de maisons (même ordre, même tirage) */ bwp(0.02 + 0.22 * (i * NB + j) / (NB * NB), 0.02 + 0.22 * (i * NB + j + 1) / (NB * NB)); await bwSlice();')
rep('  contactShadows(); buildAviationLights(); await bwSlice();', '  bwp(0.25, 0.28); contactShadows(); buildAviationLights(); await bwSlice();')
rep('  buildBeachStatic(r); await bwSlice(); buildShoreWaves(); await bwSlice();', '  bwp(0.28, 0.3); buildBeachStatic(r); await bwSlice(); buildShoreWaves(); await bwSlice();')
rep('async function buildRegions(r) { if (RGN.built) return; RGN.built = true;', 'async function buildRegions(r) { if (RGN.built) return; RGN.built = true; bwp(0.3, 0.38);')
rep('  REG.forEach(R => { try { buildRegionLand(R); } catch (e) { console.warn("terre", R.id, e); } }); await bwYield();',
    '  bwp(0.38, 0.45); REG.forEach(R => { try { buildRegionLand(R); } catch (e) { console.warn("terre", R.id, e); } }); await bwYield();')
# pauses entre les blocs qui suivent les routes (même ordre, même tirage : bwSlice ne tire rien)
rep('try { buildRoads(); } catch (e) { console.warn("routes", e); } await bwSlice(); try { buildInterchange(); } catch (e) { console.warn("échangeur", e); } try { buildPeri(r); } catch (e) { console.warn("périurbain", e); }',
    'try { buildRoads(); } catch (e) { console.warn("routes", e); } bwp(0.45, 0.5); await bwSlice(); try { buildInterchange(); } catch (e) { console.warn("échangeur", e); } await bwSlice(); try { buildPeri(r); } catch (e) { console.warn("périurbain", e); } await bwSlice(); /* V310.186 */')
rep('try { buildEggs(); } catch (e) { console.warn("easter eggs", e); } try { buildTemples(); } catch (e) { console.warn("temples", e); } try { buildGrass(); } catch (e) { console.warn("herbe", e); }',
    'try { buildEggs(); } catch (e) { console.warn("easter eggs", e); } await bwSlice(); try { buildTemples(); } catch (e) { console.warn("temples", e); } await bwSlice(); try { buildGrass(); } catch (e) { console.warn("herbe", e); } await bwSlice(); bwp(0.5, 0.58); /* V310.186 */')

# C · forêts des terres : une espèce à la fois (scatterRegion ne tire au hasard que dans sa boucle d'espèces, les lots sont par espèce : mêmes arbres au même endroit)
rep('function scatterRegion(R, plan, r, hfn = null, tries = 6) {',
    'async function scatterRegionS(R, plan, r, hfn = null, tries = 6) { for (const it of plan) { scatterRegion(R, [it], r, hfn, tries); await bwSlice(); } } /* V310.186 : une pause possible entre deux espèces (0,6 s d\'un bloc mesurée dans le cloud) */\nfunction scatterRegion(R, plan, r, hfn = null, tries = 6) {')
for a in ['  scatterRegion(W, [', '  scatterRegion(E, [', '  scatterRegion(Z, [', '  scatterRegion(C, [', '  { const S4 = REG[4]; scatterRegion(S4, [', '    scatterRegion(FB, [']:
    rep(a, a.replace('scatterRegion(', 'await scatterRegionS('))

# D · fusion des lots, circulation
rep('async function flushSliced() { const all = [...batches.entries()]; batches.clear(); for (const [k, B] of all) { batches.set(k, B); flushBatches(); await bwSlice(); } flushBatches(); }',
    'async function flushSliced() { const all = [...batches.entries()]; batches.clear(); let q = 0; for (const [k, B] of all) { bwp(0.6 + 0.09 * q++ / Math.max(1, all.length), 0.69); batches.set(k, B); flushBatches(); await bwSlice(); } flushBatches(); }')
rep('  buildTrafficLights(); buildTraffic(); await bwSlice(); buildPeds(); await bwSlice(); buildLife(); await bwSlice(); buildRentals(); buildRoofNeons(); await bwSlice();',
    '  bwp(0.7, 0.72); buildTrafficLights(); buildTraffic(); await bwSlice(); bwp(0.72, 0.74); buildPeds(); await bwSlice(); bwp(0.74, 0.76); buildLife(); await bwSlice(); bwp(0.76, 0.79); buildRentals(); buildRoofNeons(); await bwSlice();')

# E · après buildWorld : mémoire, carte, compilation, textures du départ
rep('.then(async () => { await buildWorld(); /* V310.157 (sprint 2/12, ville découpée) */ await bwSlice(); try { prepStatic(); } catch (e) { console.warn("mémoire", e); } await bwYield(); farFogAll(); drawMapBase(); await bwYield(); buildCockpit(); buildPlaneCockpit(); envInit(); fxInit(); resize(); await bwYield();',
    '.then(async () => { await buildWorld(); /* V310.157 (sprint 2/12, ville découpée) */ bwp(0.79, 0.8); await bwSlice(); try { prepStatic(); } catch (e) { console.warn("mémoire", e); } bwp(0.8, 0.84); await bwYield(); farFogAll(); drawMapBase(); bwp(0.84, 0.85); await bwYield(); buildCockpit(); buildPlaneCockpit(); envInit(); fxInit(); resize(); bwp(0.85, 0.86); await bwYield();')
rep('  while (i < L.length) { const lot = L.slice(i, i + 150); i += lot.length;',
    '  while (i < L.length) { bwp(0.86 + 0.08 * i / L.length, 0.94); const lot = L.slice(i, i + 150); i += lot.length;')
rep('  let n = 0; for (const t of T) { const pr = renderer.properties.get(t);',
    '  let n = 0, q = 0; for (const t of T) { bwp(0.95 + 0.04 * q++ / Math.max(1, T.length), 0.99); const pr = renderer.properties.get(t);')
rep('try { await upNear(); } catch (e) {} });', 'try { await upNear(); } catch (e) {} bwp(1); });')

# F · la barre : de 90 à 99 % elle suit la construction, une décimale, « Starting your engine… »
rep('if ((real >= .99 || (pct0 >= 80 && Date.now() - window.__plSt > 4000)) && !window.__plR1) { window.__plR1 = Date.now(); try { const bi = ov.querySelector("i"); bi.style.transition = "transform 24s cubic-bezier(.08,.6,.25,1)"; bi.style.transform = "scaleX(.99)"; const lb = ov.querySelector(".plL"); if (lb) lb.textContent = "Starting the engine"; } catch (e) {} }',
    'const bwF = window.__bwF || 0; if ((real >= .99 || bwF > 0 || (pct0 >= 80 && Date.now() - window.__plSt > 4000)) && !window.__plR1) { window.__plR1 = Date.now(); try { const bi = ov.querySelector("i"); bi.style.transition = "transform .6s linear"; const lb = ov.querySelector(".plL"); if (lb) lb.textContent = "Starting your engine…"; } catch (e) {} } /* V310.186 (tâche 1 de l\'expert, barre figée à 95-97 %) : la fin de la barre suit la construction réelle */')
rep('const pct = Math.max(window.__plPct || 0, window.__plR1 ? Math.round(90 + 9 * (1 - Math.exp(-(Date.now() - window.__plR1) / 9000))) : 0, pct0);',
    'const pB = bwF > 0 ? Math.min(99.9, 90 + 9.9 * bwF) : 0, pct = Math.max(window.__plPct || 0, window.__plR1 && !bwF ? Math.round(90 + 9 * (1 - Math.exp(-(Date.now() - window.__plR1) / 9000))) : 0, pct0, Math.floor(pB)), pd = Math.max(window.__plPd || 0, pct, pB); window.__plPd = pd;')
rep('ov.querySelector("b").textContent = pct + "%"; if (!window.__plR1) ov.querySelector("i").style.transform = "scaleX(" + Math.max(3, pct) / 100 + ")";',
    'ov.querySelector("b").textContent = (pd >= 90 && pd < 100 && bwF > 0 ? pd.toFixed(1) : Math.round(pd)) + "%"; ov.querySelector("i").style.transform = "scaleX(" + Math.max(3, pd) / 100 + ")";')

rep('const GAME_V = "310.185";', 'const GAME_V = "310.186";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612041500', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.186 appliqué')

# G · second passage (mesures du cloud après la 1re version : 433, 370, 343, 328 ms) : préparation mémoire, voitures garées et décors de fin de buildWorld, archipel, par petits morceaux
s = open(P, encoding='utf-8').read()
rep('function prepStatic() {',
    'async function prepStaticS() { const keep = new Set(); try { Object.values(MODELS).forEach(M => M && M.proto && M.proto.traverse(o => { if (o.geometry) keep.add(o.geometry); })); } catch (e) {} /* V310.186 : même travail que prepStatic, par paquets */\n  const L = []; scene.traverse(o => { if (!o.isMesh || o.isSkinnedMesh || o.userData.dyn || o.morphTargetInfluences) return; L.push(o.geometry); });\n  for (let i = 0; i < L.length; i++) { const g = L[i]; if (!g || keep.has(g) || FREED.has(g) || !g.attributes.position || g.morphAttributes && Object.keys(g.morphAttributes).length) continue; if (g.attributes.position.count >= 300) packNormals(g); if ((i & 31) === 0) await bwSlice(); } await bwSlice(); return freeStatic(); }\nfunction prepStatic() {')
rep('await bwSlice(); try { prepStatic(); } catch (e) { console.warn("mémoire", e); } bwp(0.8, 0.84);', 'await bwSlice(); try { await prepStaticS(); } catch (e) { console.warn("mémoire", e); } bwp(0.8, 0.84);')
rep('  PARKED.forEach(p => { { const A = LM.airline;', '  for (const p0 of PARKED) { (p => { { const A = LM.airline;')
a0 = 'rentals.push({ kind: "voiture", mesh, x: p.x, z: p.z, h: p.h, parked: true }); }); buildGymInterior();'
rep(a0, 'rentals.push({ kind: "voiture", mesh, x: p.x, z: p.z, h: p.h, parked: true }); })(p0); await bwSlice(); } /* V310.186 */ bwp(0.78, 0.79); buildGymInterior();')
i0 = s.index('bwp(0.78, 0.79); buildGymInterior();'); i1 = s.index('buildUfo(); flushBatches();', i0) + len('buildUfo();')
seg = s[i0:i1]; seg2 = re.sub(r'(\b\w+\(\);|catch \(e\) \{ console\.warn\("[^"]+", e\); \}) (?=build|init|try)', r'\1 await bwSlice(); ', seg)
s = s[:i0] + seg2 + s[i1:]
print('pauses ajoutées en fin de buildWorld :', seg2.count('await bwSlice();'))
rep('  try { canyonRails(); } catch (e) { console.warn("barrières", e); }\n  try { buildArchipel(); } catch (e) { console.warn("archipel", e); }',
    '  try { canyonRails(); } catch (e) { console.warn("barrières", e); } await bwSlice(); /* V310.186 */\n  try { buildArchipel(); } catch (e) { console.warn("archipel", e); } await bwSlice(); /* V310.186 */')
open(P, 'w', encoding='utf-8').write(s)
print('V310.186 · 2e passage appliqué')

# H · 3e passage (406 et 341 ms) : carte et cabines entre deux pauses, l'esplanade avant les aéroports
s = open(P, encoding='utf-8').read()
rep('function buildAirports(r) {\n  buildEsplanade(r);', 'function buildAirports(r, skipE) {\n  if (!skipE) buildEsplanade(r); /* V310.186 : l\'esplanade peut partir avant, avec une pause */')
rep('  buildAirports(r);\n  await bwYield();', '  buildEsplanade(r); await bwSlice(); buildAirports(r, 1);\n  await bwYield();')
rep('await bwYield(); farFogAll(); drawMapBase(); bwp(0.84, 0.85); await bwYield(); buildCockpit(); buildPlaneCockpit(); envInit(); fxInit(); resize();',
    'await bwYield(); farFogAll(); await bwSlice(); drawMapBase(); bwp(0.84, 0.85); await bwYield(); buildCockpit(); await bwSlice(); buildPlaneCockpit(); await bwSlice(); envInit(); await bwSlice(); fxInit(); resize();')
open(P, 'w', encoding='utf-8').write(s)
print('V310.186 · 3e passage appliqué')

# I · 4e passage (442 ms) : la carte 2D de la ville se dessine en plusieurs morceaux (mêmes traits, même ordre, même tirage interne)
s = open(P, encoding='utf-8').read()
rep('function drawMapBase() {', 'async function drawMapBase() { /* V310.186 : pauses entre les couches (442 ms d\'un bloc dans le cloud) */')
for a in ['  // campagne : terres, champs, nationale, chemins\n', '  REG.forEach(R => { const st = 10; for (let x = R.x0;', '  // V304 : la carte 2D montre aussi les terres comblées', '  if (RDX.ready) RDX.list.forEach(Q => { g.strokeStyle = Q.D.id === "A1"', '  const ZC = { park:']:
    rep(a, '  await bwSlice();\n' + a)
rep('  drawMapExtras(g);\n}', '  await bwSlice(); await drawMapExtras(g);\n}')
rep('function drawMapExtras(g) {', 'async function drawMapExtras(g) {')
for a in ['  // arbres de la montagne et de la campagne\n', '  // immeubles : emprise au sol avec ombre portée', '  // palmiers et arbres de la ville\n']:
    rep(a, '  await bwSlice();\n' + a)
rep('await bwSlice(); drawMapBase(); bwp(0.84, 0.85);', 'await bwSlice(); await drawMapBase(); bwp(0.84, 0.85);')
open(P, 'w', encoding='utf-8').write(s)
print('V310.186 · 4e passage appliqué')
