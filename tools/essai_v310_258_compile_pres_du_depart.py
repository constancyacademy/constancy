# V310.258 · Chargement iPhone bloqué à 94 % (file de l'Expert n°3) : 94 % = la compilation de TOUS les programmes de dessin de la ville (compileSliced, barre 92 → 94 %) avant la 1re image · sur téléphone, seuls les objets autour du point de départ (400 m, mêmes règles que upNear) sont compilés avant l'entrée · le reste se compile après l'entrée, en fond, un objet à la fois, quand le joueur roule doucement ou s'arrête
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c==n,(a[:90],c); s=s.replace(a,b)
rep("async function compileSliced() { const L = [], lights = [], trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own(\"traverse\"), oV = own(\"traverseVisible\");\n  scene.traverse(o => { if (o.material) L.push(o); });",
"""const NEARC = { on: false, rest: 0 }; /* V310.258 */
function nearStart() { let sx = LM.home.x, sz = LM.home.z; try { const sv = store.load(), q = sv && (sv.carPos || sv.mePos); if (q && isFinite(q.x) && isFinite(q.z)) { sx = q.x; sz = q.z; } } catch (e) {} const v = new THREE.Vector3(); return o => { if (o.frustumCulled === false || !o.geometry) return true; const g = o.geometry; if (!g.boundingSphere) { try { g.computeBoundingSphere(); } catch (e) { return true; } } const bs = g.boundingSphere; if (!bs) return true; v.copy(bs.center).applyMatrix4(o.matrixWorld); const rad = bs.radius * o.matrixWorld.getMaxScaleOnAxis(); return rad > 900 || Math.hypot(v.x - sx, v.z - sz) - rad < 400; }; }
async function compileSliced() { const L = [], lights = [], trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own("traverse"), oV = own("traverseVisible");
  const near = TOUCH_DEV() ? (NEARC.on = true, (() => { try { scene.updateMatrixWorld(); } catch (e) {} return nearStart(); })()) : null; let skip = 0;
  scene.traverse(o => { if (o.material) { if (near && !near(o)) skip++; else L.push(o); } }); NEARC.rest = skip; /* V310.258 : sur téléphone, seulement autour du point de départ (le reste après l'entrée, voir restCompile) */""")
rep("async function warmPlay() { const r = renderer, pr = r && r.properties; if (!pr || !r.compile) return; const L = [], lights = []; try { scene.updateMatrixWorld(); } catch (e) {}\n  scene.traverse(o => { if (!o.material) return;",
    "async function warmPlay() { const r = renderer, pr = r && r.properties; if (!pr || !r.compile) return; const L = [], lights = []; try { scene.updateMatrixWorld(); } catch (e) {}\n  const near = NEARC.on ? nearStart() : null; /* V310.258 */\n  scene.traverse(o => { if (!o.material) return; if (near && !near(o)) return;")
# compilation du reste, après l'entrée : un objet à la fois, jamais en roulant vite, jamais pendant une cinématique
rep("async function upNear() {",
"""async function restCompile() { if (!NEARC.on || NEARC.going) return; NEARC.going = true; const r = renderer, pr = r && r.properties; if (!pr || !r.compile) return; const L = [], lights = []; let t0 = performance.now(), n = 0;
  scene.traverse(o => { if (!o.material) return; const ms = Array.isArray(o.material) ? o.material : [o.material]; try { if (ms.some(m => m && !pr.get(m).programs)) L.push(o); } catch (e) {} }); scene.traverseVisible(o => { if (o.isLight) lights.push(o); });
  const trav = scene.traverse, travV = scene.traverseVisible, own = k => Object.prototype.hasOwnProperty.call(scene, k), oT = own("traverse"), oV = own("traverseVisible"), wait = ms => new Promise(ok => setTimeout(ok, ms));
  for (const o of L) { for (let k = 0; k < 40 && (document.hidden || (typeof CINE !== "undefined" && CINE.on) || (!G.onFoot && Math.abs(G.car.v || 0) > 18)); k++) await wait(500);
    const ms = Array.isArray(o.material) ? o.material : [o.material]; let need = false; try { need = ms.some(m => m && !pr.get(m).programs); } catch (e) {} if (!need) continue; const p0 = r.info.programs.length;
    try { scene.traverse = cb => cb(o); scene.traverseVisible = cb => { for (const l of lights) cb(l); }; r.compile(scene, camera); } catch (e) {} finally { if (oT) scene.traverse = trav; else delete scene.traverse; if (oV) scene.traverseVisible = travV; else delete scene.traverseVisible; }
    if (r.info.programs.length > p0) { n++; await wait(180); } else await wait(0); }
  window.__restCompile = { objets: L.length, programmes: n, s: Math.round((performance.now() - t0) / 100) / 10 }; }
{ let restT = 0; const restIv = setInterval(() => { try { if (!NEARC.on) { if (window.__bwF >= 1) clearInterval(restIv); return; } if (typeof G === "undefined" || G.mode !== "play" || document.getElementById("plLoad")) { restT = 0; return; } restT += 1; if (restT >= 8) { clearInterval(restIv); restCompile(); } } catch (e) {} }, 1000); } /* 8 s après la disparition de l'écran de chargement */
async function upNear() {""")
assert s.count('GAME_V = "310.257"')==1; s=s.replace('GAME_V = "310.257"','GAME_V = "310.258"')
open(p,'w').write(s); print("ok")
