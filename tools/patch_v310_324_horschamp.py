#!/usr/bin/env python3
"""V310.324 · Personnages hors du champ (fluidité en ville, 24.12.2026)
Mesuré pendant le dessin : 120 à 246 squelettes recalculés par image pour une trentaine de personnages à l'écran. Le tri « hors champ » (offHide) ne connaissait que les objets posés à la racine de la scène, pas les personnages rangés dans un lieu (terrasse, boutique, parc).
1. Chaque personnage rangé dans un groupe est trié comme les autres : mis de côté pendant le dessin s'il est hors du champ (marge de 3 m, 13 m quand le soleil fait des ombres), rendu juste après.
2. Le squelette d'un personnage n'est calculé que s'il est vraiment dessiné.
3. Corps, yeux et sourcils d'un même personnage partagent un seul squelette (avant : une copie chacun).
Même image. Témoin : ?hchamp=0. Usage : python3 tools/patch_v310_324_horschamp.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const HCH = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("function offHide() { OFFH.fr = ", '''/* V310.324 : personnages rangés dans un groupe (terrasse, boutique, parc) · même tri que les objets de la racine */
const HCH = { on: !/[?&]hchamp=0(&|$)/.test(location.search), L: [], hid: [], k: new WeakMap(), v0: new WeakMap(), c: 0, p: 0, i: 0, n: 0, v: new THREE.Vector3() };
/* le personnage d'un corps animé : le groupe animé par syncAllRigs, sinon le premier ancêtre qui contient aussi ses os */
function hchRoot(m) { const b = m.skeleton && m.skeleton.bones && m.skeleton.bones[0]; if (!b) return null; for (let p = m.parent; p && p !== scene; p = p.parent) for (let q = b; q && q !== scene; q = q.parent) if (q === p) return p; return null; }
/* recensement par petits bouts : 0,25 ms par image au plus, un objet de la racine est relu toutes les 10 s */
function hchList() { const t0 = performance.now(), C = scene.children, OBR = THREE.Object3D.prototype.onBeforeRender; let rig = null;
  for (let k = 0; k < 400 && performance.now() - t0 < 0.25; k++) { if (HCH.c >= C.length) { HCH.c = 0; HCH.L = HCH.L.filter(e => { let q = e.o; while (q.parent) q = q.parent; return q === scene; }); break; }
    const g = C[HCH.c++]; if (!g.children.length || g === carMesh || g === meMesh || g === camera || (G.parked && g === G.parked.mesh) || t0 - (HCH.v0.get(g) || -1e9) < 10000) continue; HCH.v0.set(g, t0);
    g.traverse(m => { if (!m.isSkinnedMesh) return; let r = hchRoot(m); if (!r) return; rig = rig || new Set(HQ.rigged); for (let p = r; p && p !== scene; p = p.parent) if (rig.has(p)) { r = p; break; } let e = HCH.k.get(r);
      if (!e) { let bad = r.parent === scene; r.traverse(c => { if (c.isLight || c.isCamera || c.isInstancedMesh || c.isPoints || c.isLine || c.onBeforeRender !== OBR || (c.frustumCulled === false && c.material)) bad = true; }); e = { o: r, r: -1, t: -1e9, ok: !bad, sk: [] }; HCH.k.set(r, e); if (!bad) HCH.L.push(e); } else if (e.ok && !HCH.L.includes(e)) HCH.L.push(e);
      hchPart(e, m); }); } }
/* corps, yeux et sourcils ont chacun une copie du même squelette : un seul calcul et un seul envoi suffisent */
function hchPart(e, m) { const s = m.skeleton; for (const q of e.sk) { if (q === s) return; if (q.bones.length !== s.bones.length || !q.bones.every((b, i) => b === s.bones[i]) || !q.boneInverses.every((b, i) => b.equals(s.boneInverses[i]))) continue; m.skeleton = q; HCH.p++; return; } if (e.sk.length < 12) e.sk.push(s); }
/* rayon autour des pieds, repris toutes les 10 s (accessoire ajouté, geste ample) */
function hchSize(now) { for (let k = 0, m = 0; k < HCH.L.length && k < 80 && m < 3; k++) { const e = HCH.L[HCH.i++ % HCH.L.length]; if (now - e.t < 10000) continue; m++; e.t = now; const B = OFFH.B.setFromObject(e.o); if (B.isEmpty()) { e.r = -1; continue; } B.getBoundingSphere(OFFH.S); HCH.v.setFromMatrixPosition(e.o.matrixWorld); const r = OFFH.S.radius + OFFH.S.center.distanceTo(HCH.v); e.r = isFinite(r) ? Math.max(e.r, r) : -1; } }
function hchHide(mg) { HCH.n = 0; HCH.hid.length = 0; if (!HCH.on) return; try { hchList(); } catch (e) {} hchSize(performance.now()); for (const e of HCH.L) { const o = e.o, p = o.parent; if (!o.visible || !p || e.r < 0 || e.r > 60) continue; OFFH.S.center.copy(o.position).applyMatrix4(p.matrixWorld); OFFH.S.radius = e.r + mg; if (!OFFH.F.intersectsSphere(OFFH.S)) { o.visible = false; o.__offF = OFFH.fr; HCH.hid.push(o); HCH.n++; } } }
function hchShow() { for (const o of HCH.hid) { o.visible = true; if (o.matrixAutoUpdate) o.updateMatrix(); if (o.parent) o.matrixWorld.multiplyMatrices(o.parent.matrixWorld, o.matrix); } HCH.hid.length = 0; }
/* le squelette : three.js le recalcule avant de savoir si le corps est dans le champ · ici, au moment où la carte graphique le demande */
if (HCH.on) try { const SP = THREE.Skeleton.prototype, u0 = SP.update; SP.update = function () { if (HCH.on) this.__tard = true; else u0.call(this); }; for (const k of ["boneTexture", "boneMatrices"]) Object.defineProperty(SP, k, { configurable: true, get() { if (this.__tard) { this.__tard = false; u0.call(this); } return this["__" + k]; }, set(v) { this["__" + k] = v; } }); } catch (e) {}
function offHide() { OFFH.fr = ''')
rep("OFFH.hid.push(o); } } OFFH.n = OFFH.hid.length; window.__offFr = OFFH.fr; }", "OFFH.hid.push(o); } } hchHide(mg); OFFH.n = OFFH.hid.length; window.__offFr = OFFH.fr; }")
rep("function offShow() {", "function offShow() { hchShow();")
rep("t = t.parent; if (t.__offF === window.__offFr && t !== meMesh && t !== carMesh) continue; }", "t = t.parent; if ((t.__offF === window.__offFr || g.__offF === window.__offFr) && t !== meMesh && t !== carMesh) continue; }")
open(f, "w", encoding="utf-8").write(s)
print("posé")
