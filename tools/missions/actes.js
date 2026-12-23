/* ---------- SOCLE DES MISSIONS AJOUTÉES (PR12, puis LM4, LM7 et LM8) ----------
   Une mission = une entrée de ACTX : { go(c) à l'annonce, tick(dt, me, v) à chaque image, end(ok, pay) au paiement, v() score de la médaille, clean() }.
   Elle passe par actStart, updateAct et actEnd : barre, médaille, revanche et rangement sont ceux de LM2. */
const ACTX = {}, ACM = {};
const ACTR = ["fourgon", "rouge", "crew", "panne", "paparazzi"]; /* l'ordre des 5 premières ne change pas, les nouvelles suivent */
function actRot() { return ACTR[ACT.rot % ACTR.length]; }
function actxForce() { const m = (location.search.match(/[?&]mission=(\w+)/) || [])[1]; return m && Object.prototype.hasOwnProperty.call(ACTX, m) ? m : null; }
/* un modèle posé d'un seul tenant (1 dessin), chargé à la demande, taille L en mètres sur sa plus grande longueur, pieds au sol */
function acxMod(k, L, cb) { const A = ACM[k] || (ACM[k] = { q: [] }); if (A.geo) { cb(acxMesh(A)); return; } A.q.push(cb); if (A.p || !THREE.GLTFLoader) return; A.p = 1;
  try { new THREE.GLTFLoader().load("assets/3d/" + k + ".glb", gl => { try { let me = null; gl.scene.updateMatrixWorld(true); gl.scene.traverse(o => { if (!me && o.isMesh) me = o; }); if (!me) return; const g = me.geometry; dqGeo(g); g.applyMatrix4(me.matrixWorld); g.computeBoundingBox(); let b = g.boundingBox; const s = L / Math.max(b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z); g.scale(s, s, s); g.computeBoundingBox(); b = g.boundingBox; g.translate(-(b.min.x + b.max.x) / 2, -b.min.y, -(b.min.z + b.max.z) / 2); g.computeBoundingBox(); g.computeBoundingSphere();
      A.geo = g; A.mat = new THREE.MeshLambertMaterial({ map: me.material.map || null, color: me.material.map ? 0xffffff : me.material.color, vertexColors: !!g.attributes.color, side: me.material.side }); A.mat.userData.noSnow = true; A.q.splice(0).forEach(f => { try { f(acxMesh(A)); } catch (e) {} }); } catch (e) {} }, undefined, () => { A.p = 0; }); } catch (e) { A.p = 0; } }
function acxMesh(A) { const m = new THREE.Mesh(A.geo, A.mat); m.castShadow = false; m.userData.acx = 1; return m; }
/* un objet au modèle partagé : retiré à la fin sans jeter sa géométrie, qui resservira */
function acxAdd(o) { scene.add(o); (ACT.obx = ACT.obx || []).push(o); return o; }
function acxOff() { if (ACT.obx) ACT.obx.splice(0).forEach(o => scene.remove(o)); }
/* un carrefour devant la voiture, entre dMin et dMax, sinon le plus proche de cette distance */
function acxSpot(c, dMin, dMax) { if (j1Front(c, dMin, dMax)) return { x: G.j1F[0], z: G.j1F[1] }; let b = null, bs = 1e9; for (let i = 1; i < NB; i++) for (let j = 1; j < NB; j++) { const x = rc(i), z = rc(j), d = Math.hypot(x - c.x, z - c.z), e = d < dMin ? dMin - d : d > dMax ? d - dMax : 0; if (e < bs && !isWater(x, z)) { bs = e; b = { x, z }; } } return b; }
