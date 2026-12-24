#!/usr/bin/env python3
"""V310.324 · Ordre de peinture (carte graphique, 24.12.2026)
Mesuré au cloud, dessin par dessin, en ville : le ciel (10 % du coût des pixels), la mer (6 %) et les grandes dalles du sol (11 %) étaient peints en plein écran AVANT la ville qui les recouvre. Ils passent maintenant après elle : seuls les pixels encore vides sont calculés. Même image.
À profondeur égale, ce qui est posé sur la dalle garde sa place (LessDepth, comme quand la dalle était peinte en premier).
Le ciel est posé à la profondeur la plus lointaine : il ne cache jamais une montagne.
Témoin : ?ordre=0. Usage : python3 tools/patch_v310_324_ordre.py index.html"""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const ORDP = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:100])
    s = s.replace(a, b)

rep("const SKYP = {}; let renderer = null,", "const ORDP = !/[?&]ordre=0(&|$)/.test(location.search); /* V310.324 : dalles du sol, mer puis ciel peints après la ville (renderOrder 2, 3, 5 et 9) */\nconst SKYP = {}; let renderer = null,")
rep("sky.renderOrder = -1; scene.add(sky);", 'sky.renderOrder = -1; if (ORDP) { sky.renderOrder = 9; skyMat.vertexShader = skyMat.vertexShader.replace("viewMatrix*w; }", "viewMatrix*w; gl_Position.z = gl_Position.w; }"); } scene.add(sky);')
rep("sea.rotation.x = -Math.PI / 2; sea.position.y = -0.6; scene.add(sea);", "sea.rotation.x = -Math.PI / 2; sea.position.y = -0.6; if (ORDP) { sea.renderOrder = 5; sea.material.depthFunc = THREE.LessDepth; } scene.add(sea);")
rep("sand.position.y = -0.05; scene.add(sand);", "sand.position.y = -0.05; if (ORDP) { sand.renderOrder = 3; sand.material.depthFunc = THREE.LessDepth; } scene.add(sand);")
rep("pl.position.set(0, 0, (z0 + z1) / 2); scene.add(pl); });\n\n  // matériaux", "pl.position.set(0, 0, (z0 + z1) / 2); if (ORDP) { pl.renderOrder = 2; pl.onBeforeRender = () => { asphaltM.depthFunc = THREE.LessDepth; }; pl.onAfterRender = () => { asphaltM.depthFunc = THREE.LessEqualDepth; }; } scene.add(pl); });\n\n  // matériaux")
open(f, "w", encoding="utf-8").write(s)
print("posé")
