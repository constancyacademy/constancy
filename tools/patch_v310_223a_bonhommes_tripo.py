# V310.223a (tâche 5 de l'Expert jeu · Tripo t08) : 3 bonshommes de neige Tripo autour du sapin de Noël
# chargés quand le joueur passe à moins de 250 m du sapin · solides (addProp) · « pouf » de neige au choc · repli ?bonhomme=0
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "SNW_DEF" not in s
A = 'function updateXmas(dt) {'
assert s.count(A) == 1
JS = r'''/* V310.223a (tâche 5 de l'Expert jeu · Tripo t08) : 3 bonshommes de neige Tripo (haut-de-forme, bonnet rose, cache-oreilles dorés) autour du sapin · < 300 Ko et < 14 000 triangles à eux trois · chargés à moins de 250 m · solides, « pouf » de neige au choc · ?bonhomme=0 pour les retirer */
const SNW = { p: 0, list: [], off: /[?&]bonhomme=0\b/.test(location.search), last: 0, hit: 0, lx: null, lz: null };
window.__SNW = () => ({ SNW, XM, GH }); /* pour tests/bonhommes.js */
const SNW_DEF = [["noel_bonhomme_haut", 0.55, 1.9], ["noel_bonhomme_bonnet", 2.65, 1.75], ["noel_bonhomme_oreilles", 4.6, 1.7]];
function snowLoad() { SNW.p = 1; if (!THREE.GLTFLoader) return; const L = new THREE.GLTFLoader();
  SNW_DEF.forEach(([k, a, h]) => { L.load("assets/3d/" + k + ".glb", gl => { try { const m = gl.scene; m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), hh = bb.max.y - bb.min.y; if (!(hh > 0.01)) return; const sc = h / hh, c = bb.getCenter(new THREE.Vector3());
      const g = new THREE.Group(); g.name = k; m.position.set(-c.x, -bb.min.y, -c.z); g.add(m); g.scale.setScalar(sc); let x = 0, z = 0; for (const da of [0, 0.15, -0.15, 0.3, -0.3, 0.45, -0.45, 0.6, -0.6, 0.8, -0.8]) { x = XM.X + Math.cos(a + da) * 13; z = XM.Z + Math.sin(a + da) * 13; if (!snowFree || snowFree(x, z)) break; } g.position.set(x, GH(x, z), z); g.rotation.y = Math.atan2(x - XM.X, z - XM.Z);
      m.traverse(o => { if (o.isMesh) { o.castShadow = false; o.receiveShadow = false; [].concat(o.material).forEach(mt => { if (mt && mt.map && mt.emissive) { mt.emissive = new THREE.Color(0x3a3a44); mt.emissiveMap = mt.map; mt.needsUpdate = true; } }); } }); /* la neige reste blanche sous les néons */ scene.add(g); const r = clamp(0.42 * Math.max(bb.max.x - bb.min.x, bb.max.z - bb.min.z) * sc, 0.6, 0.95); addProp(x, z, r); SNW.list.push({ g, x, z, r });
      try { const M = new THREE.Matrix4(), V = new THREE.Vector3(), Z = new THREE.Matrix4().makeScale(0, 0, 0); scene.traverse(o => { if (!o.isInstancedMesh || o.parent === XM.g) return; let ch = false; o.updateMatrixWorld(); for (let i = 0; i < o.count; i++) { o.getMatrixAt(i, M); V.setFromMatrixPosition(M).applyMatrix4(o.matrixWorld); if (Math.abs(V.x - x) < 2.2 && Math.abs(V.z - z) < 2.2) { o.setMatrixAt(i, Z); ch = true; } } if (ch) o.instanceMatrix.needsUpdate = true; }); } catch (e) {}
      if (SNW.list.length === 1) stat("bonhommes-3d"); } catch (e) {} }, undefined, () => {}); }); }
function snowFree(x, z) { /* pas collé à un palmier, un banc ou un réverbère */ try { const gx = Math.floor(x / 16), gz = Math.floor(z / 16); for (let a = gx - 1; a <= gx + 1; a++) for (let b = gz - 1; b <= gz + 1; b++) { const l = PROPC.get(a + "," + b); if (!l) continue; for (const e of l) if (Math.hypot(e[0] - x, e[1] - z) < e[2] + 2.2) return false; } } catch (e) {} return true; }
function snowPouf(k) { const c = SND.ctx; if (!c || !SND.on) return; const t = c.currentTime, s = c.createBufferSource(); s.buffer = SND.snowB || (SND.snowB = noiseBuf(0.38, q => Math.exp(-q * 7) * (1 - Math.exp(-q * 60))));
  const lp = c.createBiquadFilter(); lp.type = "lowpass"; lp.frequency.value = 650; const g = c.createGain(); g.gain.value = 0.55 * clamp(k, 0.3, 1); s.connect(lp); lp.connect(g); g.connect(c.destination); s.start(t); }
function snowTick(dt) { if (SNW.off) return; const o = G.onFoot ? G.me : G.car; if (!o) return; const dp = Math.hypot(o.x - XM.X, o.z - XM.Z);
  if (!SNW.p) { if (dp < 250) snowLoad(); return; } const spd = SNW.lx == null || !(dt > 0) ? 0 : Math.hypot(o.x - SNW.lx, o.z - SNW.lz) / dt; SNW.lx = o.x; SNW.lz = o.z; if (dp > 30) return;
  const now = performance.now(), rad = G.onFoot ? 0.7 : 2.6; for (const q of SNW.list) { if (Math.hypot(o.x - q.x, o.z - q.z) < q.r + rad + 0.3 && spd > 1 && now - SNW.last > 1200) { SNW.last = now; try { snowPouf(spd / 12); } catch (e) {} if (!SNW.hit) { SNW.hit = 1; stat("bonhomme-choc"); } } } }
'''
s = s.replace(A, JS + A, 1)
B = 'console.warn("noel", e); return; } } const T = performance.now() / 1000;'
assert s.count(B) == 1
s = s.replace(B, B + ' try { snowTick(dt); } catch (e) {} /* V310.223a */', 1)
import re
s, n = re.subn(r'GAME_V = "310\.222"', 'GAME_V = "310.223"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s)
print("223a ok")
