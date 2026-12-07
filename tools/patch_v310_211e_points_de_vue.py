# V310.211e · bug 14 (gameplay de Thomas 7/12, 5:16-5:22 « aucun point de vue au sommet, on ne peut pas monter ») :
# 3 points de vue · la Tour de guet des Hauts de Pins, le sommet du Mont Constancy, le belvédère au bout de la route en lacets
# Tu arrives à pied (ou à l'arrêt en véhicule) : la caméra monte en haut et fait un tour complet de l'horizon en 9 s, nom du lieu, +80 XP une fois par jour
# Toucher l'écran ou une touche : on sort tout de suite · il faut s'éloigner de 15 m pour relancer · stats point-de-vue, point-de-vue-<lieu>
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = 'poiLabel("Tour de guet", "#ffb24a", bx, bh + 24, bz); }'
assert s.count(a) == 1
s = s.replace(a, a[:-2] + ' vpReg({ id: "guet", n: "Tour de guet · Les Hauts de Pins", x: bx, z: bz, y: bh + 19.5, r: 7 }); } /* V310.211e */')
b = 'const top = label("Sommet · Mont Constancy", "#ff2d55");'
assert s.count(b) == 1
s = s.replace(b, 'try { vpReg({ id: "mont", n: "Sommet · Mont Constancy", x: MT.x, z: MT.z, y: mtnH(MT.x, MT.z) + 9, r: 14 }); const e = MROAD[MROAD.length - 1]; vpReg({ id: "belvedere", n: "Belvédère · Mont Constancy", x: e[0], z: e[1], y: mtnH(e[0], e[1]) + 6, r: 12 }); } catch (e) {} /* V310.211e */ ' + b)
c = "function updateCamera(dt, follow) { updateCamera0(dt, follow);"
assert s.count(c) == 1
s = s.replace(c, """function vpReg(o) { const V = self.__VP || (self.__VP = { spots: [], on: null, t: 0, ck: 0, away: {} }); V.spots.push(o); }
function vpTick(dt) { const V = self.__VP; if (!V || !V.spots.length || typeof G === "undefined" || G.mode !== "play") { if (V) V.on = null; return false; }
  if (V.on) { const o = V.on; V.t += dt; const T = 9, k = Math.min(1, V.t / 1.4), e = k * k * (3 - 2 * k), a = V.a0 + (V.t / T) * Math.PI * 2;
    camera.position.set(V.p0.x + (o.x - V.p0.x) * e, V.p0.y + (o.y - V.p0.y) * e, V.p0.z + (o.z - V.p0.z) * e); camera.lookAt(o.x + Math.sin(a) * 120, o.y - 16, o.z + Math.cos(a) * 120);
    if (G.onFoot) { G.me.x = V.mx; G.me.z = V.mz; } else if (G.car) G.car.v = 0;
    if (V.t >= T || V.skip) { V.on = null; V.skip = 0; G.snapCam = true; try { document.removeEventListener("keydown", V.sk, true); document.removeEventListener("pointerdown", V.sk, true); } catch (e) {} } return true; }
  if ((V.ck -= dt) > 0) return false; V.ck = 0.5; const px = G.onFoot ? G.me.x : G.car.x, pz = G.onFoot ? G.me.z : G.car.z, still = G.onFoot || Math.abs(G.car.v || 0) < 1;
  for (const o of V.spots) { const d = Math.hypot(px - o.x, pz - o.z); if (d > 15) { V.away[o.id] = 1; continue; } if (d < o.r && still && V.away[o.id] !== 0 && !G.inside && !(typeof TX !== "undefined" && TX.on)) {
      V.away[o.id] = 0; V.on = o; V.t = 0; V.skip = 0; V.p0 = camera.position.clone(); V.mx = G.me.x; V.mz = G.me.z; V.a0 = Math.atan2(o.x - camera.position.x, o.z - camera.position.z);
      V.sk = () => { if (V.t > 1) V.skip = 1; }; try { document.addEventListener("keydown", V.sk, true); document.addEventListener("pointerdown", V.sk, true); } catch (e) {}
      try { help("<b>Point de vue · " + o.n + "</b> · Toute l'île sous tes yeux.", 6); stat("point-de-vue"); stat("point-de-vue-" + o.id); if (P && P.vpDay !== P.day + ":" + o.id) { P.vpDay = P.day + ":" + o.id; addXP(80); } } catch (e) {} return true; } }
  return false; } /* V310.211e (bug 14) : points de vue */
function updateCamera(dt, follow) { if (vpTick(dt)) return; updateCamera0(dt, follow);""")
open(p, "w", encoding="utf-8").write(s); print("211e ok")
# textes (en, puis es, pt, de, ru depuis l'anglais)
import json, os
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"Point de vue": "Viewpoint", "Sommet": "Summit", "Belvédère": "Lookout", "Toute l'île sous tes yeux.": "The whole island at your feet.", "Belvédère · sommet en 4×4 ou moto-cross": "Lookout · summit by 4×4 or dirt bike"}
TR = {"es": {"Viewpoint": "Mirador", "Summit": "Cumbre", "Lookout": "Mirador", "The whole island at your feet.": "Toda la isla a tus pies.", "Lookout · summit by 4×4 or dirt bike": "Mirador · cumbre en 4×4 o motocross", "Watchtower": "Torre de vigía", "Pine Heights": "Altos de Pinos", "Mount Constancy": "Monte Constancy", "Summit · Mount Constancy": "Cumbre · Monte Constancy"},
      "pt": {"Viewpoint": "Mirante", "Summit": "Cume", "Lookout": "Mirante", "The whole island at your feet.": "A ilha inteira aos seus pés.", "Lookout · summit by 4×4 or dirt bike": "Mirante · cume de 4×4 ou motocross", "Watchtower": "Torre de vigia", "Pine Heights": "Altos dos Pinheiros", "Mount Constancy": "Monte Constancy", "Summit · Mount Constancy": "Cume · Monte Constancy"},
      "de": {"Viewpoint": "Aussichtspunkt", "Summit": "Gipfel", "Lookout": "Aussichtspunkt", "The whole island at your feet.": "Die ganze Insel zu deinen Füßen.", "Lookout · summit by 4×4 or dirt bike": "Aussichtspunkt · Gipfel mit 4×4 oder Crossbike", "Watchtower": "Wachturm", "Pine Heights": "Kiefernhöhen", "Mount Constancy": "Mount Constancy", "Summit · Mount Constancy": "Gipfel · Mount Constancy"},
      "ru": {"Viewpoint": "Смотровая точка", "Summit": "Вершина", "Lookout": "Смотровая площадка", "The whole island at your feet.": "Весь остров у твоих ног.", "Lookout · summit by 4×4 or dirt bike": "Смотровая площадка · на вершину на внедорожнике или кроссовом мотоцикле", "Watchtower": "Сторожевая башня", "Pine Heights": "Сосновые высоты", "Mount Constancy": "Гора Констанси", "Summit · Mount Constancy": "Вершина · Гора Констанси"}}
def upd(f, m):
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0; ind = 1 if raw.startswith("{\n") else None
    for k, v in m.items():
        if k not in j: j[k] = v; n += 1
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=ind) if ind else json.dumps(j, ensure_ascii=False, separators=(",", ":"))); return n
print("textes", upd(os.path.join(d, "en.json"), EN), *[(L, upd(os.path.join(d, L + ".json"), m)) for L, m in TR.items()])
