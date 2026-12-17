#!/usr/bin/env python3
# V310.292.1 · correctifs du Testeur (17.12 18h37)
#  · texte français dans les zips anglais : bulles des vues de caméra (« Vue interior »), cadran « x1000 tr/min », « RAPPORT » de la City
#  · Minuit ≠ Éclipse : Minuit = volant néon et cadrans blancs à liseré bleu, console chromée · Éclipse = volant et tableau de bord 3D noir et or
#  · Coupé ≠ GT : GT = volant sport 3D, console carbone à liseré orange · Coupé = volant néon rose, sans console
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) textes
rep('["Vue <b>proche</b>", "Vue <b>moyenne</b>", "Vue <b>lointaine</b>", "Vue <b>intérieure</b>"]',
    '[shT("Vue <b>proche</b>", "<b>Close</b> view"), shT("Vue <b>moyenne</b>", "<b>Medium</b> view"), shT("Vue <b>lointaine</b>", "<b>Far</b> view"), shT("Vue <b>intérieure</b>", "<b>Interior</b> view")]', 2)
rep('ckDialFace(8, 0.8, "x1000 tr/min", 1, acc)', 'ckDialFace(8, 0.8, shT("x1000 tr/min", "x1000 rpm"), 1, acc, light)')
rep('g.fillText("x1000 tr/min", cx, cy + 40);', 'g.fillText(shT("x1000 tr/min", "x1000 rpm"), cx, cy + 40);')
rep('x.fillText("RAPPORT", 96, 196);', 'x.fillText(shT("RAPPORT", "GEAR"), 96, 196);')

# 2) cadrans clairs (Minuit)
rep('function ckDialFace(max, red, unit, step, accent) { const cv = document.createElement("canvas"); cv.width = cv.height = 256; const g = cv.getContext("2d"), cx = 128, cy = 128;\n  const bg = g.createRadialGradient(cx, cy - 30, 10, cx, cy, 128); bg.addColorStop(0, "#1c1b22"); bg.addColorStop(1, "#060608");',
    'function ckDialFace(max, red, unit, step, accent, light) { const cv = document.createElement("canvas"); cv.width = cv.height = 256; const g = cv.getContext("2d"), cx = 128, cy = 128, ink = light ? "#15161c" : "#e9e6ef", ink2 = light ? "#15161c" : "#f4f1ea";\n  const bg = g.createRadialGradient(cx, cy - 30, 10, cx, cy, 128); bg.addColorStop(0, light ? "#ffffff" : "#1c1b22"); bg.addColorStop(1, light ? "#d9dde6" : "#060608");')
rep('g.strokeStyle = k >= red ? accent : "#e9e6ef";', 'g.strokeStyle = k >= red ? accent : ink;')
rep('g.fillStyle = k >= red ? accent : "#f4f1ea";', 'g.fillStyle = k >= red ? accent : ink2;')
rep('g.fillStyle = "#9c98a8"; g.font = "600 15px Inter, sans-serif"; g.fillText(unit, cx, cy + 52);', 'g.fillStyle = light ? "#4a4d58" : "#9c98a8"; g.font = "600 15px Inter, sans-serif"; g.fillText(unit, cx, cy + 52);')
rep('acc = (CK_LOOK[ckLookId()] && CK_LOOK[ckLookId()].dial) || "#ff2d55", key = mx + acc;',
    'acc = (CK_LOOK[ckLookId()] && CK_LOOK[ckLookId()].dial) || "#ff2d55", light = ckLookId() === "minuit", key = mx + acc + light;')
rep('d[0].userData.face.material.map = ckDialFace(mx, 1.01, "km/h", step, acc);', 'd[0].userData.face.material.map = ckDialFace(mx, 1.01, "km/h", step, acc, light);')

# 3) volant 3D : GT et Éclipse · tableau de bord 3D : Éclipse seule · console : GT, Minuit, Éclipse
rep('ckVolant(own && pr >= 150000 && id !== "citadine" && id !== "suv"); } catch (e) {} }',
    'ckVolant(own && (id === "gt" || id === "or")); void pr; } catch (e) {} }')
rep('try { ckDash(on); } catch (e) {} CKV.on = on;', 'try { ckDash(on && P.car === "or"); } catch (e) {} CKV.on = on;')
rep('try { cockpit.userData.gold && cockpit.userData.gold.color.setHex(ckLookId() === "minuit" ? 0xc8ccd4 : 0xd9b45a); } catch (e) {} }',
    'try { const id = ckLookId(); cockpit.userData.gold && cockpit.userData.gold.color.setHex(id === "minuit" ? 0xc8ccd4 : id === "gt" ? 0xff7a1a : 0xd9b45a); cockpit.userData.lux.visible = id === "gt" || id === "minuit" || id === "or"; } catch (e) {} }')

open(P, "w", encoding="utf-8").write(s)
print("ok")
