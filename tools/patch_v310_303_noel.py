# V310.303 : lot B Noël (1re partie) · B5 le Rex en bonnet de Père Noël · B1 le bouton clim : le bras appuie, la clim souffle et le givre part du bas vers le haut
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# B5 · bonnet du Rex : suit la tête (entre les yeux et l'os de la tête), tout décembre
rep('if (!REX.d) return; const d = REX.d, b = 0.75 + 0.25 * Math.sin(T * 2.2);',
    'try { rexHatTick(nk); } catch (e) {} if (!REX.d) return; const d = REX.d, b = 0.75 + 0.25 * Math.sin(T * 2.2);')
rep('function updateRex(T, nk) {',
    '/* V310.303 (Thomas, idées de Noël n° 20 : « le Rex en bonnet de Père Noël ») : bonnet rouge à bord blanc et pompon, posé sur le crâne, il suit la tête */\n'
    'const RXH = { k: { up: 0.8, fw: 0.15, s: 0.95, tilt: 0.28 }, g: null, v: new THREE.Vector3(), w: new THREE.Vector3(), h: new THREE.Vector3(), q: new THREE.Quaternion(), up: new THREE.Vector3(0, 1, 0) };\n'
    'function rexHatTick(nk) { const d = REX.d, on = !!(d && d.key === "trex4" && XM.day >= 1 && !XM.off && d.g.visible); if (!on) { if (RXH.g) RXH.g.visible = false; return; } const mi = d.mi;\n'
    '  if (!RXH.b || RXH.mi !== mi) { RXH.mi = mi; RXH.b = ["L_Eye", "R_Eye", "Head"].map(n => mi.getObjectByName(n)); } const [eL, eR, hd] = RXH.b; if (!eL || !eR || !hd) return;\n'
    '  eL.getWorldPosition(RXH.v); eR.getWorldPosition(RXH.w); hd.getWorldPosition(RXH.h); const sp = RXH.v.distanceTo(RXH.w); if (!(sp > 0.5 && sp < 40)) return; const E = RXH.v.add(RXH.w).multiplyScalar(0.5);\n'
    '  if (!RXH.g) { const g = new THREE.Group(), red = new THREE.MeshLambertMaterial({ color: 0xc8102e, emissive: 0x4a0410 }), wh = new THREE.MeshLambertMaterial({ color: 0xf6f6f2, emissive: 0x303030 });\n'
    '    const cone = new THREE.Mesh(new THREE.ConeGeometry(0.5, 1.15, 20, 4, true), red); cone.position.y = 0.6; const P = cone.geometry.attributes.position; for (let i = 0; i < P.count; i++) { const y = P.getY(i) + 0.575, t = y / 1.15; P.setX(i, P.getX(i) + t * t * 0.32); } P.needsUpdate = true; cone.geometry.computeVertexNormals(); g.add(cone); /* la pointe retombe vers l\'arrière */\n'
    '    const rim = new THREE.Mesh(new THREE.TorusGeometry(0.5, 0.11, 10, 28), wh); rim.rotation.x = Math.PI / 2; rim.position.y = 0.04; g.add(rim); const pom = new THREE.Mesh(new THREE.SphereGeometry(0.13, 12, 10), wh); pom.position.set(0.34, 1.16, 0); g.add(pom);\n'
    '    g.traverse(o => { if (o.isMesh) { o.frustumCulled = false; o.material.side = THREE.DoubleSide; } }); scene.add(g); RXH.g = g; }\n'
    '  const g = RXH.g, back = RXH.h.clone().sub(E); back.y = 0; const bl = back.length() || 1; back.multiplyScalar(1 / bl); const base = E.clone().addScaledVector(back, Math.min(bl * 0.55, sp * RXH.k.fw)); base.y = Math.max(E.y, RXH.h.y) + sp * RXH.k.up;\n'
    '  g.position.copy(base); g.scale.setScalar(sp * RXH.k.s); const Y = new THREE.Vector3(0, 1, 0).addScaledVector(back, RXH.k.tilt).normalize(), X = back.clone().addScaledVector(Y, -back.dot(Y)).normalize(), Z = new THREE.Vector3().crossVectors(X, Y); g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); g.visible = true; }\n'
    'function updateRex(T, nk) {')

# B1 · bouton clim : panneau au centre du tableau de bord, le bras du perso vient appuyer, la clim souffle et le givre se retire du bas vers le haut
rep("const age = (performance.now() - XWS.f0) / 1000; { const o = Math.max(0, 0.9 * Math.min(1, (4.5 - age) / 3)); if (Math.abs(o - (XWS.fo || 0)) > 0.02 || (o === 0 && XWS.fo)) { XWS.fo = o; XWS.fr.style.opacity = o.toFixed(2); }",
    "const age = (performance.now() - XWS.f0) / 1000; try { ckAC(age); } catch (e) {} { const o = Math.max(0, 0.9 * Math.min(1, (4.4 - age) / 0.6)), pm = clamp((age - 1.25) / 2.4, 0, 1), mk = pm > 0 ? `linear-gradient(to top,rgba(0,0,0,0) ${(pm * 112 - 12).toFixed(0)}%,#000 ${(pm * 112 + 8).toFixed(0)}%)` : \"none\"; if (mk !== XWS.mk) { XWS.mk = mk; XWS.fr.style.webkitMaskImage = mk; XWS.fr.style.maskImage = mk; } /* V310.303 : la clim dégivre du bas vers le haut */ if (Math.abs(o - (XWS.fo || 0)) > 0.02 || (o === 0 && XWS.fo)) { XWS.fo = o; XWS.fr.style.opacity = o.toFixed(2); }")
rep('const XWS = { g: null, fr: null, w: [], t: 0, on: false, f0: 0, sw: 0 };',
    'const XWS = { g: null, fr: null, w: [], t: 0, on: false, f0: 0, sw: 0 };\n'
    '/* V310.303 (Thomas 19.12 : « un bouton clim, le bras du perso qui appuie dessus, et ça enlève le givre ») : bouton A/C au centre du tableau de bord, bras en 3D, souffle d\'air sur le pare-brise */\n'
    'const ACB = { g: null, btn: null, led: null, arm: null, air: [], P: new THREE.Vector3(0.34, 0.07, 0.2) };\n'
    'function ckACBuild() { const g = new THREE.Group(); XWS.g.add(g); ACB.g = g; const dark = new THREE.MeshLambertMaterial({ color: 0x131318 });\n'
    '  const c = document.createElement("canvas"); c.width = 128; c.height = 64; const x = c.getContext("2d"); x.fillStyle = "#1b1c22"; x.fillRect(0, 0, 128, 64); x.strokeStyle = "#9fe8ff"; x.lineWidth = 4; x.lineCap = "round"; for (let k = 0; k < 3; k++) { const a = k * Math.PI / 3; x.beginPath(); x.moveTo(34 - Math.cos(a) * 18, 32 - Math.sin(a) * 18); x.lineTo(34 + Math.cos(a) * 18, 32 + Math.sin(a) * 18); x.stroke(); } x.fillStyle = "#e9f6ff"; x.font = "bold 26px Inter,Arial,sans-serif"; x.fillText("A/C", 62, 42); const tx = new THREE.CanvasTexture(c);\n'
    '  const base = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.09, 0.03), dark); base.position.copy(ACB.P); base.rotation.x = -0.9; g.add(base);\n'
    '  const btn = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.065, 0.02), [dark, dark, dark, dark, new THREE.MeshBasicMaterial({ map: tx }), dark]); btn.position.set(0, 0, 0.022); base.add(btn); ACB.btn = btn;\n'
    '  const led = new THREE.Mesh(new THREE.BoxGeometry(0.03, 0.008, 0.004), new THREE.MeshBasicMaterial({ color: 0x2a3a40 })); led.position.set(0, -0.026, 0.012); btn.add(led); ACB.led = led;\n'
    '  const arm = new THREE.Group(), sl = new THREE.Mesh(new THREE.CylinderGeometry(0.045, 0.055, 0.6, 12), new THREE.MeshLambertMaterial({ color: 0x17171b })); sl.rotation.x = Math.PI / 2; sl.position.z = 0.34; arm.add(sl);\n'
    '  const skin = new THREE.MeshLambertMaterial({ color: 0xc89474 }), hand = new THREE.Mesh(new THREE.SphereGeometry(0.045, 16, 12), skin); hand.scale.set(0.9, 0.42, 1.15); hand.position.z = 0.02; arm.add(hand); const fin = new THREE.Mesh(new THREE.CylinderGeometry(0.0095, 0.011, 0.06, 10), skin); fin.rotation.x = Math.PI / 2; fin.position.set(-0.012, 0.006, -0.045); arm.add(fin); const tipS = new THREE.Mesh(new THREE.SphereGeometry(0.0095, 10, 8), skin); tipS.position.set(-0.012, 0.006, -0.075); arm.add(tipS); const cuff = new THREE.Mesh(new THREE.CylinderGeometry(0.047, 0.047, 0.025, 14), new THREE.MeshLambertMaterial({ color: 0x2b2b33 })); cuff.rotation.x = Math.PI / 2; cuff.position.z = 0.06; arm.add(cuff); arm.traverse(o => { if (o.isMesh) { o.material.depthTest = false; o.renderOrder = 60; } }); arm.visible = false; g.add(arm); ACB.arm = arm;\n'
    '  const am = new THREE.SpriteMaterial({ map: glowTex(), color: 0xcfefff, transparent: true, opacity: 0, depthWrite: false, blending: THREE.AdditiveBlending }); for (let k = 0; k < 6; k++) { const a = new THREE.Sprite(am.clone()); a.scale.set(0.5, 0.12, 1); a.position.set(-0.6 + k * 0.24, 0.12, -0.05); g.add(a); ACB.air.push(a); } }\n'
    'function ckAC(age) { if (!XWS.g) return; if (!ACB.g) ckACBuild(); const P = ACB.P, A = ACB.arm, rest = new THREE.Vector3(0.62, -0.42, 0.7), k1 = clamp((age - 0.35) / 0.65, 0, 1), k2 = clamp((age - 1.3) / 0.6, 0, 1), e = t => t * t * (3 - 2 * t);\n'
    '  const press = age > 1.0 && age < 1.3, on = age >= 1.05, tip = P.clone().add(new THREE.Vector3(0, 0.03, 0.06 - (press ? 0.025 : 0))); A.visible = k1 > 0 && k2 < 1; if (A.visible) { const t = e(k1) * (1 - e(k2)); A.position.lerpVectors(rest, tip, t); A.lookAt(XWS.g.localToWorld(rest.clone().add(new THREE.Vector3(0.1, -0.3, 0.6)))); }\n'
    '  ACB.btn.position.z = press ? 0.012 : 0.022; ACB.led.material.color.setHex(on ? 0x34e0ff : 0x2a3a40); const ai = on ? clamp((age - 1.05) / 0.4, 0, 1) * clamp((4.2 - age) / 0.8, 0, 1) : 0; ACB.air.forEach((a, i) => { const ph = (age * 1.6 + i * 0.37) % 1; a.position.y = 0.08 + ph * 0.55; a.material.opacity = ai * 0.35 * Math.sin(ph * Math.PI); });\n'
    '  if (on && !ACB.st) { ACB.st = 1; stat("noel-clim"); } }')
open(p, "w", encoding="utf-8").write(s)
print("ok")
