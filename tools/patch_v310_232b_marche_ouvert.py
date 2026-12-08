# V310.232b (Thomas, 8/12 16h44 : « oui ») : le marché de Noël au port est ouvert à tous pendant la période de Noël (comme le sapin et les bonshommes)
# · 6 nouveaux chalets Tripo (vin chaud, crêpes, marrons, gaufres, raclette, jouets) + manège, retopologisés par Tripo (6 300 à 7 700 triangles), 200 à 240 Ko chacun
# · ?marche=0 pour le couper · chargé à moins de 300 m seulement · stat marche-noel-vu
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
rep('const MKN = { on: /[?&]marche=1\\b/.test(location.search),', 'const MKN = { on: !/[?&]marche=0\\b/.test(location.search),')
rep('function mknTick() { if (!MKN.on || !P || !G.playT0) return;', 'function mknTick() { if (!MKN.on || !P || !G.playT0 || XM.off || !XM.day) return;')
open(p, "w", encoding="utf-8").write(s); print("232b ok")
