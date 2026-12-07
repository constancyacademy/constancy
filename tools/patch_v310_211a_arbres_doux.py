# V310.211a · bug 1 (gameplay de Thomas 7/12, 6:52 « les arbres s'affichent un peu en instantané ») : flamboyants et palmiers royaux
# Ordinateur : 3D jusqu'à 170 m (110 et 90 arbres), comme les palmiers depuis 206e · téléphone inchangé (28 / 26 arbres, 80 / 85 m)
# Partout : marge de 15 m avant de repasser en croix (plus de clignotement à la limite) et rien renvoyé au GPU si rien ne change
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = """  royal: { spots: [], glb: "assets/veg_royal.json", img: "assets/veg_royal.webp", aspect: 0.666, N: 26, R: 85, far: null, near: null, nearIdx: [], t: 0 } };"""
assert s.count(a) == 1
s = s.replace(a, a + """ try { if (!(typeof PHONE !== "undefined" && PHONE)) { VEG.flam.N = 110; VEG.flam.R = 170; VEG.royal.N = 90; VEG.royal.R = 170; } } catch (e) {} /* V310.211a (bug 1) : ordinateur, arbres 3D jusqu'à 170 m */""")
b = """  for (let k = 0; k < V.spots.length; k++) { const p = V.spots[k], dd = (p[0] - cx) ** 2 + (p[1] - cz) ** 2; if (dd < R2) best.push([dd, k]); }
  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, V.N).map(u => u[1]), set = new Set(pick);
  V.nearIdx.forEach"""
assert s.count(b) == 1
s = s.replace(b, """  const was = V.nearSet || (V.nearSet = new Set()), R2b = (V.R + 15) * (V.R + 15); /* V310.211a : marge de 15 m */
  for (let k = 0; k < V.spots.length; k++) { const p = V.spots[k], dd = (p[0] - cx) ** 2 + (p[1] - cz) ** 2; if (dd < (was.has(k) ? R2b : R2)) best.push([dd, k]); }
  best.sort((u, v) => u[0] - v[0]); const pick = best.slice(0, V.N).map(u => u[1]), set = new Set(pick);
  if (set.size === was.size && V.nearIdx.length === pick.length && pick.every(k => was.has(k))) return; V.nearSet = set; /* V310.211a : rien n'a changé */
  V.nearIdx.forEach""")
open(p, "w", encoding="utf-8").write(s); print("211a ok")
