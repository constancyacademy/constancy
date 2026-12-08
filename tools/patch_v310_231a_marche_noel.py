# V310.231a (réserve de l'Expert jeu · « Tu choisis, je code ») : marché de Noël au port, CACHÉ derrière ?marche=1 (rien de visible avant le oui de Thomas et le vote)
# · 10 chalets Tripo (les 2 modèles de la 225, clonés) en allée sur la promenade de la plage est, près de la marina, guirlandes lumineuses entre eux, lueur chaude la nuit · solides · chargés à moins de 300 m · stat marche-noel-vu
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "MKN" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
F = r'''/* V310.231a · marché de Noël au port (caché : ?marche=1) */
const MKN = { on: /[?&]marche=1\b/.test(location.search), p: 0, list: [], glow: [], seen: 0 };
function mknLoad() { MKN.p = 1; if (!THREE.GLTFLoader) return; const L = new THREE.GLTFLoader(), X = HALF + 17, Z0 = bC(5) - 46, N = 10, src = {};
  const slots = []; for (let z = bC(5) - 72; z <= bC(5) + 72 && slots.length < N; z += 10.2) { if (Math.abs(z - bC(5)) < 10) continue; let bl = false; try { bl = !!collide({ x: X, z }, 2.6); } catch (e) {} if (!bl) slots.push(z); } /* jamais sur l'entrée de la marina ni dans un bâtiment */
  const place = () => { if (!src.a || !src.b) return; for (let i = 0; i < slots.length; i++) { const m = (i % 2 ? src.b : src.a).clone(true), z = slots[i], x = X + (i % 2 ? 0.6 : -0.6), g = new THREE.Group(); g.add(m); g.position.set(x, GH(x, z), z); g.rotation.y = -Math.PI / 2; scene.add(g); addProp(x, z, 1.7); MKN.list.push(g);
      const gl = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xffb35a, transparent: true, opacity: 0.8, depthWrite: false, blending: THREE.AdditiveBlending })); gl.scale.set(4, 2.4, 1); gl.position.set(x - 1.2, GH(x, z) + 1.7, z); gl.visible = false; scene.add(gl); MKN.glow.push(gl);
      if (i < slots.length - 1 && slots[i + 1] - z < 11) for (let k = 1; k < 6; k++) { const t = k / 6, b = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: [0xff2d95, 0x3fe0ff, 0xffd36e][k % 3], transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); b.scale.set(0.55, 0.55, 1); b.position.set(x - 1.6, GH(x, z) + 3.5 - Math.sin(t * Math.PI) * 0.7, z + t * 10.2); scene.add(b); MKN.glow.push(b); } }
    try { stat("marche-noel-vu"); } catch (e) {} };
  const prep = (url, key, H) => L.load(url, gltf => { try { const m = gltf.scene; m.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(m), c = bb.getCenter(new THREE.Vector3()), sc = H / (bb.max.y - bb.min.y), w = new THREE.Group(); m.position.set(-c.x, -bb.min.y, -c.z); w.add(m); w.scale.setScalar(sc); w.traverse(o => { if (o.isMesh) { o.castShadow = false; [].concat(o.material).forEach(mt => { if (mt && mt.map && mt.emissive) { mt.emissive = new THREE.Color(0x3a3a44); mt.emissiveMap = mt.map; } }); } }); src[key] = w; place(); } catch (e) {} }, undefined, () => {});
  prep("assets/3d/noel_chalet_choco.glb", "a", 3.3); prep("assets/3d/noel_chalet_epices.glb", "b", 3.3); }
function mknTick() { if (!MKN.on || !P || !G.playT0) return; const o = G.onFoot ? G.me : G.car; if (!o) return; if (!MKN.p) { if (Math.hypot(o.x - (HALF + 17), o.z - bC(5)) < 300) mknLoad(); return; } const h = hourNow(), on = h >= 17 || h < 7; MKN.glow.forEach(g => { if (g.visible !== on) g.visible = on; }); }
setInterval(() => { try { mknTick(); } catch (e) {} }, 500); window.__MKN = () => ({ MKN, HALF, bC, GH }); /* pour tests/marche_noel.js */
'''
rep('function snowPouf(k) {', F + 'function snowPouf(k) {')
open(p, "w", encoding="utf-8").write(s); print("231a ok")
