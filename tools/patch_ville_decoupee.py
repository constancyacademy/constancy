# V310.157 (sprint 2/12, ville découpée) · CONVERSION EN JEU : la construction de la ville ne gèle plus la page d'un bloc
# Mesuré (tests/ville_decoupee.js, porte cg, téléphone 390×844, même machine) : entre la fin des fichiers et gameplayStart, la page restait figée
# en tâches de 0,8 à 3 s (pâtés de maisons, terres et végétation, fusion des lots, préparation des shaders de toute la ville d'un coup,
# puis deux images de l'écran titre que le joueur des plateformes ne voit jamais, derrière l'écran de chargement).
# Ici : 1) la construction rend la main au navigateur toutes les ~120 ms (même ordre, même tirage aléatoire, rien n'est dessiné avant la fin)
#       2) la préparation des shaders (renderer.compile) se fait par paquets d'objets entre deux images (mêmes appels, même ordre, mêmes programmes)
#       3) téléphone : textures du décor à moins de 400 m du départ envoyées par paquets pendant le chargement (plus dans la première image)
#       4) nouveau joueur d'une plateforme SUR TÉLÉPHONE : « Jouer » est pris dès que la ville est prête, sans dessiner deux images de l'écran titre caché
#          (gameplayStart / « partie-lancee » partent plus tôt, la première image dessinée est celle du départ)
# Usage : python3 tools/patch_ville_decoupee.py index.html
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    assert s.count(a) == 1, ("texte de départ trouvé %d fois" % s.count(a), a[:100])
    s = s.replace(a, b); n += 1

# 1) pause de construction « au besoin » : bwSlice() ne rend la main que si le morceau en cours dure déjà plus de ~120 ms
rep('const bwYield = () => new Promise(ok => setTimeout(ok, 0));',
    '''/* V310.157 (sprint 2/12, ville découpée) : chaque pause note l'heure de reprise · bwSlice() ne rend la main au navigateur que si le morceau en cours dure déjà plus de 120 ms (la barre de chargement avance, la page ne gèle plus d'un bloc sur téléphone) */
const BWS = { t: 0, n: 0 };
const bwYield = () => new Promise(ok => setTimeout(() => { BWS.t = performance.now(); BWS.n++; ok(); }, 0));
const bwSlice = (ms = 120) => (performance.now() - BWS.t > ms ? bwYield() : null);
/* fusion des lots une clé à la fois (flushBatches inchangé, appelé sur une seule clé, même ordre), pause au besoin entre deux */
async function flushSliced() { const all = [...batches.entries()]; batches.clear(); for (const [k, B] of all) { batches.set(k, B); flushBatches(); await bwSlice(); } flushBatches(); }''')

# pâtés de maisons (le plus gros morceau, d'un seul bloc jusqu'ici)
rep('    const cx = bC(i), cz = bC(j), outer = i === 0 || j === 0 || i === NB - 1 || j === NB - 1;',
    '    /* V310.157 (sprint 2/12, ville découpée) : pause au besoin entre deux pâtés de maisons (même ordre, même tirage) */ await bwSlice();\n'
    '    const cx = bC(i), cz = bC(j), outer = i === 0 || j === 0 || i === NB - 1 || j === NB - 1;')
# terres : grille des régions / routes taillées, puis continent, routes, échangeur
rep('REG.forEach(regGrid); try { roadsPrepare(); roadsCarve(); }',
    '/* V310.157 (sprint 2/12, ville découpée) : pauses au besoin entre les gros blocs des terres (grille de chaque région, dalles du continent, routes) */ for (const R of REG) { regGrid(R); await bwSlice(); } try { roadsPrepare(); roadsCarve(); }')
# dalles du continent : buildContinent les met en file (même ordre), elles sont posées juste après, une pause au besoin entre deux dalles
rep('else contTile0(X, Zt, TS, SEG); };',
    'else if (CONT.q) CONT.q.push([X, Zt, TS, SEG]); else contTile0(X, Zt, TS, SEG); }; /* V310.157 (sprint 2/12, ville découpée) : en file pendant le chargement */')
rep('try { buildContinent(); } catch (e) { console.warn("continent", e); } try { buildRoads(); } catch (e) { console.warn("routes", e); }',
    'CONT.q = []; try { buildContinent(); } catch (e) { console.warn("continent", e); } { const q = CONT.q || []; CONT.q = null; for (const a of q) { try { contTile0(a[0], a[1], a[2], a[3]); } catch (e) { console.warn("continent", e); } await bwSlice(); } } try { buildRoads(); } catch (e) { console.warn("routes", e); } await bwSlice();')
# entre les pâtés de maisons et les terres : ombres au sol, plages, marais
rep('contactShadows(); buildAviationLights();', 'contactShadows(); buildAviationLights(); await bwSlice(); /* V310.157 (sprint 2/12, ville découpée) */')
rep('buildBeachStatic(r); buildShoreWaves();', 'buildBeachStatic(r); await bwSlice(); buildShoreWaves(); await bwSlice(); /* V310.157 (sprint 2/12, ville découpée) */')
rep('try { buildMarsh(r); } catch (e) { console.warn("marais", e); } try { await buildRegions(r); }', 'try { buildMarsh(r); } catch (e) { console.warn("marais", e); } await bwSlice(); /* V310.157 */ try { await buildRegions(r); }')
# végétation des régions : une pause au besoin entre deux régions
for a in ['  scatterRegion(E, [', '  scatterRegion(Z, [', '  scatterRegion(C, [', '  { const S4 = REG[4]; scatterRegion(S4, [', '  if (CONT.on) { const FB = ']:
    rep(a, '  await bwSlice(); /* V310.157 (sprint 2/12, ville découpée) */\n' + a)
# fusion des lots, puis lampadaires, repères et personnages fixes
rep('  await bwYield();\n  flushBatches();\n\n  // halos',
    '  await bwYield();\n  await flushSliced(); /* V310.157 (sprint 2/12, ville découpée) : fusion des lots par lots (0,9 s d\'un bloc mesurée dans le cloud) */\n\n  // halos')
# fin de buildWorld : feux, circulation, passants, vie, locations, néons des toits
rep('  buildTrafficLights(); buildTraffic(); buildPeds(); buildLife(); buildRentals(); buildRoofNeons();',
    '  buildTrafficLights(); buildTraffic(); await bwSlice(); buildPeds(); await bwSlice(); buildLife(); await bwSlice(); buildRentals(); buildRoofNeons(); await bwSlice(); /* V310.157 (sprint 2/12, ville découpée) */')
# fin de buildWorld (circulation, passants…) et préparation de la mémoire : deux morceaux au lieu d'un
rep('await buildWorld(); try { prepStatic(); }',
    'await buildWorld(); /* V310.157 (sprint 2/12, ville découpée) */ await bwSlice(); try { prepStatic(); }')

# 2) et 3) shaders de toute la ville préparés par paquets (mêmes appels getProgram que renderer.compile, dans le même ordre)
rep('await bwYield(); try { renderer.compile(scene, camera); } catch (e) {} });',
    'await bwYield(); try { await compileSliced(); } catch (e) { try { renderer.compile(scene, camera); } catch (e2) {} } try { await upNear(); } catch (e) {} });')
rep('const bwSlice = (ms = 120) => (performance.now() - BWS.t > ms ? bwYield() : null);',
    '''const bwSlice = (ms = 120) => (performance.now() - BWS.t > ms ? bwYield() : null);
/* V310.157 (sprint 2/12, ville découpée) : renderer.compile(scene) d'un seul bloc (0,8 à 1,2 s mesurées dans le cloud, bien plus sur un téléphone lent) devient une suite de paquets d'objets de ~100 ms · le moteur reçoit exactement les mêmes objets dans le même ordre (parcours de la scène remplacé par le paquet, lumières inchangées), donc mêmes programmes */
async function compileSliced() { const L = [], lights = [], trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own("traverse"), oV = own("traverseVisible");
  scene.traverse(o => { if (o.material) L.push(o); }); scene.traverseVisible(o => { if (o.isLight) lights.push(o); }); let i = 0;
  while (i < L.length) { const lot = L.slice(i, i + 150); i += lot.length;
    try { scene.traverse = cb => { for (const o of lot) cb(o); }; scene.traverseVisible = cb => { for (const o of lights) cb(o); }; renderer.compile(scene, camera); }
    finally { if (oT) scene.traverse = trav; else delete scene.traverse; if (oV) scene.traverseVisible = travV; else delete scene.traverseVisible; }
    if (performance.now() - BWS.t > 100) await bwYield(); }
  window.__compileSliced = { objets: L.length, pauses: BWS.n }; }
/* V310.157 (sprint 2/12, ville découpée) : sur téléphone, les textures du décor autour du point de départ (400 m) partent vers la carte graphique par petits paquets pendant l'écran de chargement, au lieu de toutes dans la première image du jeu (plusieurs centaines de ms à plusieurs secondes d'un bloc) · même envoi que renderer.initTexture du gardien des textures (JAN), rien ne change à l'écran */
async function upNear() { if (!renderer || !renderer.initTexture || !TOUCH_DEV()) return; /* téléphone seulement : sur ordinateur la vue titre passe d'abord, mesuré sans gain */ let sx = LM.home.x, sz = LM.home.z; try { const sv = store.load(), q = sv && (sv.carPos || sv.mePos); if (q && isFinite(q.x) && isFinite(q.z)) { sx = q.x; sz = q.z; } } catch (e) {}
  try { scene.updateMatrixWorld(); } catch (e) {} /* positions à jour, comme au premier rendu */
  const T = [], seen = new Set(), v = new THREE.Vector3(), add = t => { if (!t || !t.isTexture || seen.has(t)) return; seen.add(t); if (t.isCubeTexture || t.isVideoTexture || t.isDataTexture3D || t.isDataTexture2DArray || t.isCompressedTexture || !t.image || t.version < 1 || t.image.complete === false) return; T.push(t); };
  scene.traverse(o => { if (!o.material || !o.geometry) return; const g = o.geometry; if (!g.boundingSphere) { try { g.computeBoundingSphere(); } catch (e) { return; } } const bs = g.boundingSphere; if (!bs) return; v.copy(bs.center).applyMatrix4(o.matrixWorld); const rad = bs.radius * o.matrixWorld.getMaxScaleOnAxis();
    if (!(rad > 900 || o.frustumCulled === false || Math.hypot(v.x - sx, v.z - sz) - rad < 400)) return; const ms = Array.isArray(o.material) ? o.material : [o.material];
    for (const m of ms) { if (!m) continue; for (const k in m) { const t = m[k]; if (t && t.isTexture) add(t); } if (m.uniforms) for (const k in m.uniforms) { const u = m.uniforms[k]; if (u && u.value && u.value.isTexture) add(u.value); } } });
  let n = 0; for (const t of T) { const pr = renderer.properties.get(t); if (pr.__webglInit && pr.__version === t.version) continue; try { renderer.initTexture(t); n++; } catch (e) {} if (performance.now() - BWS.t > 100) await bwYield(); }
  window.__upNear = { textures: T.length, envoyees: n }; }''')

# 4) nouveau joueur d'une plateforme sur téléphone (G.pfast + TOUCH_DEV) : « Jouer » juste après l'écran titre, avant sa première image (au lieu de 30 ms plus tard, après 1 ou 2 images lourdes de la vue titre, cachées par l'écran de chargement)
rep('setTimeout(() => { const q = document.getElementById("quick"); if (q && G.mode === "title") q.click(); }, 30);',
    '{ const qk = () => { const q = document.getElementById("quick"); if (q && G.mode === "title") q.click(); }; if (G.pfast && PORTAL && !CREATOR && TOUCH_DEV()) Promise.resolve().then(qk); else setTimeout(qk, 30); } /* V310.157 (sprint 2/12, ville découpée) : nouveau joueur d\'une plateforme sur téléphone, le départ suit l\'écran titre sans attendre une image (la vue titre n\'est jamais vue, l\'écran de chargement la couvre, et ses 1 à 2 images lourdes retardaient gameplayStart) · sur ordinateur rien ne change (la première image du départ y serait plus lourde) */')

open(p, "w", encoding="utf-8").write(s)
print("OK ville découpée ·", n, "remplacements")
