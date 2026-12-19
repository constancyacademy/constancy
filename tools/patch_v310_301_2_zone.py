# V310.301.2 (Testeur 19.12 11h09) : le titre de zone est traduit EN ENTIER avant d'être coupé en deux lignes (sinon « Port-Est » / « Zone des Pavillons » restaient en français) + noms de zone manquants dans les 5 langues
import sys, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
rep('const [a, b] = n.split(" · "); ZT.el.innerHTML',
    'const [a, b] = (LANG === "fr" ? n : trText(n)).split(" · "); /* V310.301.2 : traduit en entier, puis coupé */ ZT.el.innerHTML')
open(p, "w", encoding="utf-8").write(s)
T5 = [
 ("Constancy Express · A10", "Constancy Express · A10", "Constancy Express · A10", "Constancy Express · A10", "Constancy Express · A10", "Constancy Express · A10"),
 ("Freeway F10 · Constancy", "Freeway F10 · Constancy", "Freeway F10 · Constancy", "Freeway F10 · Constancy", "Freeway F10 · Constancy", "Freeway F10 · Constancy"),
 ("Jungle · Constancy Park", "Jungle · Constancy Park", "Dschungel · Constancy Park", "Jungla · Constancy Park", "Selva · Constancy Park", "Джунгли · Constancy Park"),
 ("Viaduc du Mall · F110", "Mall Viaduct · F110", "Mall-Viadukt · F110", "Viaducto del Mall · F110", "Viaduto do Mall · F110", "Виадук Молла · F110"),
 ("Constancy City · Centre", "Constancy City · Downtown", "Constancy City · Zentrum", "Constancy City · Centro", "Constancy City · Centro", "Constancy City · Центр"),
]
for d in sys.argv[2:]:
    for fr, en, de, es, pt, ru in T5:
        for lg, k, v in [("en", fr, en), ("de", en, de), ("es", en, es), ("pt", en, pt), ("ru", en, ru)]:
            f = d + "/" + lg + ".json"
            try: T = open(f, encoding="utf-8").read()
            except FileNotFoundError: continue
            if k in json.loads(T): continue
            i = T.rstrip().rindex("}")
            T = T[:i].rstrip() + (',\n ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + '\n' if T.startswith("{\n") else ',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False)) + T[i:]
            json.loads(T); open(f, "w", encoding="utf-8").write(T)
print("ok")
