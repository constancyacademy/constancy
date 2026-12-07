#!/usr/bin/env python3
"""V310.208b · t05 : LE CLIENT QUI FAIT SIGNE (file de l'Expert jeu du 7/12 19h07, tâche 5)
À chaque livraison, un vrai client 3D (Tripo, 4 modèles riggés : client1 à client4) attend à côté de la balise et fait signe au joueur
(animation « greet_01 »), tourné vers lui. Règle anti-plantage en 7 points :
1. Chargé APRÈS l'entrée en jeu (12 s de jeu, jamais pendant le message, la carte du look ni une cinématique), un modèle à la fois · visible à moins de 250 m.
2. 205 à 286 Ko chacun, moins de 8 000 triangles, une seule matière, compressés (meshopt + quantization) : clone par SkeletonUtils, jamais addModelGeo.
3. Décodage par le chargeur, un fichier toutes les 1,5 s au plus.
4. Animation arrêtée au-delà de 80 m et hors champ. Pieds posés au sol (bas du modèle sur GH).
5. Repli sûr : fichier manquant ou cassé → la balise seule, comme avant, sans erreur.
6. 0 octet de plus avant gameplayStart (Poki compris).
7. Personnages originaux, aucune marque.
Stat : client-signe-vu (une fois). Usage : python3 tools/patch_v310_208b_client_signe.py index.html
"""
import sys, pathlib
p = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
s = p.read_text(encoding="utf-8")
def rep(old, new, n=1):
    global s
    c = s.count(old); assert c == n, (c, old[:80]); s = s.replace(old, new)

CODE = r'''
/* V310.208b · t05 : LE CLIENT QUI FAIT SIGNE · un vrai client 3D (Tripo) attend à côté de la balise de livraison et salue le joueur */
const CLW = { p: null, src: [], obj: null, mix: null, key: "", t: 0, n: 0, seen: false };
function clwLoad() { if (CLW.p || !THREE.GLTFLoader || !THREE.SkeletonUtils) return; const L = new THREE.GLTFLoader(), ks = ["client1", "client2", "client3", "client4"]; let i = 0;
  CLW.p = new Promise(done => { const next = () => { if (i >= ks.length) { done(); return; } const k = ks[i++];
      try { L.load(`assets/3d/${k}.glb`, g => { try { const sc = g.scene; sc.updateMatrixWorld(true); const bb = new THREE.Box3().setFromObject(sc), h = bb.max.y - bb.min.y; const clip = (g.animations || []).find(a => /greet/i.test(a.name)) || (g.animations || [])[0];
            if (h > 0.01 && clip) { sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); CLW.src.push({ sc, clip, s: 1.75 / h, y0: bb.min.y }); } } catch (e) {} setTimeout(next, 1500); }, undefined, () => setTimeout(next, 1500)); } catch (e) { setTimeout(next, 1500); } };
    next(); }); }
function clwDrop() { if (CLW.obj) { try { scene.remove(CLW.obj); } catch (e) {} } CLW.obj = null; CLW.mix = null; CLW.key = ""; }
function clwTick(dt) { try {
  if (G.mode === "play" && !CLW.t) CLW.t = performance.now(); /* 12 s de vraie horloge après l'entrée en jeu */
  if (!CLW.p && CLW.t && performance.now() - CLW.t > 12000 && !CINE.on && G.mode === "play" && !G.msgOn && !document.getElementById("lookCard") && !document.querySelector(".chestc")) clwLoad();
  const M = G.mission, on = !!(M && M.type === "livraison" && destBeacon && destBeacon.visible && CLW.src.length && G.mode === "play");
  if (!on) { if (CLW.obj) clwDrop(); return; }
  const key = M.dx + "," + M.dz; if (key !== CLW.key) { clwDrop(); CLW.key = key; const S = CLW.src[(CLW.n++) % CLW.src.length];
    let px = M.dx + 3.2, pz = M.dz; for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, x = M.dx + Math.cos(a) * 3.2, z = M.dz + Math.sin(a) * 3.2; let bl = false; try { bl = !!collide({ x, z }, 0.45); } catch (e) {} if (!bl) { px = x; pz = z; break; } }
    const o = THREE.SkeletonUtils.clone(S.sc), w = new THREE.Group(); o.scale.setScalar(S.s); o.position.y = -S.y0 * S.s; w.add(o); w.position.set(px, Math.max(0, GH(px, pz)), pz); w.userData.clw = 1; scene.add(w);
    const mx = new THREE.AnimationMixer(o); const ac = mx.clipAction(S.clip); ac.setLoop(THREE.LoopRepeat); ac.play(); mx.update(Math.random() * 1.5); CLW.obj = w; CLW.mix = mx; }
  const w = CLW.obj; if (!w) return; const c = G.onFoot ? G.me : G.car, d = Math.hypot(c.x - w.position.x, c.z - w.position.z);
  w.visible = d < 250; if (!w.visible) return;
  const want = Math.atan2(c.x - w.position.x, c.z - w.position.z); let dh = want - w.rotation.y; while (dh > Math.PI) dh -= 2 * Math.PI; while (dh < -Math.PI) dh += 2 * Math.PI; w.rotation.y += dh * Math.min(1, dt * 3);
  if (d < 80 && CLW.mix) { CLW.mix.update(dt); if (!CLW.seen && d < 60) { CLW.seen = true; stat("client-signe-vu"); } }
} catch (e) { if (!CLW.err) { CLW.err = 1; console.warn("client", e); } clwDrop(); CLW.src = []; } }
'''
rep('function beaconFx(b, dt) {', CODE.lstrip('\n') + 'function beaconFx(b, dt) {')
rep('beaconFx(destBeacon, dt); if (BEACON_TX)', 'beaconFx(destBeacon, dt); clwTick(dt); /* V310.208b */ if (BEACON_TX)')
p.write_text(s, encoding="utf-8")
print("OK V310.208b")
