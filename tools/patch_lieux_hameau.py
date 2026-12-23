# V310.323 · • Développeur · Lieux · LE HAMEAU DES BRUMES, lieu hanté de la forêt de l'Est (Thomas, fichier MODIFICATION : « Ajoute des zones un peu fantômes, hantées, dans les recoins où on s'éloigne vraiment »)
#   Dessins : 0 ailleurs, 3 à 7 à moins de 420 m · Coupure : ?hameau=0
# usage : python3 tools/patch_lieux_hameau.py index.html assets/i18n   (après patch_monde_cratere.py et patch_physique_obstacles.py) · fichier lu : tools/lieux_hameau.js
import sys, os, json
p = sys.argv[1]; i18n = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"; s = open(p, encoding="utf-8").read(); here = os.path.dirname(os.path.abspath(__file__))
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
if "const HB = {" in s: print("hameau : déjà posé")
else:
    js = open(os.path.join(here, "lieux_hameau.js"), encoding="utf-8").read().rstrip("\n")
    rep("/* V305.2 · TEMPLES ANCIENS de la forêt de l'Est", js + "\n/* V305.2 · TEMPLES ANCIENS de la forêt de l'Est")
    rep('try { buildEggs(); } catch (e) { console.warn("easter eggs", e); }', 'try { buildEggs(); } catch (e) { console.warn("easter eggs", e); } try { hbBuild(); } catch (e) { console.warn("hameau", e); }')
    rep("function updateEggs(dt) { EGGS.t += dt;", "function updateEggs(dt) { try { hbUpdate(dt); } catch (e) { if (!HB.err) { HB.err = 1; console.warn(\"hameau\", e); } } EGGS.t += dt;")
    # aucun arbre dans le hameau ni sur son chemin : on retire après tirage, le reste de la forêt ne bouge pas
    _mt = 'const zp = pkgTree(x, z), cote = MRX.on ? RTC.side(x, zp, 1.2, 2.4) : null, xq = cote ? cote[0] : x, zq = cote ? cote[1] : zp; '  # • Développeur, 23.12.2026 : ancre après patch_multijoueur_montagne.py
    _a, _b = 'const key = Math.floor(x / CELL) + "," + Math.floor(z / CELL) + "," + kind; if (!buckets.has(key)) buckets.set(key, { kind, list: [], cx: (Math.floor(x / CELL) + 0.5) * CELL, cz: (Math.floor(z / CELL) + 0.5) * CELL }); buckets.get(key).list.push([', 'const key = Math.floor(x / CELL) + "," + Math.floor(z / CELL) + "," + kind; const hbx = hbNear(x, z); if (!hbx && !buckets.has(key)) buckets.set(key, { kind, list: [], cx: (Math.floor(x / CELL) + 0.5) * CELL, cz: (Math.floor(z / CELL) + 0.5) * CELL }); (hbx ? [] : buckets.get(key).list).push(['
    if s.count(_a) == 0: _a = _a.replace('buckets.get(key).list.push([', _mt + 'buckets.get(key).list.push(['); _b = _b.replace('(hbx ? [] : buckets.get(key).list).push([', _mt + '(hbx ? [] : buckets.get(key).list).push([')
    rep(_a, _b)
    rep('function lilasHide(x, z) { ', 'function lilasHide(x, z) { if (hbNear(x, z, -1)) return true; ')
    rep('function zoneName(x, z) { if (G.inside) return ""; ', 'function zoneName(x, z) { if (G.inside) return ""; if (HB.ready && Math.hypot(x - HB.x, z - HB.z) < HB.R) return "Le Hameau des Brumes"; ')
    open(p, "w", encoding="utf-8").write(s); print("hameau posé")
T = json.load(open(os.path.join(here, "lieux_hameau_textes.json"), encoding="utf-8"))
for lg in ("en", "de", "es", "pt", "ru"):
    f = os.path.join(i18n, lg + ".json"); raw = open(f, encoding="utf-8").read(); d = json.loads(raw); n = 0
    for k, v in T.items():
        if k not in d: d[k] = v[lg]; n += 1
    if n:
        ind = None if raw.count("\n") < 5 else 1 if '\n "' in raw else 2
        sep = (",", ":") if ind is None and '": "' not in raw[:400] else None
        open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if raw.endswith("\n") else "")); print(lg, "+", n)
