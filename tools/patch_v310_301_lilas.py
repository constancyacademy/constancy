# V310.301 : nouvelles zones · l'Impasse des Lilas (Port-Est), rue en impasse de pavillons pastel
import sys, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

# 1 · la rue (ajoutée en DERNIER : l'ordre des autres routes et leur trafic ne changent pas)
rep('function roadsPrepare() { if (RDX.ready) return;\n',
    'function roadsPrepare() { if (RDX.ready) return;\n'
    '  if (!RDS_DEF.some(D => D.id === "D11")) RDS_DEF.push({ id: "D11", name: "Impasse des Lilas", w: 7, lamps: true, K: [[795, -40], [795, -70], [795, -100], [795, -125], [795, -146]] }); /* V310.301 : l\'Impasse des Lilas finit en rond-point planté (deckRoundabouts) */\n')

# 2 · pas d'arbre semé dans les jardins
rep('const POI_EXCL = [',
    'const POI_EXCL = [[795, -96, 52], [795, -160, 50], /* V310.301 : Impasse des Lilas */ ')

# 3 · construction (avec la résidence, après le toucher) et animation
rep('  spots.forEach(p => PERI.placed.push([p.x - p.nx * 2, p.z - p.nz * 2, 12])); RESI.n = spots.length; /* pas de palmier ni d\'arbre au milieu d\'une maison ou d\'une pelouse */ }',
    '  spots.forEach(p => PERI.placed.push([p.x - p.nx * 2, p.z - p.nz * 2, 12])); RESI.n = spots.length; /* pas de palmier ni d\'arbre au milieu d\'une maison ou d\'une pelouse */ try { buildLilas(); } catch (e) { console.warn("lilas", e); } }\n'
    + open(sys.argv[2], encoding="utf-8").read())
rep('updateResidence(); updateEggs(dt)', 'updateResidence(); updateLilas(); updateEggs(dt)')
rep('if (!k || contPend(x, z)) continue;', 'if (!k || contPend(x, z) || lilasHide(x, z)) continue;', 2)
rep('const R = regAt(x, z); if (!R || contPend(x, z)) continue;', 'const R = regAt(x, z); if (!R || contPend(x, z) || lilasHide(x, z)) continue;')
open(p, "w", encoding="utf-8").write(s)

# 4 · nom de la rue dans les 5 langues
if len(sys.argv) > 3:
    for d in sys.argv[3:]:
        for lg, k, v in [("en", "Impasse des Lilas", "Lilac Court"), ("de", "Lilac Court", "Fliederweg"), ("es", "Lilac Court", "Callejón de las Lilas"), ("pt", "Lilac Court", "Beco dos Lilases"), ("ru", "Lilac Court", "Сиреневый тупик")]:
            f = d + "/" + lg + ".json"
            try: T = open(f, encoding="utf-8").read()
            except FileNotFoundError: continue
            if k in json.loads(T): continue
            i = T.rstrip().rindex("}")
            T = T[:i].rstrip() + (',\n ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + '\n' if T.startswith("{\n") else ',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False)) + T[i:]
            json.loads(T); open(f, "w", encoding="utf-8").write(T)
print("ok")
