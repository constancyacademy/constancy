# V310.199 · LOT 3 « VILLE FINIE PENDANT QU’ON ROULE » (Directeur 6/12 : « ville construite pendant qu’on roule ») · sur les plateformes, les
# devantures 3D des boutiques (vitrine, auvent, comptoir, produits, places du vendeur et des clients : 1,9 s du chargement sur téléphone ×4) à plus
# de 170 m du point de départ ne sont plus construites avant l’entrée en jeu : elles sont posées juste après les terres, par petits morceaux,
# pendant qu’on roule (aucun tirage au sort dedans : la ville reste identique) · enseignes, cafés et rideaux de fer restent posés au chargement
# · stat devantures-pretes · constancy.fr inchangé
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('shopFront3D(px, pz, ry, k, len, base); SHUT.L.push(',
    '{ const c = fusLoin.c; if (c && RGNL.ok() && Math.hypot(px - c.x, pz - c.z) > 170) (RGNL.sf || (RGNL.sf = [])).push([px, pz, ry, k, len, base]); else shopFront3D(px, pz, ry, k, len, base); } SHUT.L.push(')

# DÉTAILS DES PÂTÉS LOINTAINS (même lot) : pour les pâtés à plus de 200 m du départ, le mobilier de rue (bacs, arbres d’alignement, poubelles,
# bornes, abribus), les reliefs des façades et les enseignes sont décidés au chargement (mêmes tirages, mêmes obstacles, même ville) mais leur
# géométrie n’est fabriquée qu’après l’entrée en jeu, par petits morceaux, puis fusionnée par petits lots (stat details-prets)
rep('function addGeo(mat, geo, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) {\n',
    '/* V310.199 : géométrie des détails lointains fabriquée après l’entrée en jeu */ const GDEF = { on: false, blk: false, q: [] };\n'
    'function addGeo(mat, geo, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) { if (GDEF.on) { GDEF.q.push([0, mat, geo, x, y, z, ry, sx, sy, sz, rx, rz]); return; }\n')
rep('function addModelGeoTint(key, x, y, z, ry, sc, tint) { const M = MODELS[key]; if (!M || M.skinned) return false;',
    'function addModelGeoTint(key, x, y, z, ry, sc, tint) { const M = MODELS[key]; if (!M || M.skinned) return false; if (GDEF.on) { GDEF.q.push([2, key, x, y, z, ry, sc, tint]); return true; }')
rep('function addModelGeo(key, x, y, z, ry = 0, sc = 1) {\n',
    'function addModelGeo(key, x, y, z, ry = 0, sc = 1) { if (GDEF.on) { const M = MODELS[key], ok = !!(REAL_TREE[key] && MODEL_DEFS[key] && THREE.BufferGeometryUtils) || !!(M && !M.skinned); if (ok) GDEF.q.push([1, key, x, y, z, ry, sc]); return ok; }\n')
rep('async function buildWorld() {',
    '{ const W = f => function (...a) { const o = GDEF.on; GDEF.on = o || GDEF.blk; try { return f.apply(this, a); } finally { GDEF.on = o; } }; streetFurniture = W(streetFurniture); buildingDetail = W(buildingDetail); addShopSign = W(addShopSign); } /* V310.199 */\n'
    'async function flushLater() { const all = [...batches.entries()]; batches.clear(); for (const [k, B] of all) { const L = B.list; for (let i = 0; i < L.length; i += 120) { batches.set(k, { mat: B.mat, list: L.slice(i, i + 120) }); flushBatches(); await bwSlice(); } } }\n'
    'async function devanturesLater() { const L = RGNL.sf; if (!L) return; RGNL.sf = null; BWS.lim = 30; for (const a of L) { try { shopFront3D(...a); } catch (e) {} await bwSlice(); } await flushLater(); window.__devantures = L.length; try { stat("devantures-pretes"); } catch (e) {} }\n'
    'async function detailsLater() { const Q = GDEF.q; GDEF.q = []; GDEF.blk = GDEF.on = false; if (!Q.length) { BWS.lim = 0; return; } BWS.lim = 30; const t0 = performance.now(); for (let i = 0; i < Q.length; i++) { const e = Q[i]; Q[i] = null; try { if (e[0] === 0) addGeo(e[1], e[2], e[3], e[4], e[5], e[6], e[7], e[8], e[9], e[10], e[11]); else if (e[0] === 1) addModelGeo(e[1], e[2], e[3], e[4], e[5], e[6]); else addModelGeoTint(e[1], e[2], e[3], e[4], e[5], e[6], e[7]); } catch (er) {} if ((i & 15) === 15) await bwSlice(); } await flushLater(); BWS.lim = 0; window.__details = { n: Q.length, ms: Math.round(performance.now() - t0) }; try { stat("details-prets"); } catch (e) {} }\n'
    'async function buildWorld() {')
rep('    const cx = bC(i), cz = bC(j), outer = i === 0 || j === 0 || i === NB - 1 || j === NB - 1;',
    '    const cx = bC(i), cz = bC(j), outer = i === 0 || j === 0 || i === NB - 1 || j === NB - 1; { let c = null; if (RGNL.ok()) { fusLoin(cx, cz); c = fusLoin.c; } GDEF.blk = !!c && Math.hypot(cx - c.x, cz - c.z) > 200; } /* V310.199 */')
rep('  bwp(0.25, 0.28); contactShadows(); buildAviationLights();', '  GDEF.blk = false; bwp(0.25, 0.28); contactShadows(); buildAviationLights();')
# IMAGES D’ORIGINE (V310.198) : décodées hors du fil principal (decode) avant de remplacer la version légère (mesuré : tâches de 2,2 s à chaque remplacement)
rep('pre.onload = () => { try { for (const t of ts) { t.image = pre; t.needsUpdate = true; } } catch (e) {}',
    'pre.onload = async () => { try { if (pre.decode) await pre.decode(); } catch (e) {} try { for (const t of ts) { t.image = pre; t.needsUpdate = true; } } catch (e) {}')
rep('try { drawMapBase(); } catch (e) {} }); return RGNL.p; }',
    'try { drawMapBase(); } catch (e) {} }).then(devanturesLater).catch(e => console.warn("devantures", e)).then(detailsLater).catch(e => console.warn("details", e)); return RGNL.p; } /* V310.199 : devantures puis détails lointains, après les terres (terres-pretes et RGNL.done inchangés) */')
s = s.replace('const GAME_V = "310.198";', 'const GAME_V = "310.199";')
open(P, 'w', encoding='utf-8').write(s); print('V310.199 appliqué')
