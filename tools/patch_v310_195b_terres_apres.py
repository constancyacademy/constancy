# V310.195 · JEU LANCÉ PLUS VITE (Directeur 5/12 21h02 : « jeu lancé en 10 s maximum sur téléphone (×4 + 4G) », Thomas 18h59 : « 47 secondes… c'est impossible »)
# Profil CPU du chargement (tests/profil_chargement.js, téléphone ×4 + 4G, V310.194) : 51 s dont buildWorld 11,9 s, les terres autour de l'île
# (buildRegions : reliefs, continent, forêts, routes) 8,7 s, la carte du téléphone (drawMapBase) 1,4 s, la vie de la ville qui tournait SOUS l'écran
# de chargement (piétons, circulation, écrans géants) ~3 s.
# Sur les plateformes : 1) les terres se construisent APRÈS l'entrée en jeu, par petits morceaux de 30 ms (elles sont à plusieurs centaines de mètres
#    du départ, derrière le brouillard) · même monde au mètre près : le tirage au sort reprend exactement où il était (311 543 tirages mis de côté,
#    contrôlés à la fin : stat terres-pretes, ou terres-ecart) · ?terres=0 pour l'ancien chemin
# 2) la carte du téléphone se dessine juste après l'entrée en jeu, puis une 2e fois avec les routes des terres
# 3) sous l'écran de chargement, la vie de la ville (circulation, piétons, écrans) attend l'entrée en jeu
import sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('function mulberry(s) { return () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }',
    'function mulberry(s) { const f = () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; f.st = () => s; /* V310.195 : état lisible (terres construites plus tard avec le même tirage) */ return f; }')
rep('const BWS = { t: 0, n: 0 };', '''const BWS = { t: 0, n: 0, lim: 0 };
/* V310.195 · plateformes : les terres (buildRegions) après l'entrée en jeu, même tirage au sort (voir tools/patch_v310_195b_terres_apres.py) */
const RGNL = { N: 311543, r: null, p: null, map: false, ok: () => !!PORTAL && !LIGHT && !CREATOR && !/[?&]terres=0/.test(location.search) };
function regionsLater() { if (!RGNL.r || RGNL.p) return RGNL.p; let n = 0; const r0 = RGNL.r, rc = () => { n++; return r0(); }; RGNL.t0 = performance.now(); BWS.lim = 30; BWS.t = performance.now(); try { stat("terres-debut"); } catch (e) {}
  RGNL.p = buildRegions(rc).catch(e => console.warn("terres", e)).then(() => { BWS.lim = 0; try { flushBatches(); farFogAll(); } catch (e) { console.warn("terres", e); } try { cullChunks.big = null; CSM.list = null; } catch (e) {} try { GRS.cx = 1e9; } catch (e) {}
    window.__terres = { ms: Math.round(performance.now() - RGNL.t0), n }; try { stat(n === RGNL.N ? "terres-pretes" : "terres-ecart"); } catch (e) {} try { drawMapBase(); } catch (e) {} }); return RGNL.p; }
function afterStartTick() { if (!RGNL.r && !RGNL.map) return; if (typeof G === "undefined" || G.mode !== "play" || document.getElementById("plLoad")) return; if (RGNL.map) { RGNL.map = false; try { drawMapBase().then(() => setTimeout(regionsLater, 300)); } catch (e) { regionsLater(); } } else regionsLater(); }
setInterval(() => { try { afterStartTick(); } catch (e) {} }, 400);''')
rep('const bwSlice = (ms = 120) => (performance.now() - BWS.t > ms ? bwYield() : null);', 'const bwSlice = (ms = 120) => (performance.now() - BWS.t > (BWS.lim || ms) ? bwYield() : null); /* V310.195 : en jeu, morceaux de 30 ms */')
rep('try { await buildRegions(r); } catch (e) { console.warn("terres", e); }',
    'if (RGNL.ok()) { for (const R of REG) { regGrid(R); await bwSlice(); } /* grilles du relief avant (sans tirage) : le sol se lit vite dès l’entrée en jeu */ RGNL.r = mulberry(r.st()); for (let i = 0; i < RGNL.N; i++) r(); } else { try { await buildRegions(r); } catch (e) { console.warn("terres", e); } }')
rep('await drawMapBase(); bwp(0.84, 0.85);', 'if (RGNL.r) RGNL.map = true; else await drawMapBase(); bwp(0.84, 0.85);')
rep('  if (G.mode !== "gym" && G.mode !== "quiz") updateWorldLife(', '  if (G.mode !== "gym" && G.mode !== "quiz" && !(PORTAL && G.mode !== "play" && document.getElementById("plLoad"))) /* V310.195 : pas sous l\'écran de chargement avant l\'entrée en jeu */ updateWorldLife(')
rep('function cgLater() { if (!CGL.on || CGL.p || (G.mode !== "play"', 'function cgLater() { if (PORTAL && document.getElementById("plLoad")) return; /* V310.195 : pas sous l\'écran de chargement (les modèles des zones lointaines passaient pendant la 1re image) */ if (!CGL.on || CGL.p || (G.mode !== "play"')
open(P, 'w', encoding='utf-8').write(s); print('V310.195b appliqué')
# (suite) les zones différées (parc, campagne, Mont…) attendent que l'écran de chargement soit parti (60 s au plus, avant 20 s) et que les terres
# soient construites (90 s au plus) : sous l'écran, elles retardaient la 1re image du jeu · après les terres, leur relief se lit dans la grille (rapide)
s = open(P, encoding='utf-8').read()
a = 'const step = () => { if (PORTAL && document.getElementById("plLoad") && performance.now() - (DEFER.plT0 || (DEFER.plT0 = performance.now())) < 20000) { setTimeout(step, 300); return; } /* V310.189 */'
if s.count(a) != 1: sys.exit('ancre step')
s = s.replace(a, 'const step = () => { if (PORTAL && document.getElementById("plLoad") && performance.now() - (DEFER.plT0 || (DEFER.plT0 = performance.now())) < 60000) { setTimeout(step, 300); return; } /* V310.189 · V310.195 : 60 s */ if (RGNL.r && !RGNL.done && performance.now() - (DEFER.rgT0 || (DEFER.rgT0 = performance.now())) < 90000) { setTimeout(step, 300); return; } /* V310.195 : après les terres */')
a = 'window.__terres = { ms: Math.round(performance.now() - RGNL.t0), n };'
if s.count(a) != 1: sys.exit('ancre terres')
s = s.replace(a, 'RGNL.done = true; ' + a)
open(P, 'w', encoding='utf-8').write(s); print('V310.195b suite appliquée')
