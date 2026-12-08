# V310.232e (Thomas, 8/12 17h38, capture du miroir « Crée ton perso » vu à travers le pare-brise de la Constancy City) : pendant les plans de cinéma (miroir, rêve, captures), l'habitacle de la Constancy City restait affiché devant la caméra · il est masqué comme les autres habitacles
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
a = 'if (cockpit) cockpit.visible = false; if (pCockpit) pCockpit.visible = false; if (carMesh && !G.onFoot) carMesh.visible = !k.hideCar;'
assert s.count(a) == 1
s = s.replace(a, 'if (cockpit) cockpit.visible = false; if (pCockpit) pCockpit.visible = false; if (NCK) NCK.visible = false; /* V310.232e */ if (carMesh && !G.onFoot) carMesh.visible = !k.hideCar;')
open(p, "w", encoding="utf-8").write(s); print("232e ok")
