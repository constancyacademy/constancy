# V310.323 · • Producteur · Intérieurs en vrai relief derrière les vitres plates (demande de Thomas du 23.12.2026 à 17h36)
#   Maisons de ville, résidence, quartier des Lilas, villas de l'archipel, périphérie, commerces du stade, hôpital : une vraie pièce meublée derrière chaque vitre.
#   0 dessin, 0 triangle, 0 fichier en plus. Ne touche ni à winMats, ni à glassMats, ni à DM.shopRow, ni à interiorMap (• Graphiste). Coupure : ?relief=0
# usage : python3 tools/patch_producteur_relief.py index.html   · source : tools/relief/relief.js · relancé, il remet seulement la source à jour
import sys, os, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "relief", "relief.js"), encoding="utf-8").read().strip()
if "/* <relief>" in s:
    a = s.index("/* <relief>"); b = s.index("/* </relief> */") + len("/* </relief> */"); s = s[:a] + src + s[b:]; open(p, "w", encoding="utf-8").write(s); print("relief : source à jour"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:120]); s = s.replace(a, b)
rep("const IMAP_T = { value: 0 };", src + "\nconst IMAP_T = { value: 0 };")
# horloge et nuit
rep("for (const k in INT_M) INT_M[k].uniforms.nk.value = nightK;", "for (const k in INT_M) INT_M[k].uniforms.nk.value = nightK; RLF.u.uRn.value = nightK;")
rep("try { lr1Tick(); } catch (e) {}", "RLF.u.uRt.value = performance.now() / 1000; try { lr1Tick(); } catch (e) {}")
# maisons de ville
rep("new THREE.MeshLambertMaterial({ color: 0x26303a })]; } return DM.hw; }", "new THREE.MeshLambertMaterial({ color: 0x26303a })]; if (RLF.on) { DM.hw[2] = DM.hw[0]; DM.hw.forEach(m => rlfMat(m)); } /* aucune matière en plus, donc aucun dessin en plus */ } return DM.hw; }")
rep("const g2 = geo.clone(); g2.translate(0, y, 0); addGeo(mat, g2,", "const g2 = rlfUv(new THREE.BoxGeometry(1.3, 1.25, 0.12)); g2.translate(0, y, 0); addGeo(mat, g2,", 2)
rep("DM.glassShop = new THREE.MeshPhongMaterial({ color: 0x1d2c3c, shininess: 90, specular: 0x88aacc, emissive: 0x0b1420 });", "DM.glassShop = rlfMat(new THREE.MeshPhongMaterial({ color: 0x1d2c3c, shininess: 90, specular: 0x88aacc, emissive: 0x0b1420 }));")
rep("addGeo(DM.glassShop, new THREE.BoxGeometry(w * 0.5, 1.6, 0.1),", "addGeo(DM.glassShop, rlfUv(new THREE.BoxGeometry(w * 0.5 + (RLF.on ? 1.36 : 0), 1.6, 0.1)),")
rep("hx, base + 1.6, hz + Math.sign(oz) * (d / 2 + 0.03));", "hx, base + 1.6, hz + Math.sign(oz) * (d / 2 + (RLF.on ? 0.07 : 0.03))); /* la baie couvre les deux petites fenêtres qu'elle coupait en deux */")
# résidence, Lilas, villas : modèles à couleurs peintes
for f in ("function dhHouse(v) {", "function luxVilla(v) {", "function villaLite(v) {"):
    i = s.index(f); a = 'if (g.attributes.uv) g.deleteAttribute("uv"); parts.push(g); }'; j = s.index(a, i); assert j - i < 900, f; s = s[:j] + "rlfPad(g); parts.push(g); }" + s[j + len(a):]
rep("C(box(1.0, 1.3, 0.14), WIN, x, y, z, ry);", "C(rlfUv(box(1.0, 1.3, 0.14)), WIN, x, y, z, ry);")
rep("B = (w, h, d, col, x, y, z) => C(new THREE.BoxGeometry(w, h, d), col, x, y + h / 2, z);\n  const WH", "B = (w, h, d, col, x, y, z) => C(col === GL && h !== 1.1 ? rlfUv(new THREE.BoxGeometry(w, h, d)) : new THREE.BoxGeometry(w, h, d), col, x, y + h / 2, z);\n  const WH")
rep("C(new THREE.BoxGeometry(W - 2, 1.3, 0.1), 0x2c3a4a,", "C(rlfUv(new THREE.BoxGeometry(W - 2, 1.3, 0.1)), 0x2c3a4a,"); rep("C(new THREE.BoxGeometry(W - 4, 1.3, 0.1), 0x2c3a4a,", "C(rlfUv(new THREE.BoxGeometry(W - 4, 1.3, 0.1)), 0x2c3a4a,")
rep("if (!RES || !RDX.ready) return; const mat = new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }),", "if (!RES || !RDX.ready) return; const mat = rlfMat(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })),")
rep("  farFog(hm, 0.4);\n", "  farFog(hm, 0.4); rlfMat(hm);\n")
rep("const g = H[v].clone(), C = g.attributes.color;", "const g = rlfShift(H[v].clone(), i), C = g.attributes.color;")
rep("const g = THREE.BufferGeometryUtils.mergeBufferGeometries(parts); const mesh = new THREE.Mesh(g, new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide }));", "if (RLF.on) parts.forEach(rlfPad); const g = THREE.BufferGeometryUtils.mergeBufferGeometries(parts); const mesh = new THREE.Mesh(g, rlfMat(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide })));")
rep("LILAS.win.visible = d < 900 && nightK > 0.35;", "LILAS.win.visible = d < 900 && nightK > 0.35 && (!RLF.on || d > RLF.u.uRf.value + 130); /* de près, la vraie pièce éclairée remplace le carré jaune */")
# périphérie
rep('win: new THREE.MeshPhongMaterial({ map: T("window", "#2c3c48", 1, 1), specular: 0x9fb6c6, shininess: 80 })', 'win: RLF.on ? rlfMat(new THREE.MeshPhongMaterial({ color: 0x2c3c48, specular: 0x9fb6c6, shininess: 80 })) : new THREE.MeshPhongMaterial({ map: T("window", "#2c3c48", 1, 1), specular: 0x9fb6c6, shininess: 80 })')
s, n = re.subn(r"periPut\(c, M\.win, (BX\([^()]*\)),", r"periPut(c, M.win, rlfUv(\1),", s); assert n == 4, n
# commerces du stade
rep("winM = new THREE.MeshPhongMaterial({ color: 0xbfe6ff, shininess: 150, emissive: 0x2a3440 });", "winM = rlfMat(new THREE.MeshPhongMaterial({ color: 0xbfe6ff, shininess: 150, emissive: 0x2a3440 }));")
rep("new THREE.Mesh(new THREE.BoxGeometry(w - 2, 2.4, 0.2), winM);", "new THREE.Mesh(rlfUv(new THREE.BoxGeometry(w - 2, 2.4, 0.2)), winM);")
# hôpital
rep("m.emissiveMap.needsUpdate = true; return m; };\n  addGeo(wm(hx0 - x0, H)", 'm.emissiveMap.needsUpdate = true; return rlfMat(m, "hosp"); };\n  addGeo(wm(hx0 - x0, H)')
open(p, "w", encoding="utf-8").write(s); print("relief : posé")
