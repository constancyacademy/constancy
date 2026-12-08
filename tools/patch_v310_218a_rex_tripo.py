# V310.218a · Visuel b) de l'Expert (8/12 4h55) : le Rex de l'enclos devient le Rex Tripo animé (assets/m_trex4.json = rex.glb, 346 Ko, clips « Walk » marche lourde et « Roar » rugissement)
# · téléchargé avec les dinosaures à l'approche du parc (comme avant), l'ancien Rex (m_trex.json, 1,3 Mo) n'est plus téléchargé (repli : ?rex=v1)
# · ses propres clips remplacent la marche par os du jeu (rexWalk) · il rugit quand le joueur arrive à moins de 60 m (au plus une fois par 20 s), puis reprend sa marche
# · modèles Tripo compressés animés : positions remises en flottants comme en 217a (pièces hybrides posées par lancer de rayons sur la peau)
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('trex3: { len: 13, vc: true }', 'trex3: { len: 13, vc: true }, trex4: { len: 13, anim: "Walk", face: "FACE" } /* V310.218a */')
rep('/_real$|^(trex|trice|stego)$/', '/_real$|^(trex|trex4|trice|stego)$/')
rep('keys = keys.filter(k => NACV1 ? k !== "car_nacre3" : k !== "car_nacre"); /* V310.217a */', 'keys = keys.filter(k => NACV1 ? k !== "car_nacre3" : k !== "car_nacre"); /* V310.217a */ DINOL.keys = DINOL.keys.filter(k => REXV1 ? k !== "trex4" : k !== "trex"); keys = keys.filter(k => REXV1 ? k !== "trex4" : k !== "trex"); /* V310.218a */')
rep('const NACV1 = /[?&]nacre=v1\\b/.test(location.search);', 'const NACV1 = /[?&]nacre=v1\\b/.test(location.search), REXV1 = /[?&]rex=v1\\b/.test(location.search); /* V310.218a */ function rexKey() { return MODELS.trex4 ? "trex4" : MODELS.trex && MODELS.trex.skinned ? "trex" : null; }')
rep('if (REX.d) { if (REX.d.key === "trex" || !(MODELS.trex && MODELS.trex.skinned)) return;', 'if (REX.d) { if (!rexKey() || REX.d.key === rexKey()) return;')
rep('const key = MODELS.trex && MODELS.trex.skinned ? "trex" : MODELS.trex3 ? "trex3" : MODELS.trex ? "trex" : null;', 'const key = rexKey() || (MODELS.trex3 ? "trex3" : MODELS.trex ? "trex" : null);')
rep('if (REX.d && REX.d.key !== "trex" && !REX.swap && MODELS.trex && MODELS.trex.skinned) { REX.swap = 1;', 'if (REX.d && rexKey() && REX.d.key !== rexKey() && REX.swap !== rexKey()) { REX.swap = rexKey();')
rep('const lw = key !== "trex" ? legWalk(mi, 0.42) : null;', 'const T4 = key === "trex4", lw = key !== "trex" && !T4 ? legWalk(mi, 0.42) : null; if (T4) mi.traverse(o => { if (o.isSkinnedMesh) o.frustumCulled = false; }); /* la sphère du maillage ne suit pas la pose : jamais écarté à tort */')
rep('if (key === "trex") rexNeon(mt); else {', 'if (key === "trex" || T4) rexNeon(mt); else {')
rep('if (key === "trex") { /* yeux néon roses', 'if (key === "trex" || T4) { /* yeux néon roses')
rep('let pw = null, yt = null; if (key === "trex") try {', 'let pw = null, yt = null; if (key === "trex" && !T4) try {')
rep('try { rexHybrid(g, mi, bb, sz, !!pw || key === "trex"); }', 'try { rexHybrid(g, mi, bb, sz, !!pw || key === "trex" || T4); }')
# rugissement à l'approche (clip « Roar » ~5 s), la ronde s'arrête pendant le cri
rep('JUNGLE.dinos.forEach(d => { if (d.esc) return; d.g.visible = near; if (!near) return; d.a += d.s * dt;',
    'JUNGLE.dinos.forEach(d => { if (d.esc) return; d.g.visible = near; if (!near) return; if (d.key === "trex4" && d.mi) { const o = G.onFoot ? G.me : G.car, dd = Math.hypot(o.x - d.g.position.x, o.z - d.g.position.z), now = performance.now() / 1000; if (G.mode === "play" && dd < 60 && !(d.roarU > now) && now - (d.roarT || -99) > 20) { d.roarT = now; d.roarU = now + 4.6; playModelAnim(d.mi, "Roar"); try { stat("rex-rugit"); } catch (e) {} } if (d.roarU && now > d.roarU) { d.roarU = 0; playModelAnim(d.mi, "Walk"); } } d.a += (d.key === "trex4" && d.roarU ? 0 : d.s) * dt; /* V310.218a */')
# positions des modèles animés compressés aussi remises en flottants
rep("root.traverse(o => { if (o.isMesh && !o.isSkinnedMesh && o.geometry) try { dqGeo(o.geometry); } catch (e) {} }); /* V310.217a */", "root.traverse(o => { if (o.isMesh && o.geometry) try { dqGeo(o.geometry); } catch (e) {} }); /* V310.217a · V310.218a : animés compris */")
rep('const useBones = skinned && /^w_/.test(key);', 'const useBones = skinned && (/^w_/.test(key) || !!def.bones); /* V310.218a : boîte mesurée sur les os (Rex Tripo : la boîte du maillage ne correspond pas à la pose) */')
face = sys.argv[2] if len(sys.argv) > 2 else "z"
s = s.replace('trex4: { len: 13, anim: "Walk", face: "FACE" }', 'trex4: { len: 13, anim: "Walk", bones: 1 }' if face == "z" else 'trex4: { len: 13, anim: "Walk", bones: 1, face: "%s" }' % face)
open(p, "w", encoding="utf-8").write(s); print("218a OK", face)
