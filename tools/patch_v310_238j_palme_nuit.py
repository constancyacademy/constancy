# V310.238j (Thomas, 8/12 19h48, capture de l'accueil : « Les lumières, j'ai demandé de les régler » · immeubles roses brûlés et sol blanc sur l'allée de La Palme, plans 5 et 6 de l'accueil)
# · tours de La Palme : bandeaux vitrés néon 2,5 fois moins forts la nuit (ils saturaient en rose plein) · façades blanches et dalles crème de l'allée assombries la nuit comme les trottoirs (235b) · de jour, rien ne change
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238j" in s: print("déjà appliqué"); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('roofM = new THREE.MeshLambertMaterial({ color: 0x8a8d92 }); rgbNeon(glassM, 1);', 'roofM = new THREE.MeshLambertMaterial({ color: 0x8a8d92 }); rgbNeon(glassM, 0.4); try { AURA.dimM = (AURA.dimM || []).concat(wallM.map(m => [m, 0.82])); } catch (e) {} /* V310.238j : néons 2,5 fois moins forts, façades assombries la nuit */')
rep('farFog(stoneM, 0.4);', 'farFog(stoneM, 0.4); try { AURA.dimM = (AURA.dimM || []).concat([[stoneM, 0.8]]); } catch (e) {} /* V310.238j : dalles crème de l\'allée assombries la nuit */')
open(f, "w", encoding="utf-8").write(s); print("V310.238j appliqué", f)
