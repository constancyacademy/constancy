# V310.287 · lot graphismes (Thomas 17.12 : niveau GTA IV) : ombres du soleil sur ordinateur
# Voitures, passants et personnages projettent une vraie ombre au sol (carte 2048, ±42 m autour du joueur, même direction que la lumière du soleil)
# Décidé au démarrage (jamais basculé en jeu : pas de recompilation des matériaux) · ordinateur seulement (souris), pas en mode léger
# La nuit (lune) : pas d'ombre projetée (carte vidée puis plus recalculée), seulement l'ombre de contact
# Faisceaux de phares du trafic : ils restaient allumés toute la journée après une nuit (éteints avant le retour anticipé)
# Coupé pour la partie si l'ordinateur tombe sous 48 i/s deux fois de suite (stat « ombres-coupees ») · ?noshadow=1 pour tester sans
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('sun = new THREE.DirectionalLight(0xffe2c0, 0.8); scene.add(sun); scene.add(sun.target);',
    'sun = new THREE.DirectionalLight(0xffe2c0, 0.8); scene.add(sun); scene.add(sun.target); sunShadowInit();')

rep('function renderFrame0() {', '''const SUNSH = { on: false, act: true, cut: false, scan: 0, n: 0, fr: 0, ft: 0, slow: 0, cast: [] };
function sunShadowInit() { /* V310.287 */ try { SUNSH.on = !TOUCH_DEV() && !LIGHT && !!renderer.capabilities.isWebGL2 && !/[?&]noshadow=1/.test(location.search); if (!SUNSH.on) return;
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); const C = sun.shadow.camera; C.left = -42; C.right = 42; C.top = 42; C.bottom = -42; C.near = 1; C.far = 420; C.updateProjectionMatrix(); sun.shadow.bias = -0.0005; sun.shadow.normalBias = 0.03; } catch (e) { SUNSH.on = false; } }
function sunShadowScan() { const lit = m => m && /Lambert|Phong|Standard/.test(m.type), bx = new THREE.Box3(), sz = new THREE.Vector3();
  for (const o of scene.children) { const u = o.userData || {}; if (u.shS) continue;
    if (u.isCar || u.q || o === meMesh || (typeof HUMANS !== "undefined" && HUMANS.has(o))) { u.shS = 1; o.traverse(m => { if (m.isMesh && !(m.userData && m.userData.carShadow) && lit(Array.isArray(m.material) ? m.material[0] : m.material)) { m.castShadow = SUNSH.act; SUNSH.cast.push(m); } }); continue; }
    if (o.isMesh && o.geometry && !o.isInstancedMesh && lit(Array.isArray(o.material) ? o.material[0] : o.material)) { if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); bx.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld); bx.getSize(sz); if (sz.y < 3 && sz.x * sz.z > 60) o.receiveShadow = true; u.shS = 1; }
    else if (o.isGroup && !u.shG) { u.shG = 1; o.traverse(m => { if (m !== o && m.isMesh && m.geometry && !m.isInstancedMesh && lit(Array.isArray(m.material) ? m.material[0] : m.material)) { if (!m.geometry.boundingBox) m.geometry.computeBoundingBox(); bx.copy(m.geometry.boundingBox).applyMatrix4(m.matrixWorld); bx.getSize(sz); if (sz.y < 3 && sz.x * sz.z > 60) m.receiveShadow = true; } }); } } }
function sunShadowCut() { SUNSH.cut = true; for (const m of SUNSH.cast) m.castShadow = false; SUNSH.cast = []; renderer.shadowMap.needsUpdate = true; setTimeout(() => { try { renderer.shadowMap.autoUpdate = false; } catch (e) {} }, 300); try { stat("ombres-coupees"); } catch (e) {} }
function sunShadowTick() { if (!SUNSH.on || SUNSH.cut) return; const now = performance.now();
  if (now - SUNSH.scan > (SUNSH.n < 4 ? 700 : 1500)) { SUNSH.scan = now; SUNSH.n++; sunShadowScan(); if (SUNSH.n === 3) try { stat("ombres-on"); } catch (e) {} }
  const want = nightK < 0.5; if (want !== SUNSH.act) { SUNSH.act = want; for (const m of SUNSH.cast) m.castShadow = want; renderer.shadowMap.autoUpdate = true; renderer.shadowMap.needsUpdate = true; SUNSH.off = want ? 0 : now; } /* la nuit : pas d'ombre de lune (noire et trop dure sous les lampadaires) */ if (!SUNSH.act && SUNSH.off && now - SUNSH.off > 400) { renderer.shadowMap.autoUpdate = false; SUNSH.off = 0; }
  const t = sun.target.position, q = 84 / 2048; t.x = Math.round(t.x / q) * q; t.z = Math.round(t.z / q) * q; sun.position.set(t.x - 160, t.y + 220, t.z + 100); /* calé sur la grille de la carte : pas de scintillement des bords */
  if (G.mode === "play" && !document.hidden) { SUNSH.fr++; if (!SUNSH.ft) SUNSH.ft = now; if (now - SUNSH.ft > 2500) { const fps = SUNSH.fr * 1000 / (now - SUNSH.ft); SUNSH.fr = 0; SUNSH.ft = now; SUNSH.slow = fps < 48 ? SUNSH.slow + 1 : 0; if (SUNSH.slow >= 2 && !/[?&]shadowkeep=1/.test(location.search)) sunShadowCut(); } } else { SUNSH.fr = 0; SUNSH.ft = 0; } }
function renderFrame0() {''')
rep('  camShield(); /* V310.249b */', '  camShield(); /* V310.249b */ try { sunShadowTick(); } catch (e) {}')
rep("""CARL.head.visible = CARL.tail.visible = k > 0.01 && !G.inside; if (!CARL.head.visible) return;
  if (CARL.beam) CARL.beam.visible = false;""", """CARL.head.visible = CARL.tail.visible = k > 0.01 && !G.inside; if (CARL.beam) CARL.beam.visible = false; /* V310.287 : les faisceaux du trafic restaient allumés le jour après une nuit */ if (!CARL.head.visible) return;""")
open(dst, "w", encoding="utf-8").write(s)
print("ok ombres")
