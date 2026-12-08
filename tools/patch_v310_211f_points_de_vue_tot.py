# V310.211f · points de vue posés dès le lancement (avant : seulement quand la zone du Mont ou des Hauts de Pins était construite, donc parfois jamais au premier passage)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "function vpReg(o) { const V = self.__VP || (self.__VP = { spots: [], on: null, t: 0, ck: 0, away: {} }); V.spots.push(o); }"
assert s.count(a) == 1
s = s.replace(a, """function vpReg(o) { const V = self.__VP || (self.__VP = { spots: [], on: null, t: 0, ck: 0, away: {} }); const i = V.spots.findIndex(q => q.id === o.id); if (i >= 0) V.spots[i] = o; else V.spots.push(o); }
function vpInit() { try { vpReg({ id: "mont", n: "Sommet · Mont Constancy", x: MT.x, z: MT.z, y: mtnH(MT.x, MT.z) + 9, r: 14 }); const e = MROAD[MROAD.length - 1]; vpReg({ id: "belvedere", n: "Belvédère · Mont Constancy", x: e[0], z: e[1], y: mtnH(e[0], e[1]) + 6, r: 12 });
  if (!self.__VP.spots.some(q => q.id === "guet")) { const tx = -1360, tz = -1470; let bx = tx, bz = tz, bh = -1; for (let k = 0; k < 60; k++) { const x = tx + (k % 8 - 4) * 6, z = tz + (Math.floor(k / 8) - 4) * 6, h = GH(x, z); if (h > bh) { bh = h; bx = x; bz = z; } } vpReg({ id: "guet", n: "Tour de guet · Les Hauts de Pins", x: bx, z: bz, y: bh + 19.5, r: 7 }); } } catch (e) {} } /* V310.211f */""")
b = """function vpTick(dt) { const V = self.__VP; if (!V || !V.spots.length"""
assert s.count(b) == 1
s = s.replace(b, """function vpTick(dt) { if (!self.__VPI && typeof G !== "undefined" && G.mode === "play") { self.__VPI = 1; vpInit(); } const V = self.__VP; if (!V || !V.spots.length""")
open(p, "w", encoding="utf-8").write(s); print("211f ok")
# temps réel (montre) au lieu du temps de jeu : 9 s même quand les images ralentissent
s = open(p, encoding="utf-8").read()
c = "if (V.on) { const o = V.on; V.t += dt;"
assert s.count(c) == 1; s = s.replace(c, "if (V.on) { const o = V.on; V.t = (performance.now() - V.t0) / 1000;")
d = "V.away[o.id] = 0; V.on = o; V.t = 0;"
assert s.count(d) == 1; s = s.replace(d, "V.away[o.id] = 0; V.on = o; V.t = 0; V.t0 = performance.now();")
open(p, "w", encoding="utf-8").write(s); print("211f temps réel ok")
# regard plus plongeant (-18°) : la vallée et la ville au lieu du ciel
s = open(p, encoding="utf-8").read()
e = "camera.lookAt(o.x + Math.sin(a) * 120, o.y - 16, o.z + Math.cos(a) * 120);"
assert s.count(e) == 1; s = s.replace(e, "camera.lookAt(o.x + Math.sin(a) * 120, o.y - 39, o.z + Math.cos(a) * 120);")
open(p, "w", encoding="utf-8").write(s); print("211f regard ok")
