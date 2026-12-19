# V310.304.1 : correctifs du Testeur (19.12 14h46) · clim visible au téléphone (au-dessus des commandes) et dans l'intérieur Nacre (Hyper, Nacre, Givre) · bonnet du Rex accroché à la rotation du crâne
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# 1 et 2 · la clim n'est plus accrochée au cockpit 3D (masqué en intérieur Nacre) mais à la caméra, au même endroit sur ordinateur · sur écran tactile, placée au-dessus des commandes (66 % de la largeur, 69 % de la hauteur), dessinée par-dessus le tableau de bord
rep('function ckACBuild() { const g = new THREE.Group(); XWS.g.add(g); ACB.g = g;',
    'function ckACBuild() { const g = new THREE.Group(); camera.add(g); ACB.g = g;')
rep('base.position.copy(ACB.P); base.rotation.x = -0.9; g.add(base);',
    'base.position.copy(ACB.P); base.rotation.x = -0.9; g.add(base); ACB.base = base;')
rep('''arm.traverse(o => { if (o.isMesh) { o.material.depthTest = false; o.renderOrder = 60; } }); arm.visible = false; g.add(arm); ACB.arm = arm;''',
    '''arm.traverse(o => { if (o.isMesh) { o.material.depthTest = false; o.renderOrder = 60; } }); arm.visible = false; g.add(arm); ACB.arm = arm; base.traverse(o => { if (o.isMesh) { [].concat(o.material).forEach(m => { m.depthTest = false; }); o.renderOrder = o === base ? 57 : o === btn ? 58 : 59; o.frustumCulled = false; } });''')
rep('function ckAC(age) { if (!XWS.g) return; if (!ACB.g) ckACBuild(); const P = ACB.P, A = ACB.arm, rest = new THREE.Vector3(0.62, -0.42, 0.7),',
    'function ckAC(age) { if (!XWS.g) return; if (!ACB.g) ckACBuild(); const co = cockpit ? cockpit.position : null; ACB.g.position.set(co ? co.x : 0, (co ? co.y : 0.22) - 0.69, (co ? co.z : 0.1) - 1.36); ACB.g.visible = true;\n'
    '  { const td = TOUCH_DEV(), land = camera.aspect >= 1, nx = !td ? 0.31 : land ? 0.32 : 0.36, ny = !td ? -0.6 : land ? -0.38 : -0.3, zc = -(ACB.g.position.z + 0.2), tv = Math.tan(camera.fov * Math.PI / 360); ACB.P.set(nx * zc * tv * camera.aspect - ACB.g.position.x, ny * zc * tv - ACB.g.position.y, 0.2); ACB.sc = td ? 1.6 : 1; ACB.base.scale.setScalar(ACB.sc); ACB.arm.scale.setScalar(td ? 1.3 : 1); } ACB.base.position.copy(ACB.P); /* même place à l\'écran quel que soit l\'angle de vue (Nacre) */\n'
    '  const P = ACB.P, A = ACB.arm, rest = P.clone().add(new THREE.Vector3(0.28, -0.49, 0.5)),')
rep('A.lookAt(XWS.g.localToWorld(rest.clone().add(new THREE.Vector3(0.1, -0.3, 0.6))));',
    'A.lookAt(ACB.g.localToWorld(rest.clone().add(new THREE.Vector3(0.1, -0.3, 0.6))));')
rep('function xwsOff() { if (!XWS.hit && XWS.fr && XWS.fo) {',
    'function xwsOff() { if (!XWS.hit && ACB.g && ACB.g.visible) ACB.g.visible = false; /* V310.304.1 */ if (!XWS.hit && XWS.fr && XWS.fo) {')

# 3 · bonnet du Rex : posé une fois au calme (tête la plus basse vue), puis accroché à la rotation de l'os Head · il suit la tête quand le Rex la lève
rep('const g = RXH.g, back = RXH.h.clone().sub(E); back.y = 0;',
    'const fb = RXH.fb || (RXH.fb = mi.getObjectByName("FacialBone") || hd), g = RXH.g, H = fb.getWorldPosition(RXH.f || (RXH.f = new THREE.Vector3())), hq = fb.getWorldQuaternion(RXH.q), hz = Math.hypot(E.x - RXH.h.x, E.z - RXH.h.z) || 1, pit = Math.atan2(E.y - RXH.h.y, hz); /* V310.304.1 */\n'
    '  if (RXH.lp && !(RXH.cal != null && pit < RXH.cal - 0.03)) { g.position.copy(RXH.lp).applyQuaternion(hq).multiplyScalar(sp / RXH.sp0).add(H); g.quaternion.copy(hq).multiply(RXH.lq); g.scale.setScalar(sp * RXH.k.s); g.visible = true; return; }\n'
    '  const back = RXH.h.clone().sub(E); back.y = 0;')
rep('g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); g.visible = true; }',
    'g.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, Y, Z)); g.visible = true; const iq = hq.clone().invert(); RXH.lp = base.clone().sub(H).applyQuaternion(iq); RXH.lq = iq.multiply(g.quaternion); RXH.sp0 = sp; RXH.cal = pit; }')
rep('RXH.mi = mi; RXH.b = ["L_Eye", "R_Eye", "Head"]', 'RXH.mi = mi; RXH.fb = null; RXH.lp = null; RXH.cal = null; RXH.b = ["L_Eye", "R_Eye", "Head"]')
rep('tip = P.clone().add(new THREE.Vector3(0, 0.03, 0.06 - (press ? 0.025 : 0)));', 'tip = P.clone().add(new THREE.Vector3(0, 0.03, 0.06 - (press ? 0.025 : 0)).multiplyScalar(ACB.sc || 1));')
open(p, "w", encoding="utf-8").write(s)
print("ok")
