# V310.157 · CONSTRUCTION DE LA VILLE SANS GROS BLOCAGE (tâche 5 de l'expert jeu, fuite n°2 : 26 % des arrivées CrazyGames perdues au chargement)
# Mesuré (tests/prof_build.js + tests/prof_cpu.js, porte cg) : après buildWorld, la PREMIÈRE IMAGE bloquait la page 4,6 s d'un coup (dans le cloud) : 2,6 s d'envoi des textures (texImage2D)
# et 2,6 s de compilation des shaders, plus renderer.compile() d'un seul bloc juste avant.
# Maintenant warmGPU() fait ce travail par petits morceaux entre deux images, pendant l'écran de chargement : shaders compilés 6 matériaux à la fois, textures envoyées 4 à la fois
# (rendu d'un petit carré dans une image de 1 × 1 pixel), chaque morceau limité à ~40 ms puis une pause · rien ne change à l'écran.
import os
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('await bwYield(); try { renderer.compile(scene, camera); } catch (e) {} });',
    'await bwYield(); try { await warmGPU(); } catch (e) { try { renderer.compile(scene, camera); } catch (e2) {} } });')
rep('const bwYield = () => new Promise(ok => setTimeout(ok, 0));',
    r'''const bwYield = () => new Promise(ok => setTimeout(ok, 0));
/* V310.157 · shaders et textures préparés par petits morceaux entre deux images (plus de premier rendu qui bloque la page plusieurs secondes) */
async function warmGPU() { if (!renderer || !camera || !scene) return; const t0 = performance.now(); const objs = [], mats = new Map(), texs = new Set();
  scene.traverse(o => { const m = o.material; if (!m) return; const ms = Array.isArray(m) ? m : [m]; ms.forEach(q => { if (!q) return; if (!mats.has(q)) mats.set(q, o); ["map", "emissiveMap", "alphaMap", "normalMap", "bumpMap", "aoMap", "lightMap", "roughnessMap", "metalnessMap", "specularMap"].forEach(k => { const t = q[k]; if (t && t.isTexture && !t.isRenderTargetTexture && !t.isVideoTexture && t.image) texs.add(t); }); }); });
  /* 1) shaders : compile() du moteur parcourt toute la scène, on lui donne un petit lot d'objets à la fois (même scène, mêmes lumières, même brouillard : même programme qu'au vrai rendu) */
  const L = [...mats.entries()], trav = scene.traverse, travV = scene.traverseVisible, lights = []; scene.traverseVisible(o => { if (o.isLight) lights.push(o); }); let i = 0;
  while (i < L.length) { const ts = performance.now(); while (i < L.length && performance.now() - ts < 30) { const lot = L.slice(i, i + 24).map(x => x[1]); i += lot.length; try { scene.traverse = cb => { lot.forEach(o => cb(o)); }; scene.traverseVisible = cb => { lights.forEach(o => cb(o)); }; renderer.compile(scene, camera); } catch (e) {} finally { scene.traverse = trav; scene.traverseVisible = travV; } }
    await bwYield(); }
  /* 2) textures : un petit carré qui porte la texture, dessiné dans une image de 1 × 1 pixel hors écran (l'envoi à la carte graphique se fait là) */
  const rt = new THREE.WebGLRenderTarget(1, 1), sc = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 2), mt = new THREE.MeshBasicMaterial(), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mt); q.position.z = -1; sc.add(q);
  const T = [...texs]; let j = 0; const prev = renderer.getRenderTarget();
  try { while (j < T.length) { const ts = performance.now(); let k = 0; while (j < T.length && k < 4 && performance.now() - ts < 40) { mt.map = T[j]; mt.needsUpdate = true; try { renderer.setRenderTarget(rt); renderer.render(sc, cam); } catch (e) {} j++; k++; } renderer.setRenderTarget(prev); await bwYield(); } }
  finally { renderer.setRenderTarget(prev); mt.map = null; mt.dispose(); q.geometry.dispose(); rt.dispose(); }
  window.__warm = { mats: L.length, tex: T.length, ms: Math.round(performance.now() - t0) }; }''')
open(p, "w", encoding="utf-8").write(s); print("OK", n)
