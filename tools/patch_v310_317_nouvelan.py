# V310.317 (lot N1-N2, file d'attente) · base V310.315 (main-315 4294af7), GAME_V inchangé
#   N1 · du 26.12 au 6.1, Noël devient Nouvel An : sapin, cadeaux, réverbères, arches, nœuds des voitures de la concession, guirlandes du garage et marché du port en or et argent,
#        ballons or et argent au pied du sapin, le Père Noël part (missions renne, hotte et traîneau coupées, bonnet du Rex et bonnets de Père Noël des passants retirés)
#        la neige au sol et qui tombe reste jusqu'au 6.1 · du 1er au 25.12 rien ne change · test : ?noel=24 / ?noel=26 (existant) ou ?date=2026-12-26 (existant)
#   N2 · accessoires Nouvel An (créateur + boutique néon, du 26.12 au 6.1, gardés ensuite par qui les porte) : haut-de-forme pailleté, lunettes « 2027 », cotillons (langue de belle-mère, serpentins)
# usage : python3 tools/patch_v310_317_nouvelan.py index.html   (assets/i18n/*.json à côté de index.html, clés ajoutées sans en écraser aucune)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- N1 · la date ----------
rep(r'''if (d.getMonth() === 0 && d.getDate() <= 6) return 31 + d.getDate(); return 0; }''',
    r'''if (d.getMonth() === 0 && d.getDate() <= 6) return 31 + d.getDate(); return 0; }
function nyOn() { const d = xmasDay(); return d >= 26 && d <= 37; } /* V310.317 (N1) : du 26.12 au 6.1, Noël devient Nouvel An · ?noel=26 ou ?date=2026-12-26 pour tester */''')

# ---------- N1 · le sapin : guirlande or et argent, cadeaux or, argent, noir et blanc, ballons ----------
rep("const N = 152, cols = [0xff2d95, 0x3fe0ff, 0xffd36e, 0xffffff], sg",
    "const N = 152, cols = nyOn() ? [0xffd36e, 0xe6ecf4, 0xffb547, 0xffffff] : [0xff2d95, 0x3fe0ff, 0xffd36e, 0xffffff], sg")
rep("  if (D >= 8) { const bg = new THREE.BoxGeometry(1, 1, 1), rb = new THREE.BoxGeometry(1.03, 1.03, 0.16)",
    "  if (nyOn()) { try { nyTree(g); } catch (e) {} } /* V310.317 (N1) */ else if (D >= 8) { const bg = new THREE.BoxGeometry(1, 1, 1), rb = new THREE.BoxGeometry(1.03, 1.03, 0.16)")
rep("function xmasLamps() { XM.lampsDone = true;",
    "/* V310.317 (N1) : Nouvel An au pied du sapin · les 12 cadeaux en or, argent, noir et blanc, ruban doré (2 dessins au lieu de 36, à moins de 220 m) · 3 grappes de ballons or et argent attachées aux cadeaux (2 dessins par grappe, à moins de 110 m et seulement si elle est à l'écran) */\n"
    "function nyTree(g) { const U = THREE.BufferGeometryUtils, dm = new THREE.Object3D(), C = new THREE.Color(), V = (x, y, z) => new THREE.Vector3(x, y, z), A = [], ng = new THREE.Group(); g.add(ng); XM.nyG = ng;\n"
    "  { const pc = [0xe6ecf4, 0x15151b, 0xd9b44a, 0xffffff, 0xaab3bf, 0x1d2340], bx = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), new THREE.MeshLambertMaterial({ color: 0xffffff }), 12), r1 = new THREE.BoxGeometry(1.03, 1.03, 0.16), rbm = new THREE.InstancedMesh(U.mergeBufferGeometries([r1, r1.clone().rotateY(Math.PI / 2)]), new THREE.MeshLambertMaterial({ color: 0xffc94a, emissive: 0x3a2800 }), 12);\n"
    "    for (let k = 0; k < 12; k++) { const a = k / 12 * 6.283 + 0.3, r = 8.6 + (k % 3) * 0.9, sz = 0.9 + (k % 4) * 0.35; dm.position.set(Math.cos(a) * r, sz / 2, Math.sin(a) * r); dm.rotation.set(0, a, 0); dm.scale.setScalar(sz); dm.updateMatrix(); bx.setMatrixAt(k, dm.matrix); rbm.setMatrixAt(k, dm.matrix); bx.setColorAt(k, C.setHex(pc[k % pc.length])); if (k % 4 === 0) A.push(V(Math.cos(a) * r, sz, Math.sin(a) * r)); }\n"
    "    [bx, rbm].forEach(m => { m.instanceMatrix.needsUpdate = true; m.geometry.boundingSphere = new THREE.Sphere(V(0, 1, 0), 11.6); ng.add(m); }); if (bx.instanceColor) bx.instanceColor.needsUpdate = true; }\n"
    "  const sg = new THREE.SphereGeometry(0.72, 18, 12); sg.scale(1, 1.2, 1); const kn = new THREE.ConeGeometry(0.11, 0.2, 8); kn.translate(0, -0.92, 0); const bc = [0xe2a812, 0xc7cfdb, 0xf0c75a, 0xeef2f7, 0xc99412, 0x9ea8b6];\n"
    "  const bgeo = U.mergeBufferGeometries([sg, kn]), bmat = new THREE.MeshPhongMaterial({ color: 0xffffff, emissive: 0x2a2416, shininess: 110, specular: 0xffffff }), lmat = new THREE.LineBasicMaterial({ color: 0xf4f4f4, transparent: true, opacity: 0.75 }), bg = new THREE.Group(); bmat.userData.noSnow = true;\n"
    "  A.forEach((q, c) => { const bm = new THREE.InstancedMesh(bgeo.clone(), bmat, 9), lp = new Float32Array(9 * 6); for (let k = 0; k < 9; k++) { const a = k * 2.39996 + c, rr = 0.45 + (k % 3) * 0.55, b = V(q.x + Math.cos(a) * rr, q.y + 4.4 + (k % 4) * 0.8 + (k > 5 ? 0.6 : 0), q.z + Math.sin(a) * rr); dm.position.copy(b); dm.rotation.set(Math.cos(a) * 0.18, 0, Math.sin(a) * 0.18); dm.scale.setScalar(0.92 + (k % 3) * 0.08); dm.updateMatrix(); bm.setMatrixAt(k, dm.matrix); bm.setColorAt(k, C.setHex(bc[(k + c) % bc.length])); lp.set([b.x, b.y - 1.0, b.z, q.x, q.y, q.z], k * 6); }\n"
    "    bm.instanceMatrix.needsUpdate = true; if (bm.instanceColor) bm.instanceColor.needsUpdate = true; bm.geometry.boundingSphere = new THREE.Sphere(V(q.x, q.y + 5.9, q.z), 3.5); /* une grappe = sa propre sphère, jamais dessinée hors de l'écran */\n"
    "    const lg = new THREE.BufferGeometry(); lg.setAttribute(\"position\", new THREE.BufferAttribute(lp, 3)); lg.computeBoundingSphere(); bg.add(bm); bg.add(new THREE.LineSegments(lg, lmat)); });\n"
    "  ng.add(bg); XM.balG = bg; }\n"
    "function xmasLamps() { XM.lampsDone = true;")
rep("if (XM.star) XM.star.material.opacity = 0.75 + 0.25 * Math.sin(T * 3);",
    "if (XM.star) XM.star.material.opacity = 0.75 + 0.25 * Math.sin(T * 3); if (XM.nyG) { const cp = camera.position, dd = Math.hypot(cp.x - XM.X, cp.z - XM.Z); XM.nyG.visible = !G.inside && dd < Math.min(220, fogCullFar()); XM.balG.visible = dd < 110; if (XM.balG.visible) XM.balG.position.y = Math.sin(T * 1.3) * 0.1; } /* V310.317 (N1) : cadeaux à moins de 220 m, ballons à moins de 110 m (les petits cadeaux de Noël disparaissaient aussi au loin) · les ballons flottent */")

# ---------- N1 · réverbères, arches, concession et garage, marché du port : or et argent ----------
rep("C = [[1, 0.18, 0.3], [0.25, 1, 0.45], [1, 0.82, 0.35]];",
    "C = nyOn() ? [[1, 0.82, 0.35], [0.86, 0.9, 0.98], [1, 0.95, 0.78]] : [[1, 0.18, 0.3], [0.25, 1, 0.45], [1, 0.82, 0.35]]; /* V310.317 (N1) */")
rep("C = [[1, 0.18, 0.58], [0.25, 0.95, 1], [1, 0.82, 0.35]], W = 11.5",
    "C = nyOn() ? [[1, 0.8, 0.32], [0.85, 0.9, 1], [1, 0.96, 0.82]] : [[1, 0.18, 0.58], [0.25, 0.95, 1], [1, 0.82, 0.35]], W = 11.5")
rep("m = new THREE.MeshLambertMaterial({ color: 0xd3122d, emissive: 0x4a0010 }); m.userData.noSnow = true;",
    "m = new THREE.MeshLambertMaterial(nyOn() ? { color: 0xe0b03a, emissive: 0x4a3300 } : { color: 0xd3122d, emissive: 0x4a0010 }); m.userData.noSnow = true; /* V310.317 (N1) : nœuds dorés */")
rep("cols = [0xff2a3a, 0x2fd35a, 0xffc93a, 0xfff4dc];",
    "cols = nyOn() ? [0xffc93a, 0xdfe6ee, 0xffe7a0, 0xfff4dc] : [0xff2a3a, 0x2fd35a, 0xffc93a, 0xfff4dc];")
rep("pal = [0xff3b3b, 0xffd36e, 0x3fe0ff, 0x6dff7a, 0xff4fb0];",
    "pal = nyOn() ? [0xffd36e, 0xe3e9f0, 0xffb547, 0xffffff, 0xc9d1dc] : [0xff3b3b, 0xffd36e, 0x3fe0ff, 0x6dff7a, 0xff4fb0]; /* V310.317 (N1) */")

# ---------- N1 · le Père Noël part le 26 ----------
rep("const d = xmasDay(); if (!(d >= 1 && d <= 31) || ACT.rot % 3 !== 1) return null;",
    "const d = xmasDay(); if (!(d >= 1 && d <= 25) || ACT.rot % 3 !== 1) return null; /* V310.317 (N1) : renne et hotte jusqu'au 25 */")
rep("return d >= 1 && d <= 31 && (hh >= 17 || hh < 6);",
    "return d >= 1 && d <= 25 && (hh >= 17 || hh < 6); /* V310.317 (N1) : traîneau jusqu'au 25 */")
rep('d.key === "trex4" && XM.day >= 1 && !XM.off && d.g.visible',
    'd.key === "trex4" && XM.day >= 1 && !nyOn() && !XM.off && d.g.visible')
rep("w.hat = r() < 0.2 ? 7 : 3;",
    "w.hat = r() < 0.2 ? (nyOn() ? 9 : 7) : 3; /* V310.317 (N1) : haut-de-forme pailleté du 26.12 au 6.1 */")

# ---------- N2 · haut-de-forme pailleté ----------
rep('"Bonnet de Père Noël", "Serre-tête bois de renne"]',
    '"Bonnet de Père Noël", "Serre-tête bois de renne", "Haut-de-forme pailleté"]')
rep("a.position.set(sd * R * 1.06 * 0.77, R * 1.06 * 0.64, 0); band.add(a); }); }\n  return headAcc(h, g); }",
    "a.position.set(sd * R * 1.06 * 0.77, R * 1.06 * 0.64, 0); band.add(a); }); }\n"
    "  else if (t === 9) { /* V310.317 (N2) : haut-de-forme pailleté, noir à paillettes or et argent, ruban doré (3 pièces, comme le bonnet de Père Noël) */\n"
    "    const T = nySeqTex(), sq = new THREE.MeshPhongMaterial({ color: 0xffffff, map: T, emissive: 0xffffff, emissiveMap: T, emissiveIntensity: 0.45, shininess: 120, specular: 0xffffff }), y0 = C.y + R * 0.06, Hc = R * 1.3;\n"
    "    const cr = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.03, R * 0.97, Hc, 30), sq); cr.position.set(C.x, y0 + Hc / 2, C.z); cr.scale.z = 1.1; g.add(cr);\n"
    "    const br = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.5, R * 1.5, 0.012, 36), new THREE.MeshPhongMaterial({ color: 0x0d0d12, shininess: 30, specular: 0x222228 })); br.position.set(C.x, y0, C.z); br.scale.z = 1.08; g.add(br);\n"
    "    const bd = new THREE.Mesh(new THREE.CylinderGeometry(R * 0.988, R * 0.992, R * 0.3, 30, 1, true), new THREE.MeshPhongMaterial({ color: 0xffcf4a, emissive: 0x5a3c00, shininess: 160, specular: 0xffffff })); bd.position.set(C.x, y0 + R * 0.2, C.z); bd.scale.z = 1.105; g.add(bd); [cr, br, bd].forEach(m => { m.material.userData.noSnow = true; }); }\n"
    "  return headAcc(h, g); }\n"
    "function nySeqTex() { if (nySeqTex.t) return nySeqTex.t; const c = document.createElement(\"canvas\"); c.width = c.height = 256; const x = c.getContext(\"2d\"); x.fillStyle = \"#07070b\"; x.fillRect(0, 0, 256, 256); let q = 7; const rn = () => (q = (q * 16807) % 2147483647) / 2147483647, cs = [\"#ffd36e\", \"#e6ebf2\", \"#f0b832\", \"#ffffff\", \"#b9c2cf\"];\n"
    "  for (let k = 0; k < 2600; k++) { x.fillStyle = cs[k % cs.length]; x.globalAlpha = 0.35 + rn() * 0.65; x.beginPath(); x.arc(rn() * 256, rn() * 256, 0.6 + rn() * 0.9, 0, 6.283); x.fill(); } x.globalAlpha = 1; const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(4, 2); return (nySeqTex.t = t); } /* V310.317 (N2) : paillettes, une texture pour tous */")

# ---------- N2 · lunettes « 2027 » ----------
rep("{ c: 0x1a1a1c, l: 0x111114, o: 0.82, r: 0.028, sq: 1 }][style];",
    "{ c: 0x1a1a1c, l: 0x111114, o: 0.82, r: 0.028, sq: 1 }, { c: 0xffcf4a, l: 0x3a2608, o: 0.6, r: 0.027, sq: 0, ny: 1 }][style];")
rep("const br = new THREE.Mesh(new THREE.TorusGeometry(0.008, 0.0018, 4, 10, Math.PI), met); br.position.y = 0.004; gl.add(br); F.c.addScaledVector(F.fwd, 0.03); attachToHead(F, gl); return gl; }",
    "const br = new THREE.Mesh(new THREE.TorusGeometry(0.008, 0.0018, 4, 10, Math.PI), met); br.position.y = 0.004; gl.add(br); if (S.ny) { gl.add(ny2027()); met.userData.noSnow = lens.userData.noSnow = true; } F.c.addScaledVector(F.fwd, 0.03); attachToHead(F, gl); return gl; }\n"
    "/* V310.317 (N2) : « 2027 » en relief doré posé sur les verres, chiffres à 7 segments, une seule pièce */\n"
    "function ny2027() { const U = THREE.BufferGeometryUtils, parts = [], w = 0.016, h = 0.024, t = 0.005, dz = 0.006, S = { 2: \"abged\", 0: \"abcdef\", 7: \"abc\" };\n"
    "  [2, 0, 2, 7].forEach((n, i) => { const x0 = (i - 1.5) * 0.033; for (const s of S[n]) { const hz = \"adg\".includes(s), b = new THREE.BoxGeometry(hz ? w + t : t, hz ? t : h / 2 + t, dz), x = hz ? 0 : \"bc\".includes(s) ? w / 2 : -w / 2, y = s === \"a\" ? h / 2 : s === \"d\" ? -h / 2 : s === \"g\" ? 0 : \"bf\".includes(s) ? h / 4 : -h / 4; b.translate(x0 + x, y, 0); parts.push(b); } });\n"
    "  const m = new THREE.Mesh(U.mergeBufferGeometries(parts), new THREE.MeshPhongMaterial({ color: 0xffd36e, emissive: 0x6a4800, shininess: 160, specular: 0xffffff })); m.position.set(0, 0.026, 0.007); m.material.userData.noSnow = true; return m; }")

# ---------- N2 · cotillons : langue de belle-mère, serpentins ----------
rep("tall: lk.ht != null ? +lk.ht : 1 };",
    "tall: lk.ht != null ? +lk.ht : 1, cotil: +lk.co || 0 };")
rep("try { addScarf(h, o); } catch (e) {}",
    "try { addScarf(h, o); } catch (e) {} try { addCotil(h, o); } catch (e) {}")
rep("function addAccessories(h, o) {",
    "/* V310.317 (N2) : cotillons du Nouvel An · 1 langue de belle-mère dorée rayée argent à la bouche · 2 serpentins or, argent et rose autour des épaules */\n"
    "function nyStripeTex() { if (nyStripeTex.t) return nyStripeTex.t; const c = document.createElement(\"canvas\"); c.width = 64; c.height = 8; const x = c.getContext(\"2d\"); for (let k = 0; k < 4; k++) { x.fillStyle = k % 2 ? \"#dfe4ec\" : \"#ffcf4a\"; x.fillRect(k * 16, 0, 16, 8); } const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(7, 1); return (nyStripeTex.t = t); }\n"
    "function nyHorn() { const V = (x, y, z) => new THREE.Vector3(x, y, z), g = new THREE.Group(), y0 = -0.098, r0 = 0.03, zc = 0.09, pts = [V(0, y0, 0.05), V(0, y0, zc)]; for (let k = 1; k <= 30; k++) { const th = k / 30 * Math.PI * 2.6, r = r0 * (1 - th / (Math.PI * 3.4)); pts.push(V(0, y0 - r0 + r * Math.cos(th), zc + r * Math.sin(th))); }\n"
    "  const co = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 64, 0.007, 6, false), new THREE.MeshPhongMaterial({ color: 0xffffff, map: nyStripeTex(), emissive: 0x2a2410, shininess: 90, specular: 0xffffff })); co.scale.x = 2.1; co.material.userData.noSnow = true; g.add(co);\n"
    "  const mp = new THREE.Mesh(new THREE.CylinderGeometry(0.007, 0.0085, 0.03, 10), new THREE.MeshPhongMaterial({ color: 0xd9dee6, shininess: 140, specular: 0xffffff })); mp.material.userData.noSnow = true; mp.rotation.x = Math.PI / 2; mp.position.set(0, y0, 0.04); g.add(mp); g.userData.coil = co; return g; }\n"
    "function nyStreamers(h, o) { const nk = bonePos(h, /^neck_01$/); if (!nk) return null; const V = (x, y, z) => new THREE.Vector3(x, y, z), g = new THREE.Group(), cs = [0xffcf4a, 0xd9dee6, 0xff6fb5];\n"
    "  cs.forEach((c, i) => { const pts = []; if (i < 2) { for (let k = 0; k < 120; k++) { const a = k / 120 * Math.PI * 2, w = a * 24 + i * Math.PI, rx = 0.118 + i * 0.01, s = Math.sin(a), cz = Math.cos(a); pts.push(V((rx + 0.016 * Math.cos(w)) * s, -0.012 - 0.028 * cz + 0.016 * Math.sin(w), 0.012 + (0.122 + i * 0.01 + 0.016 * Math.cos(w)) * cz)); } }\n"
    "    else { for (let k = 0; k <= 60; k++) { const u = k / 60, w = u * 22; pts.push(V(0.05 + 0.014 * Math.cos(w), -0.04 - 0.2 * u, 0.14 + 0.03 * u + 0.014 * Math.sin(w))); } }\n"
    "    g.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, i < 2), i < 2 ? 360 : 120, 0.004, 4, i < 2), new THREE.MeshPhongMaterial({ color: c, emissive: new THREE.Color(c).multiplyScalar(0.18), shininess: 120, specular: 0xffffff, side: THREE.DoubleSide }))); });\n"
    "  g.traverse(m => { if (m.material) m.material.userData.noSnow = true; }); if (o.player) g.scale.set(1.3, 1.08, 1.5); return boneAcc(h, /^neck_01$/, g, V(nk.x, nk.y - 0.02, nk.z)); }\n"
    "function addCotil(h, o) { const c = +o.cotil || 0; if (c === 1) return headAcc(h, nyHorn()); if (c === 2) return nyStreamers(h, o); return null; }\n"
    "function addAccessories(h, o) {")

# ---------- N2 · créateur : onglet Accessoires (et Visage pour les lunettes) ----------
rep("const XW = xmasDay() > 0, XMS = ", "const XW = xmasDay() > 0, NYW = nyOn(), XMS = ")
rep('row("Lunettes", sel("gl", ["Sans lunettes", "Rondes dorées", "Rondes noires", "Carrées noires", "Solaires"], +L.gl || 0))',
    'row("Lunettes", dd("gl", ["Sans lunettes", "Rondes dorées", "Rondes noires", "Carrées noires", "Solaires"].map(t => ({ t })).concat(NYW || +L.gl === 5 ? [{ t: "Lunettes 2027", xm: 1 }] : []), +L.gl || 0))')
rep('(XW ? `<button type="button" class="avxmb" id="avXmas"><i>🎅</i><span><b>Look de Noël</b>${XMS}</span></button>` : "")',
    '(XW ? (NYW ? `<button type="button" class="avxmb" id="avNy"><i>🥂</i><span><b>Look Nouvel An</b>${XMS}</span></button>` : `<button type="button" class="avxmb" id="avXmas"><i>🎅</i><span><b>Look de Noël</b>${XMS}</span></button>`) : "")')
rep('row("Couvre-chef", dd("hat", ACC.hats.map((t, i) => ({ t, hide: i >= 7 && !XW, xm: i >= 7 })), +L.hat || 0))',
    'row("Couvre-chef", dd("hat", ACC.hats.map((t, i) => ({ t, hide: i >= 7 && !XW || i === 9 && !NYW, xm: i >= 7 })), +L.hat || 0)) + (NYW || +L.co ? row("Cotillons", dd("co", ["Aucun", "Langue de belle-mère", "Serpentins"].map((t, i) => ({ t, xm: i > 0 })), +L.co || 0)) : "")')
rep("bg: v => L.bg = +v, sc: v => L.sc = +v };", "bg: v => L.bg = +v, sc: v => L.sc = +v, co: v => L.co = +v };")
rep('const FOC = { ea: "f", hat: "f",', 'const FOC = { co: "f", ea: "f", hat: "f",')
rep('/* V310.308 (E1) : bonnet de Père Noël + écharpe rouge + haut rouge en un geste */',
    '/* V310.308 (E1) : bonnet de Père Noël + écharpe rouge + haut rouge en un geste */\n'
    '  on("avNy", () => { L.hat = 9; L.gl = 5; L.co = 1; L.tryC = undefined; MIR.foc = "f"; createAvatar._fz = 1; stat("look-nouvel-an"); try { navigator.vibrate && navigator.vibrate(14); } catch (e) {} redo(); }); /* V310.317 (N2) : haut-de-forme pailleté + lunettes 2027 + langue de belle-mère en un geste */')

# ---------- N2 · boutique néon, onglet Perso ----------
rep('''en: ["Candy cane wrap", "Red and white stripes from nose to tail."] },''',
    '''en: ["Candy cane wrap", "Red and white stripes from nose to tail."] },
  { id: "g29", cat: "me", slot: "hat", p: 0, ny: 1, ic: "🎩", c: "#d4af37", fr: ["Haut-de-forme pailleté", "Nouvel An : le chapeau noir à paillettes et son ruban doré, pour finir l'année en beauté."], en: ["Sequin top hat", "New Year: the black sequin hat with its gold band, to end the year in style."] }, /* V310.317 (N2) : du 26.12 au 6.1 */
  { id: "g30", cat: "me", slot: "eyes", p: 0, ny: 1, ic: "👓", c: "#ffd36e", fr: ["Lunettes 2027", "Nouvel An : des lunettes dorées couronnées de 2027 en relief."], en: ["2027 glasses", "New Year: gold glasses crowned with a raised 2027."] },
  { id: "g31", cat: "me", slot: "mouth", p: 0, ny: 1, ic: "🎉", c: "#e6ecf4", fr: ["Cotillons", "Nouvel An : la langue de belle-mère qui se déroule et des serpentins sur les épaules."], en: ["Party favors", "New Year: a party horn that unrolls and streamers on your shoulders."] },''')
rep("(!(g.xmas || g.noel) || xmasDay() || gOwned(g.id)) && (!g.excl || gOwned(g.id)))",
    "(!(g.xmas || g.noel) || xmasDay() || gOwned(g.id)) && (!g.ny || nyOn() || gOwned(g.id)) && (!g.excl || gOwned(g.id)))")
rep('${g.xmas || g.noel ? `<small class="gxm">', '${g.xmas || g.noel || g.ny ? `<small class="gxm">')
rep('(g.xmas ? shT("Le récupérer · gratuit", "Claim it · free")', '(g.xmas || g.ny ? shT("Le récupérer · gratuit", "Claim it · free")')
rep('newKids(h, () => addHat(h, o)).forEach(k => tag(k)); } /* V310.308 */',
    'newKids(h, () => addHat(h, o)).forEach(k => tag(k)); } /* V310.308 */\n'
    '  if (id === "g29") { const lk = (P && P.look) || look, o = Object.assign({}, lookHuman(lk), { hat: 9 }); newKids(h, () => addHat(h, o)).forEach(k => tag(k)); } /* V310.317 (N2) */\n'
    '  if (id === "g30") { const gl = addGlasses(h, 5); if (gl) tag(gl); }\n'
    '  if (id === "g31") { const hn = headAcc(h, nyHorn()); if (hn) { tag(hn); const co = hn.userData.coil; tk.push(t => { const u = (t % 3.2) / 3.2, k = u < 0.14 ? u / 0.14 : u < 0.4 ? 1 : Math.max(0, 1 - (u - 0.4) / 0.2); co.scale.set(2.1, 1 + k * 0.35, 1 + k * 1.6); }); } const st = nyStreamers(h, { player: !!(P && h === meMesh) }); if (st) tag(st); } /* la langue de belle-mère se déroule toutes les 3 s */')

open(p, "w", encoding="utf-8").write(s)

# ---------- i18n : fr → en (en.json), en → de/es/pt/ru · format gardé, aucune clé écrasée ----------
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
ADD = {
  "en": {"Haut-de-forme pailleté": "Sequin top hat", "Lunettes #": "# glasses", "Cotillons": "Party favors", "Langue de belle-mère": "Party horn", "Serpentins": "Streamers", "Look Nouvel An": "New Year look"},
  "de": {"Sequin top hat": "Paillettenzylinder", "# glasses": "#-Brille", "Party favors": "Partyzubehör", "Party horn": "Partytröte", "Streamers": "Luftschlangen", "New Year look": "Silvester-Look",
         "New Year: the black sequin hat with its gold band, to end the year in style.": "Silvester: der schwarze Paillettenhut mit Goldband, für einen stilvollen Jahresabschluss.",
         "New Year: gold glasses crowned with a raised #.": "Silvester: eine goldene Brille mit einer # in Relief obendrauf.",
         "New Year: a party horn that unrolls and streamers on your shoulders.": "Silvester: eine Partytröte, die sich ausrollt, und Luftschlangen auf den Schultern."},
  "es": {"Sequin top hat": "Chistera de lentejuelas", "# glasses": "Gafas #", "Party favors": "Cotillón", "Party horn": "Matasuegras", "Streamers": "Serpentinas", "New Year look": "Look de Nochevieja",
         "New Year: the black sequin hat with its gold band, to end the year in style.": "Nochevieja: la chistera negra de lentejuelas con su cinta dorada, para despedir el año con estilo.",
         "New Year: gold glasses crowned with a raised #.": "Nochevieja: gafas doradas coronadas con un # en relieve.",
         "New Year: a party horn that unrolls and streamers on your shoulders.": "Nochevieja: un matasuegras que se desenrolla y serpentinas sobre los hombros."},
  "pt": {"Sequin top hat": "Cartola de paetês", "# glasses": "Óculos #", "Party favors": "Adereços de festa", "Party horn": "Língua de sogra", "Streamers": "Serpentinas", "New Year look": "Visual de Ano-Novo",
         "New Year: the black sequin hat with its gold band, to end the year in style.": "Ano-Novo: a cartola preta de paetês com faixa dourada, para fechar o ano com estilo.",
         "New Year: gold glasses crowned with a raised #.": "Ano-Novo: óculos dourados coroados com um # em relevo.",
         "New Year: a party horn that unrolls and streamers on your shoulders.": "Ano-Novo: uma língua de sogra que se desenrola e serpentinas nos ombros."},
  "ru": {"Sequin top hat": "Цилиндр с блёстками", "# glasses": "Очки #", "Party favors": "Праздничный набор", "Party horn": "Тёщин язык", "Streamers": "Серпантин", "New Year look": "Новогодний образ",
         "New Year: the black sequin hat with its gold band, to end the year in style.": "Новый год: чёрный цилиндр с блёстками и золотой лентой, чтобы стильно проводить год.",
         "New Year: gold glasses crowned with a raised #.": "Новый год: золотые очки с объёмной надписью #.",
         "New Year: a party horn that unrolls and streamers on your shoulders.": "Новый год: тёщин язык, который разворачивается, и серпантин на плечах."},
}
for lg, kv in ADD.items():
    f = os.path.join(d, lg + ".json"); t = open(f, encoding="utf-8").read(); cur = json.loads(t); multi = "\n" in t.strip()
    new = [(k, v) for k, v in kv.items() if k not in cur]
    if not new: continue
    body = t.rstrip(); assert body.endswith("}")
    if multi:
        add = "".join(",\n " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1].rstrip() + add + "\n}" + t[len(body):]
    else:
        add = "".join("," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1] + add + "}" + t[len(body):]
    chk = json.loads(out); assert all(chk[k] == cur[k] for k in cur) and len(chk) == len(cur) + len(new)
    open(f, "w", encoding="utf-8").write(out)
print("ok")
