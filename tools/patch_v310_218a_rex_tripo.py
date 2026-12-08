# V310.218a · Visuel b) de l'Expert (8/12 4h55) : le Rex de l'enclos devient le Rex Tripo animé (assets/3d/rex.glb, 346 Ko, clips Tripo renommés au chargement : marche lourde « Walk », rugissement « Roar »)
# · chargé seulement quand la caméra passe à moins de 400 m de l'enclos (le Rex de secours trex3 reste en place jusque-là) · l'ancien Rex (m_trex.json, 1,3 Mo) n'est plus téléchargé (repli : ?rex=v1)
# · boîte mesurée sur les os (la boîte du maillage de ce modèle animé ne correspond pas à sa pose) · chargé comme les clients 3D de 208 (scène Tripo telle quelle, échelle par sa boîte) : le passage par prepModel cassait la peau de ce modèle (sommets envoyés à des centaines de km)
# · ses propres clips remplacent la marche par os du jeu (rexWalk) · il rugit quand le joueur arrive à moins de 60 m (au plus une fois par 20 s), puis reprend sa marche · stat rex-rugit
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('keys = keys.filter(k => NACV1 ? k !== "car_nacre3" : k !== "car_nacre"); /* V310.217a */', 'keys = keys.filter(k => NACV1 ? k !== "car_nacre3" : k !== "car_nacre"); /* V310.217a */ if (!REXV1) { DINOL.keys = DINOL.keys.filter(k => k !== "trex"); keys = keys.filter(k => k !== "trex"); } /* V310.218a */')
rep('const NACV1 = /[?&]nacre=v1\\b/.test(location.search);', '''const NACV1 = /[?&]nacre=v1\\b/.test(location.search), REXV1 = /[?&]rex=v1\\b/.test(location.search); /* V310.218a */ function rexKey() { return MODELS.trex4 ? "trex4" : MODELS.trex && MODELS.trex.skinned ? "trex" : null; }
const REX4 = { p: null }; function rex4Load() { if (REX4.p || REXV1 || !THREE.GLTFLoader || !THREE.SkeletonUtils) return; REX4.p = 1; try { new THREE.GLTFLoader().load("assets/3d/rex.glb", g => { try { const sc = g.scene; sc.updateMatrixWorld(true); const an = (g.animations || []).map(a => { a.name = /jaw|roar|stand/i.test(a.name) ? "Roar" : "Walk"; return a; }); if (!an.length) return;
  sc.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.castShadow = false; } }); const bb = new THREE.Box3(), wp = new THREE.Vector3(); sc.traverse(o => { if (o.isBone) bb.expandByPoint(o.getWorldPosition(wp)); }); if (bb.isEmpty()) bb.setFromObject(sc); const sz = bb.getSize(new THREE.Vector3()), longX = sz.x > sz.z, k = 13 / Math.max(sz.x, sz.z), c = bb.getCenter(new THREE.Vector3());
  const inner = new THREE.Group(); inner.add(sc); sc.position.set(-c.x, -bb.min.y, -c.z); inner.rotation.y = REX4FACE; const wrap = new THREE.Group(); wrap.add(inner); wrap.scale.setScalar(k);
  MODEL_DEFS.trex4 = { len: 13, anim: "Walk" }; MODELS.trex4 = { proto: wrap, skinned: true, anims: an, size: new THREE.Vector3(longX ? sz.z * k : sz.x * k, sz.y * k, 13) }; try { stat("rex-tripo-charge"); } catch (e) {} } catch (e) { console.warn("rex4", e); } }, undefined, () => {}); } catch (e) {} }''')
rep('if (REX.d) { if (REX.d.key === "trex" || !(MODELS.trex && MODELS.trex.skinned)) return;', 'if (REX.d) { if (!rexKey() || REX.d.key === rexKey()) return;')
rep('const key = MODELS.trex && MODELS.trex.skinned ? "trex" : MODELS.trex3 ? "trex3" : MODELS.trex ? "trex" : null;', 'const key = rexKey() || (MODELS.trex3 ? "trex3" : MODELS.trex ? "trex" : null);')
rep('if (REX.d && REX.d.key !== "trex" && !REX.swap && MODELS.trex && MODELS.trex.skinned) { REX.swap = 1;', 'if (!REX4.p && camera && Math.hypot(camera.position.x - REX.c[0], camera.position.z - REX.c[1]) < 400) rex4Load(); /* V310.218a */ if (REX.d && rexKey() && REX.d.key !== rexKey() && REX.swap !== rexKey()) { REX.swap = rexKey();')
rep('const lw = key !== "trex" ? legWalk(mi, 0.42) : null;', 'const T4 = key === "trex4", lw = key !== "trex" && !T4 ? legWalk(mi, 0.42) : null;')
rep('if (key === "trex") rexNeon(mt); else {', 'if (key === "trex" || T4) rexNeon(mt); else {')
rep('if (key === "trex") { /* yeux néon roses', 'if (key === "trex" || T4) { /* yeux néon roses')
rep('let pw = null, yt = null; if (key === "trex") try {', 'let pw = null, yt = null; if (key === "trex" && !T4) try {')
rep('try { rexHybrid(g, mi, bb, sz, !!pw || key === "trex"); }', 'try { if (!T4) rexHybrid(g, mi, bb, sz, !!pw || key === "trex"); }')
rep('JUNGLE.dinos.forEach(d => { if (d.esc) return; d.g.visible = near; if (!near) return; d.a += d.s * dt;',
    'JUNGLE.dinos.forEach(d => { if (d.esc) return; d.g.visible = near; if (!near) return; if (d.key === "trex4" && d.mi) { const o = G.onFoot ? G.me : G.car, dd = Math.hypot(o.x - d.g.position.x, o.z - d.g.position.z), now = performance.now() / 1000; if (G.mode === "play" && dd < 60 && !(d.roarU > now) && now - (d.roarT || -99) > 20) { d.roarT = now; d.roarU = now + 4.6; playModelAnim(d.mi, "Roar"); try { stat("rex-rugit"); } catch (e) {} } if (d.roarU && now > d.roarU) { d.roarU = 0; playModelAnim(d.mi, "Walk"); } } d.a += (d.key === "trex4" && d.roarU ? 0 : d.s) * dt; /* V310.218a */')
face = sys.argv[2] if len(sys.argv) > 2 else "0"
s = s.replace("inner.rotation.y = REX4FACE;", "inner.rotation.y = %s;" % {"0": "0", "x": "-Math.PI / 2", "-x": "Math.PI / 2", "-z": "Math.PI"}[face])
open(p, "w", encoding="utf-8").write(s); print("218a OK", face)
