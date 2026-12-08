# V310.238i (Thomas, 8/12 20h32 : « mur invisible sur le pont pendant le rêve, après la pancarte ») · rejoué : à z ≈ -566 sur le viaduc de la voie rapide du Mont, la voiture (rayon 1,7 m) touchait des boîtes de collision posées AU SOL sous le tablier (campagne, Constancy Sud) alors qu'elle roule à 9 m de haut : 40 → 4 km/h pied au plancher
# · sur le viaduc (emprise de la voie rapide entre ses deux bouts), seuls les parapets retiennent la voiture · à pied et hors du viaduc, rien ne change
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238i" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('  let hit = pushCsBoxes(o); if (pushSudBoxes(o)) hit = true;\n  if (o === G.car && o._lx != null && onPier(o._lx, o._lz)',
    '  const viaduc = o === G.car && !G.onFoot && onHighway(o.x, o.z) && o.z < HW.z0 - 4 && o.z > HW.z1 + 4; /* V310.238i : sur le viaduc, rien de ce qui est au sol en dessous ne bloque */\n  let hit = viaduc ? false : pushCsBoxes(o); if (!viaduc && pushSudBoxes(o)) hit = true;\n  if (o === G.car && o._lx != null && onPier(o._lx, o._lz)')
open(f, "w", encoding="utf-8").write(s); print("V310.238i appliqué", f)
