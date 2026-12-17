#!/usr/bin/env python3
# V310.291 (Thomas 17.12 17h36 : « tous les intérieurs différents d'une voiture à l'autre, réalistes, pas une simple image »)
#  · GT Sunset : plus d'image plate en vue intérieure, vrai habitacle 3D (noir carbone, surpiqûres orange, levier séquentiel, cadrans orange)
#  · l'image plate n'est plus jamais affichée (Hyper et City sans leur intérieur 3D chargé = habitacle 3D)
#  · une ambiance par voiture : Coupé rose, GT orange, SUV cuivre, Minuit bleu nuit, Éclipse noir et or, voitures louées gris clair
#  · Hyper Gold : son propre intérieur (cuir noir, lumières or) au lieu du cuir blanc de la Constancy City
#  · Constancy City et Hyper : levier séquentiel 3D qui bouge à chaque rapport
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) plus d'image plate (GT, et secours de l'Hyper et de la City)
rep('lux = !!fpv && !fpvPlane && !nacreFP && G.ride.kind === "own" && ["nacre", "hyper", "gt"].includes(P.car);',
    'lux = false; /* V310.291 (Thomas 17.12 : « pas une simple image ») : plus jamais d\'intérieur en image plate */')

# 2) ambiance par voiture
JS = r'''/* V310.291 : une ambiance par voiture (cuir, garnissage, filets, accents des cadrans) */
const CK_LOOK = { coupe: { leather: 0x1b1a20, soft: 0x18161c, alu: 0xb8bcc4, acc: 0xff2d95, dial: "#ff2d55" }, gt: { leather: 0x121214, soft: 0x0e0e10, alu: 0x6a6c72, acc: 0xff7a1a, dial: "#ff8a2a" },
  minuit: { leather: 0x13203f, soft: 0x0a1022, alu: 0xc8ccd4, acc: 0x3aa0ff, dial: "#4aa8ff" }, or: { leather: 0x17120d, soft: 0x0d0a08, alu: 0xd9b45a, acc: 0xffc23f, dial: "#e6be5a" }, suv: { dial: "#c8874a" }, citadine: { dial: "#c2241a" }, loc: { leather: 0x3a3b40, soft: 0x2c2d31, alu: 0x9a9ca2, acc: 0xd8dce4, dial: "#e0e4ec" } };
function ckLookId() { return G.ride && G.ride.kind !== "own" ? "loc" : P.car; }
function ckColors291() { if (!cockpit || !cockpit.userData.mats) return; const L = CK_LOOK[ckLookId()], M = cockpit.userData.mats; if (!L || !L.leather) return; M.leather.color.setHex(L.leather); M.soft.color.setHex(L.soft); M.alu.color.setHex(L.alu); if (M.accent && M.accent.color) M.accent.color.setHex(L.acc); try { cockpit.userData.gold && cockpit.userData.gold.color.setHex(ckLookId() === "minuit" ? 0xc8ccd4 : 0xd9b45a); } catch (e) {} }
/* Hyper Gold : cuir noir et lumières or dans l'habitacle de la Constancy City · les deux : levier séquentiel 3D */
function nckLook291() { if (!NCK) return; const U = NCK.userData, hy = P && P.car === "hyper"; if (U.look === hy) return; U.look = hy;
  if (U.mats) { U.mats.leather.color.setHex(hy ? 0x1d1b20 : 0xf1e7d8); U.mats.alcan.color.setHex(hy ? 0x141216 : 0x232028); }
  U.glow.forEach(m => { const d = m.userData; if (d.hue0 == null) d.hue0 = d.hue; if (d.hue0 == null || d.hue0 < 0) return; d.hue = hy ? 0.115 + (d.hue0 % 0.1) * 0.15 : d.hue0; });
  if (!U.lev) { const blk = new THREE.MeshPhongMaterial({ color: 0x17161a, shininess: 36, specular: 0x333338 }), alu = new THREE.MeshPhongMaterial({ color: 0xcfd3da, shininess: 160, specular: 0xffffff }); const L = new THREE.Group(); L.position.set(0.1, 0.5, 0.14); NCK.add(L); const piv = new THREE.Group(); L.add(piv);
    const sh = new THREE.Mesh(new THREE.CylinderGeometry(0.009, 0.012, 0.2, 12), alu); sh.position.y = 0.1; piv.add(sh); const k = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.024, 0.065, 18), blk); k.position.y = 0.22; piv.add(k); const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.021, 0.021, 0.008, 18), U.mats ? U.mats.gold : alu); cap.position.y = 0.256; piv.add(cap);
    const bt = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.08, 16, 1, true), U.mats ? U.mats.dark : blk); bt.position.y = 0.03; L.add(bt); U.lev = L; U.levP = piv; U.seq = 0; U.gear = -9; } }
function nckLever291(dt) { const U = NCK && NCK.userData; if (!U || !U.levP) return; const c = G.car, E = G.eng || { gear: 1 }, gear = c.v < -0.3 ? -1 : Math.abs(c.v) < 0.3 ? 0 : (E.gear || 1);
  if (U.gear !== gear && U.gear > 0 && gear > 0) U.seq = gear > U.gear ? 1 : -1; U.gear = gear; U.seq += -U.seq * Math.min(1, Math.min(dt, 0.05) * 7); if (Math.abs(U.seq) < 0.01) U.seq = 0; U.levP.rotation.x = -U.seq * 0.3; }
'''
rep("/* V310.290 : levier 3D + cadrans à aiguilles 3D (voir l'en-tête du correctif) */",
    JS + "/* V310.290 : levier 3D + cadrans à aiguilles 3D (voir l'en-tête du correctif) */")
rep("function cockpitTheme() { cockpitTheme0(); try {",
    "function cockpitTheme() { cockpitTheme0(); try { ckColors291(); } catch (e) {} try {")
# accents des cadrans selon la voiture
rep('acc = id === "suv" ? "#c8874a" : "#ff2d55", key = mx + acc;',
    'acc = (CK_LOOK[ckLookId()] && CK_LOOK[ckLookId()].dial) || "#ff2d55", key = mx + acc;')
# 3) Hyper / City : ambiance et levier à chaque image en vue intérieure
rep("  nckDraw(dt);\n  const E = G.eng || { rpm: 0.2 }, rpm = clamp(E.rpm || 0, 0, 1.1), wave",
    "  nckDraw(dt); try { nckLook291(); nckLever291(dt); } catch (e) {}\n  const E = G.eng || { rpm: 0.2 }, rpm = clamp(E.rpm || 0, 0, 1.1), wave")

# 4) Hyper Gold en vue intérieure : sa carrosserie (plus basse que la City) recouvrait la planche de bord
rep("  NCK.visible = true; NCK.position.copy(carMesh.position);",
    "  NCK.visible = true; if (P && P.car === \"hyper\" && !carMesh.userData.nacre) carMesh.visible = false; /* V310.291 */ NCK.position.copy(carMesh.position);")
open(P, "w", encoding="utf-8").write(s)
print("ok")
