# V310.189 · demande du Directeur (4/12 22h00, Thomas 21h37 « qu'on soit sûr d'adhérer à CrazyGames ») : la fin du chargement réparée
# Mesuré (tests/barre_fin.js, zip CrazyGames, téléphone, 4G 10 Mbit/s) : V310.174 partie-lancee à 21,4-21,8 s (barre à 46 % à l'entrée) · V310.188 à 23,8 s, barre bloquée de 90 à 99 % pendant 14 s
# (depuis V310.186 elle sautait à 90 % dès le début de la construction, alors que le téléchargement n'était qu'à 60 %) · V310.188 sans la vidéo : 20,1-21,2 s.
# 1) la barre suit téléchargement ET construction ensemble (60 % + 40 %), ne saute plus à 90 %, avance d'au moins 0,1 point toutes les 0,5 s (une décimale), ne recule jamais
# 2) la vidéo de chargement joue pendant le téléchargement et s'arrête sur son image dès que la construction de la ville commence (elle volait du temps à la construction)
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('if ((real >= .99 || bwF > 0 || (pct0 >= 80 && Date.now() - window.__plSt > 4000)) && !window.__plR1) {',
    'if (bwF > 0 && !window.__plVidStop) { window.__plVidStop = 1; try { const vv = ov.querySelector("#plSlides video"); if (vv) vv.pause(); } catch (e) {} } /* V310.189 : la vidéo s\'arrête sur son image quand la ville se construit */ if ((bwF > .5 || (real >= .99 && bwF > 0)) && !window.__plR1) {')
rep('const pB = bwF > 0 ? Math.min(99.9, 90 + 9.9 * bwF) : 0, pct = Math.max(window.__plPct || 0, window.__plR1 && !bwF ? Math.round(90 + 9 * (1 - Math.exp(-(Date.now() - window.__plR1) / 9000))) : 0, pct0, Math.floor(pB)), pd = Math.max(window.__plPd || 0, pct, pB); window.__plPd = pd;',
    'const tgt = Math.min(99.9, Math.max(60 * Math.min(1, real) + 40 * bwF, 60 * fake)), pd0 = window.__plPd || 0, pd = Math.max(pd0, tgt, Math.min(99.5, tgt + 6, pd0 + .05)), pct = Math.max(window.__plPct || 0, Math.floor(pd)); window.__plPd = pd; /* V310.189 : téléchargement 60 % + construction 40 %, jamais de saut à 90 %, toujours en mouvement */')
rep('ov.querySelector("b").textContent = (pd >= 90 && pd < 100 && bwF > 0 ? pd.toFixed(1) : Math.round(pd)) + "%";', 'ov.querySelector("b").textContent = (pd < 100 ? pd.toFixed(1) : 100) + "%";')
rep('const GAME_V = "310.188";', 'const GAME_V = "310.189";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612042330', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.189 appliqué')

# 3) CAUSE TROUVÉE avec la porte de Thomas (téléphone ralenti ×4 + 4G) : l'écran de chargement se retirait tout seul 9 s après la fin du téléchargement (sécurité V310.91 contre un écran caché dessous),
# alors que la ville était encore en construction · le joueur voyait 20 s d'écran figé sans barre. La sécurité attend maintenant la fin de la construction (ou 20 s sans aucun progrès de la construction).
s = open(P, encoding='utf-8').read()
rep('if (G.mode !== "play" && !window.__pkWait && (real >= .95 || Date.now() - (window.__pkT || t0) > 45000)) { window.__plWait = (window.__plWait || 0) + 1;',
    'if (bwF !== window.__plBwL) { window.__plBwL = bwF; window.__plBwT = Date.now(); } const bld = bwF > 0 && bwF < 1 && Date.now() - (window.__plBwT || 0) < 20000; if (bld) { window.__plWait = 0; window.__plW0 = 0; } /* V310.189 : jamais retiré pendant que la ville se construit */ if (G.mode !== "play" && !window.__pkWait && !bld && (real >= .95 || Date.now() - (window.__pkT || t0) > 45000)) { window.__plWait = (window.__plWait || 0) + 1;')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · écran de chargement gardé pendant la construction')

# 4) LA 1re IMAGE DU JEU (mesurée sur la porte : 4,1 s d'un bloc au téléphone ralenti ×4, la barre figée à 99,6 %) : 19 programmes de dessin (oiseaux, particules, ciel,
# objets posés par l'accueil et le départ) se compilaient tous dans la 1re image · sur les plateformes, ils se compilent maintenant 2 objets à la fois avec des pauses,
# écran de chargement encore là (la barre finit 97 → 99,9 % avec eux), puis la 1re image part · rien ne change à l'écran ni sur constancy.fr
s = open(P, encoding='utf-8').read()
WARM = r'''/* V310.189 · plateformes : les programmes de dessin encore jamais compilés (objets posés par l'accueil et le départ) se compilent par petits paquets avant la 1re image, sous l'écran de chargement */
async function warmPlay() { const r = renderer, pr = r && r.properties; if (!pr || !r.compile) return; const L = [], lights = []; try { scene.updateMatrixWorld(); } catch (e) {}
  scene.traverse(o => { if (!o.material) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; try { if (ms.some(m => m && !pr.get(m).programs)) L.push(o); } catch (e) {} /* jamais compilé */ }); scene.traverseVisible(o => { if (o.isLight) lights.push(o); });
  const trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own("traverse"), oV = own("traverseVisible"); let i = 0, t = performance.now(); window.__plWarmN = L.length;
  while (i < L.length) { const lot = L.slice(i, i + 2); i += lot.length;
    try { scene.traverse = cb => { for (const o of lot) cb(o); }; scene.traverseVisible = cb => { for (const o of lights) cb(o); }; r.compile(scene, camera); } catch (e) {}
    finally { if (oT) scene.traverse = trav; else delete scene.traverse; if (oV) scene.traverseVisible = travV; else delete scene.traverseVisible; }
    window.__plWarmF = i / L.length; if (i < L.length && performance.now() - t > 40) { await new Promise(ok => setTimeout(ok, 0)); t = performance.now(); } }
  window.__plWarmF = 1; }
'''
a = s.index('\nasync function upNear()')
s = s[:a] + '\n' + WARM.rstrip('\n') + s[a:]
rep('function renderFrame0() { if (window.__norender) return; if (PORTAL && G.mode !== "play"',
    'function renderFrame0() { if (window.__norender) return; if (PORTAL && G.mode === "play" && !window.__plWarmD && document.getElementById("plLoad")) { if (!window.__plWarmT) { window.__plWarmT = performance.now(); warmPlay().catch(() => {}).then(() => { window.__plWarmD = Math.max(1, Math.round(performance.now() - window.__plWarmT)); }); } return; } /* V310.189 : 1re image après la compilation en petits paquets */ if (PORTAL && G.mode !== "play"')
rep('if (G.mode === "play") { clearInterval(iv); ov.style.transition = "opacity .6s";',
    'if (G.mode === "play" && !window.__plWarmD && !window.__plPlayT) window.__plPlayT = Date.now(); if (G.mode === "play" && (window.__plWarmD || Date.now() - window.__plPlayT > 12000)) { clearInterval(iv); ov.style.transition = "opacity .6s"; /* V310.189 : l\'écran part quand la 1re image est prête */')
# la barre : téléchargement 60 %, construction 37 %, compilation de la 1re image 2,9 %
rep('const tgt = Math.min(99.9, Math.max(60 * Math.min(1, real) + 40 * bwF, 60 * fake))', 'const tgt = Math.min(99.9, Math.max(60 * Math.min(1, real) + 37 * bwF + 2.9 * (window.__plWarmD ? 1 : window.__plWarmF || 0), 60 * fake))')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · 1re image préparée en petits paquets')

# 5) les quartiers différés (campagne, montagne…) ne se construisent pas sous l'écran de chargement des plateformes : ils attendent que la 1re image soit à l'écran (comme avant, ils se construisaient déjà en jeu), 20 s au plus
s = open(P, encoding='utf-8').read()
rep('const step = () => { const it = pick(); if (!it) { DEFER.busy = false;',
    'const step = () => { if (PORTAL && document.getElementById("plLoad") && performance.now() - (DEFER.plT0 || (DEFER.plT0 = performance.now())) < 20000) { setTimeout(step, 300); return; } /* V310.189 */ const it = pick(); if (!it) { DEFER.busy = false;')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · quartiers différés après l\'écran de chargement')

# 6) sous l'écran de chargement des plateformes, plus aucune image de la vue titre (elle n'est jamais vue) : sa 1re image compilait ses programmes d'un bloc (1,6 s au téléphone ralenti, barre figée à 97 %) · ils passent dans la compilation en petits paquets
s = open(P, encoding='utf-8').read()
rep('if (PORTAL && G.mode !== "play" && document.getElementById("plLoad")) { const n = performance.now(); if (n - (renderFrame0.lt || 0) < 1500) return; renderFrame0.lt = n; }',
    'if (PORTAL && G.mode !== "play" && document.getElementById("plLoad")) return; /* V310.189 : aucune image sous l\'écran de chargement (V310.144 : une toutes les 1,5 s) */')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · aucune image sous l\'écran de chargement')

# 7) (Thomas, 5/12 9h48 : « règle ça une bonne fois pour toutes ») LA 1re IMAGE DÉCOUPÉE : sous l'écran de chargement, la vue du départ est dessinée par morceaux de 40 objets
# dans une petite image invisible (64 × 64) · chaque morceau envoie ses formes et ses textures à la carte graphique et compile ses programmes, la barre avance à chaque morceau (97 → 99,9 %) ·
# la vraie 1re image n'a plus rien à préparer · programmes compilés un objet à la fois
s = open(P, encoding='utf-8').read()
rep('const lot = L.slice(i, i + 2);', 'const lot = L.slice(i, i + 1);')
rep('window.__plWarmF = i / L.length; if (i < L.length && performance.now() - t > 40) {', 'window.__plWarmF = i / L.length; if (performance.now() - t > 40) {')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · 1re image découpée')

# 8) la barre restait à 97,4 % pendant la préparation de la 1re image : les modèles chargés après l'entrée en jeu rallongeaient la liste des téléchargements, le « téléchargé » retombait sous 100 %
# → une fois la construction commencée, le téléchargement compte pour 100 % · morceaux de 150 objets (40 : trop de passages sur toute la ville) ·
# la vidéo de chargement tourne jusqu'au bout (Thomas, 5/12 9h50 : « on est censé voir une vidéo que t'as créée »), elle n'est plus arrêtée au début de la construction
s = open(P, encoding='utf-8').read()
rep('const tgt = Math.min(99.9, Math.max(60 * Math.min(1, real) + 37 * bwF', 'const tgt = Math.min(99.9, Math.max(60 * (bwF > 0 ? 1 : Math.min(1, real)) + 37 * bwF')
rep('if (bwF > 0 && !window.__plVidStop) { window.__plVidStop = 1; try { const vv = ov.querySelector("#plSlides video"); if (vv) vv.pause(); } catch (e) {} } /* V310.189 : la vidéo s\'arrête sur son image quand la ville se construit */ ', '')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · barre jusqu\'à 99,9 %, vidéo jusqu\'au bout')



# 11) (Thomas, 5/12 9h48 : « règle ça une bonne fois pour toutes ») LA FIN DE LA BARRE TENUE PAR LE NAVIGATEUR, PLUS PAR LE JEU :
# dès que la ville est à moitié construite (« Starting your engine… »), la barre suit la vraie progression mais glisse vers chaque nouvelle valeur en 2,5 s (animation du navigateur,
# qui tourne même quand le jeu calcule), le pourcentage s'efface, la vidéo continue · l'écran part quand le jeu tourne déjà régulièrement dessous (3 images de suite à moins de 120 ms, 3 s au plus après la préparation),
# la barre file à 100 % puis fondu · le pourcentage envoyé au tableau ne change pas
s = open(P, encoding='utf-8').read()
rep('try { const bi = ov.querySelector("i"); bi.style.transition = "transform .6s linear"; const lb = ov.querySelector(".plL"); if (lb) lb.textContent = "Starting your engine…"; } catch (e) {} }',
    'try { const bi = ov.querySelector("i"); bi.style.transition = "transform 2.5s linear"; window.__plFin = 1; const lb = ov.querySelector(".plL"); if (lb) lb.textContent = "Starting your engine…"; const bb = ov.querySelector("b"); if (bb) { bb.style.display = "none"; if (bb.previousSibling && bb.previousSibling.nodeType === 3) bb.previousSibling.nodeValue = ""; } } catch (e) {} } /* V310.189 : la fin de la barre est une animation du navigateur, elle ne s\'arrête jamais */')
rep('ov.querySelector("b").textContent = (pd < 100 ? pd.toFixed(1) : 100) + "%"; ov.querySelector("i").style.transform = "scaleX(" + Math.max(3, pd) / 100 + ")";',
    'if (!window.__plFin) { ov.querySelector("b").textContent = (pd < 100 ? pd.toFixed(1) : 100) + "%"; ov.querySelector("i").style.transform = "scaleX(" + Math.max(3, pd) / 100 + ")"; } else ov.querySelector("i").style.transform = "scaleX(" + Math.min(99.7, pd + Math.min(2, (99.8 - pd) / 2)) / 100 + ")"; /* V310.189 : la barre suit la vraie progression avec 2,5 s d\'avance glissée par le navigateur */')
rep('if (G.mode === "play" && (window.__plWarmD || Date.now() - window.__plPlayT > 12000)) { clearInterval(iv); ov.style.transition = "opacity .6s"; /* V310.189 : l\'écran part quand la 1re image est prête */ ov.style.opacity = "0"; setTimeout(() => ov.remove(), 700);',
    'if (G.mode === "play" && (window.__plSmooth || Date.now() - window.__plPlayT > 15000)) { clearInterval(iv); try { const bi = ov.querySelector("i"); bi.style.transition = "transform .3s ease-out"; bi.style.transform = "scaleX(1)"; } catch (e) {} ov.style.transition = "opacity .6s .3s"; /* V310.189 : l\'écran part quand le jeu tourne déjà régulièrement dessous */ ov.style.opacity = "0"; setTimeout(() => ov.remove(), 1000);')
rep('/* V310.189 : 1re image après la compilation en petits paquets */',
    '/* V310.189 : 1re image après la compilation en petits paquets */ if (PORTAL && window.__plWarmD && !window.__plSmooth) { const n = performance.now(), d = n - (renderFrame0.sl || 0); renderFrame0.sl = n; renderFrame0.sk = d < 120 ? (renderFrame0.sk || 0) + 1 : 0; if (renderFrame0.sk >= 3 || n - window.__plWarmT - window.__plWarmD > 3000) window.__plSmooth = Math.round(n); }')
open(P, 'w', encoding='utf-8').write(s)
print('V310.189 · fin de barre animée par le navigateur, écran parti quand le jeu est fluide')
