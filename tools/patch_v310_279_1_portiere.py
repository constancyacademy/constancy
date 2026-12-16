# V310.279.1 · Testeur 17/12 0h23 : une seule portière · la boîte ajoutée par makeDoor se superposait à la portière du modèle 3D (plaque plate, bloc noir, décollée du flanc)
# · makeDoor ne dessine plus rien : on garde la portière du modèle, le rythme d'entrée et de sortie et le bruit de portière ne changent pas
# Usage : python3 tools/patch_v310_279_1_portiere.py entree.html sortie.html (entrée = index de la 279)
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('function makeDoor(mesh) {\n', 'function makeDoor(mesh) { const h0 = new THREE.Group(); h0.visible = false; mesh.add(h0); return h0; /* V310.279.1 (Testeur 17/12 0h23) : une seule portière, celle du modèle */\n')
open(dst, "w", encoding="utf-8").write(s)
print("ok portière")
