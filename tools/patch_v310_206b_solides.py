# V310.206b · PLUS RIEN NE SE TRAVERSE (t06, ordre de Thomas du 7/12 10h09, règle a26)
# Les zones construites par buildTemples, buildResort, buildJungle, buildMarsh, buildMountain, buildVenice, buildHollywood, buildWild,
# buildCountryLife, buildJurassicWorld et buildFair posent maintenant leurs solides AU MOMENT où elles se construisent :
#  · chaque morceau posé par addGeo pendant la construction, et chaque objet ajouté à la scène (modèles 3D, temples, instances),
#    est mesuré au PIED (sommets du 1er mètre au-dessus de sa base) : un tronc, un poteau ou un pied fin devient un rond (addProp),
#    un bâtiment, un temple, une volière ou un kiosque devient une boîte orientée (sudBox) · rien sous 1,5 m de haut, rien de suspendu
#    (base à plus de 2,2 m du sol), rien de plus de 90 m (sols, reliefs), jamais sur une route, la piste du parc ou la route du mont
#  · pushSudBoxes s'applique partout hors du carré de la ville (avant : seulement Constancy Sud et l'Archipel)
#  · bruit sourd au choc à pied contre une boîte (même son que l'écorce, plus grave)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:80], s.count(a)); s = s.replace(a, b)
# 1) pushSudBoxes hors de la ville seulement
rep("function pushSudBoxes(o) { if ((o.z < 600 && o.x > -560) || !SUDB.map.size) return false;",
    "function pushSudBoxes(o) { if ((Math.abs(o.x) < HALF + 20 && Math.abs(o.z) < HALF + 20) || !SUDB.map.size) return false; /* V310.206b : partout hors du carré de la ville (parc, temples, mont, campagne…) */")
rep("if (px < pz) lx = Math.sign(lx || 1) * (b[2] + rad); else lz = Math.sign(lz || 1) * (b[3] + rad); o.x = b[0] + lx * c + lz * s; o.z = b[1] - lx * s + lz * c; hit = true; }\n  return hit; }",
    "if (px < pz) lx = Math.sign(lx || 1) * (b[2] + rad); else lz = Math.sign(lz || 1) * (b[3] + rad); o.x = b[0] + lx * c + lz * s; o.z = b[1] - lx * s + lz * c; hit = true; if (b[5]) pushSudBoxes.zone = true; }\n  return hit; }")
# 2) machinerie de capture des solides (après sudBox)
anchor = "function pushSudBoxes(o) {"
sol = r'''/* V310.206b · SOLIDES DES ZONES (t06) */ var SOLC = { st: [], n: 0, by: {}, done: new WeakSet(), cand: [] }; window.__SOLC = SOLC;
function solFoot(geo) { if (geo.userData.solFoot !== undefined) return geo.userData.solFoot; let r = null; try { const P = geo.attributes && geo.attributes.position; if (P && P.count) { let y0 = 1e9, y1 = -1e9; for (let i = 0; i < P.count; i++) { const y = P.getY(i); if (y < y0) y0 = y; if (y > y1) y1 = y; } const yc = y0 + Math.min(1.2, (y1 - y0) * 0.3); let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (let i = 0; i < P.count; i++) if (P.getY(i) <= yc) { const x = P.getX(i), z = P.getZ(i); if (x < a) a = x; if (x > b) b = x; if (z < c) c = z; if (z > d) d = z; } if (b >= a) r = [a, b, c, d, y0, y1]; } } catch (e) {} geo.userData.solFoot = r; return r; }
function solFree(cx, cz, rr) { try { if (roadDist(cx, cz) < rr + 3.5) return false; } catch (e) {} try { if (Math.hypot(cx - MT.x, cz - MT.z) < MT.R * 1.15 && nearMRoad(cx, cz) < rr + 4) return false; } catch (e) {} try { if (nearJT(cx, cz) < rr + 4) return false; } catch (e) {} return true; }
function solReg(cx, cz, w, d, a, h, y0) { const z0 = SOLC.st[SOLC.st.length - 1]; if (!z0 || !(h > 1.5) || !(w > 0.05) || !(d > 0.05) || !isFinite(cx + cz + a)) return; let gy = 0; try { gy = GH(cx, cz); } catch (e) {} const mn = Math.min(w, d), mx = Math.max(w, d), c = { z: z0, x: cx, y: y0, gz: cz, w, d, h, ok: 0 }; SOLC.cand.push(c); if (y0 - gy > 2.2 || mx > 90) return; const rr = Math.hypot(w, d) / 2; if (!solFree(cx, cz, mn < 1.6 ? mn / 2 : rr * 0.5)) { c.ok = -1; return; } c.ok = 1; if (mn < 1.6 && mx < 3.2) addProp(cx, cz, Math.min(0.6, Math.max(0.3, mn / 2))); else { const b = sudBox(cx, cz, w * 0.94, d * 0.94, a); b[5] = 1; } SOLC.n++; SOLC.by[z0] = (SOLC.by[z0] || 0) + 1; }
function solGeo(geo, x, y, z, ry, sx, sy, sz, rx, rz) { if (!SOLC.st.length || Math.abs(rx) > 0.35 || Math.abs(rz) > 0.35) return; const f = solFoot(geo); if (!f) return; const h = (f[5] - f[4]) * Math.abs(sy); if (h <= 1.5) return; const lx = (f[0] + f[1]) / 2 * sx, lz = (f[2] + f[3]) / 2 * sz, c = Math.cos(ry), s = Math.sin(ry); solReg(x + lx * c + lz * s, z - lx * s + lz * c, (f[1] - f[0]) * Math.abs(sx), (f[3] - f[2]) * Math.abs(sz), ry, h, y + f[4] * sy); }
const _solM = new THREE.Matrix4(), _solV = new THREE.Vector3(), _solB = new THREE.Box3(), _solQ = new THREE.Quaternion(), _solE = new THREE.Euler(), _solS = new THREE.Vector3();
function solObj(o) { if (!o || SOLC.done.has(o) || o.isLight || o.isSprite || o.isPoints || o.isLine || o.isCamera) return; SOLC.done.add(o); if (o.userData && (o.userData.mixer || o.userData.noSolid)) return; try { if (CHUNKS.includes(o)) return; } catch (e) {}
  o.updateMatrixWorld(true);
  if (o.isInstancedMesh) { const f = solFoot(o.geometry); if (!f) return; const N = Math.min(o.count, 6000); for (let i = 0; i < N; i++) { o.getMatrixAt(i, _solM); _solM.premultiply(o.matrixWorld); _solM.decompose(_solV, _solQ, _solS); _solE.setFromQuaternion(_solQ, "YXZ"); if (Math.abs(_solE.x) > 0.35 || Math.abs(_solE.z) > 0.35) continue; solGeo(o.geometry, _solV.x, _solV.y, _solV.z, _solE.y, _solS.x, _solS.y, _solS.z, 0, 0); } return; }
  // objet ou groupe : pied mesuré dans le repère de l'objet (tourné de ry autour de sa position)
  _solB.setFromObject(o); if (_solB.isEmpty()) return; const H = _solB.max.y - _solB.min.y, W = Math.max(_solB.max.x - _solB.min.x, _solB.max.z - _solB.min.z); if (H <= 1.5) return;
  if (W > 90) { if (o.children && o.children.length && o.children.length < 400) o.children.forEach(solObj); return; } /* grand groupe (parc, resort) : on descend dans ses enfants */
  _solE.setFromQuaternion(o.getWorldQuaternion(_solQ), "YXZ"); const ry = _solE.y, c = Math.cos(ry), s = Math.sin(ry), px = o.matrixWorld.elements[12], pz = o.matrixWorld.elements[14]; let a = 1e9, b = -1e9, e = 1e9, d = -1e9, yb = _solB.min.y;
  o.traverse(m => { if (!m.isMesh || m.isInstancedMesh) return; const f = solFoot(m.geometry); if (!f) return; for (const [qx, qz] of [[f[0], f[2]], [f[1], f[2]], [f[0], f[3]], [f[1], f[3]]]) { _solV.set(qx, f[4], qz).applyMatrix4(m.matrixWorld); if (_solV.y > yb + 1.6) continue; const dx = _solV.x - px, dz = _solV.z - pz, lx = dx * c - dz * s, lz = dx * s + dz * c; if (lx < a) a = lx; if (lx > b) b = lx; if (lz < e) e = lz; if (lz > d) d = lz; } });
  if (b < a) return; const lx = (a + b) / 2, lz = (e + d) / 2; solReg(px + lx * c + lz * s, pz - lx * s + lz * c, b - a, d - e, ry, H, yb); }
function solWrap(name, fn) { return function () { const before = new Set(scene.children); SOLC.st.push(name); const end = () => { try { for (const o of scene.children) if (!before.has(o)) solObj(o); } catch (e) { console.warn("solides", name, e); } const i = SOLC.st.lastIndexOf(name); if (i >= 0) SOLC.st.splice(i, 1); }; let r; try { r = fn.apply(this, arguments); } catch (e) { end(); throw e; } if (r && typeof r.then === "function") return r.then(v => { end(); return v; }, e => { end(); throw e; }); end(); return r; }; }
'''
rep(anchor, sol + anchor)
# 3) addGeo : mesure pendant une construction de zone
rep("function addGeo(mat, geo, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) { if (GDEF.on) {",
    "function addGeo(mat, geo, x, y, z, ry = 0, sx = 1, sy = 1, sz = 1, rx = 0, rz = 0) { if (SOLC && SOLC.st.length) { try { solGeo(geo, x, y, z, ry, sx, sy, sz, rx, rz); } catch (e) {} } if (GDEF.on) {")
# 4) enveloppe des constructeurs de zones (juste avant le 1er appel de la boucle de jeu : on enveloppe à la définition de SOLC)
wrap = '/* V310.206b : chaque zone pose ses solides en se construisant */ for (const [k, f] of [["temples", () => buildTemples, v => buildTemples = v], ["resort", () => buildResort, v => buildResort = v], ["parc", () => buildJungle, v => buildJungle = v], ["marais", () => buildMarsh, v => buildMarsh = v], ["mont", () => buildMountain, v => buildMountain = v], ["venise", () => buildVenice, v => buildVenice = v], ["lettres", () => buildHollywood, v => buildHollywood = v], ["sauvage", () => buildWild, v => buildWild = v], ["campagne-vie", () => buildCountryLife, v => buildCountryLife = v], ["jw", () => buildJurassicWorld, v => buildJurassicWorld = v], ["foire", () => buildFair, v => buildFair = v]].map(([k, g, s]) => [k, [g, s]])) { try { const fn = f[0](); if (typeof fn === "function") f[1](solWrap(k, fn)); } catch (e) { console.warn("solides", k, e); } }\n'
rep(sol + anchor, sol + wrap + anchor)
# 5) bruit sourd au choc à pied contre une boîte des zones
rep("collideProps.metal = false; collideProps.wood = false; {", "collideProps.metal = false; collideProps.wood = false; pushSudBoxes.zone = false; {")
rep("else if (collideProps.wood && Math.abs(speed) > 1.2) barkHit(Math.abs(speed) / 14);", "else if (collideProps.wood && Math.abs(speed) > 1.2) barkHit(Math.abs(speed) / 14); else if (pushSudBoxes.zone && Math.abs(speed) > 1.2) barkHit(Math.abs(speed) / 20);")
open(p, "w", encoding="utf-8").write(s); print("206b OK")
