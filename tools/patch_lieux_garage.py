# V310.323 · • Développeur · Lieux · LE GARAGE OÙ L'ON ENTRE (Thomas, File du jeu LB1 : « Il faut vraiment faire des garages dans chacun… on a l'appartement et on a une autre porte qui nous mène au garage, avec tous nos véhicules »)
#   Dessins : 0 de plus en ville, la pièce existe seulement quand on est dedans · Coupure : ?garage=0
# usage : python3 tools/patch_lieux_garage.py index.html assets/i18n   · fichiers lus : tools/lieux_garage.js, tools/lieux_garage_textes.json · modèles : assets/3d/lieux_etabli.glb, assets/3d/lieux_ratelier.glb
import sys, os, json
p = sys.argv[1]; i18n = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"; s = open(p, encoding="utf-8").read(); here = os.path.dirname(os.path.abspath(__file__))
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
if "const GAR = {" in s: print("garage : déjà posé")
else:
    js = open(os.path.join(here, "lieux_garage.js"), encoding="utf-8").read().rstrip("\n")
    rep("function buildAptExteriors() { if (APTX.built", js + "\nfunction buildAptExteriors() { if (APTX.built")
    rep("setTimeout(() => { try { buildAptExteriors(); } catch (e) {} }, 3000);", "setTimeout(() => { try { buildAptExteriors(); } catch (e) {} try { garKiosks(); } catch (e) { console.warn(\"garage\", e); } }, 3000);")
    # dedans : la pièce vit, les murs arrêtent, la caméra reste entre les murs, le plan remplace la carte
    rep('function checkInterior() {\n  if (G.inside === "apt") return;', 'function checkInterior() {\n  if (G.inside === "gar") { garTick(); return; } if (GAR.g) garFree();\n  if (G.inside === "apt") return;')
    rep('  else if (G.inside === "apt") { if (APTW.on) aptCollide(me); }', '  else if (G.inside === "gar") garCollide(me);\n  else if (G.inside === "apt") { if (APTW.on) aptCollide(me); }')
    rep("if (vpTick(dt)) { xwsOff(); vinHide(); return; } updateCamera0(dt, follow); xwsOff();", "if (garCine(dt) || vpTick(dt)) { xwsOff(); vinHide(); return; } updateCamera0(dt, follow); garClamp(); xwsOff();")
    rep('  if (G.inside === "home") return drawHomePlan();', '  if (G.inside === "gar") return garPlan();\n  if (G.inside === "home") return drawHomePlan();')
    rep('try { if (G.inside === "home") return LM.home;', 'try { if (G.inside === "gar") return garDoor(GAR.home); if (G.inside === "home") return LM.home;')
    rep("if (camera.far !== want2", "if (G.inside === \"gar\") want2 = 95; /* rien de la ville n'est dessiné derrière les murs du garage */ if (camera.far !== want2")
    # monter : le même bouton que dans la rue
    rep("function nearestRide() {\n", 'function nearestRide() {\n  if (G.inside === "gar") return garNear();\n')
    rep('function toggleCar() {\n  if (G.mode !== "play" || G.entering || G.saut) return;\n', 'function toggleCar() {\n  if (G.mode !== "play" || G.entering || G.saut) return;\n  if (G.inside === "gar") { garDrive(); return; }\n')
    # dehors : devant le rideau, à pied ou en voiture · l'ancien menu du téléphone ne s'ouvre plus tout seul devant le garage
    rep("try { aptDoorCheck(); } catch (e) {} }", "try { aptDoorCheck(); } catch (e) {} try { garOutside(dt); } catch (e) {} }")
    rep("  if (d < 7 && slow && !GARAGE.cool && ((P.cars || []).length > 1", "  if (!(GAR.on && GAR.L.length) && d < 7 && slow && !GARAGE.cool && ((P.cars || []).length > 1")
    rep("function aptDoorCheck() {", "function aptDoorCheck() { garVis();")
    # la deuxième porte chez soi
    rep('else if (at(HZN.exit) < 1.4) z = "exit";\n    if (z && z !== G.lastZone) { G.lastZone = z; if (z === "exit") leaveHome(); else missionCard("Dormir"', 'else if (at(HZN.exit) < 1.4) z = "exit"; else if (GAR.on) { garStudio(); if (garStudioAt(me)) z = "gar"; }\n    if (z && z !== G.lastZone) { G.lastZone = z; if (z === "gar") garEnter("studio", "home"); else if (z === "exit") leaveHome(); else missionCard("Dormir"')
    rep("    // terrasse de l'appartement vue mer (au-dessus de la grande plage) : dalle", "    garAptDoor(a, g, S);\n    // terrasse de l'appartement vue mer (au-dessus de la grande plage) : dalle")
    rep("  if (Math.hypot(lx - (W / 2 - 0.5), lz + 1.2) < 0.75) { if (!A.cool) leaveApt(); } else A.cool = 0; }", "  if (Math.hypot(lx - (W / 2 - 0.5), lz + 1.2) < 0.75) { if (!A.cool) leaveApt(); } else A.cool = 0; garAptAt(A, lx, lz); }")
    open(p, "w", encoding="utf-8").write(s); print("garage posé")
T = json.load(open(os.path.join(here, "lieux_garage_textes.json"), encoding="utf-8"))
for lg in ("en", "de", "es", "pt", "ru"):
    f = os.path.join(i18n, lg + ".json"); raw = open(f, encoding="utf-8").read(); d = json.loads(raw); n = 0
    for k, v in T.items():
        if k not in d: d[k] = v[lg]; n += 1
    if n:
        ind = None if raw.count("\n") < 5 else 1 if '\n "' in raw else 2
        sep = (",", ":") if ind is None and '": "' not in raw[:400] else None
        open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if raw.endswith("\n") else "")); print(lg, "+", n)
