#!/usr/bin/env python3
"""• Développeur · Parc : le parc des dinosaures deux fois plus grand (V310.323).
usage : python3 tools/patch_parc_agrandi.py index.html [assets/i18n]
Code du parc : tools/parc_agrandi.js. Témoin : ?parc2=0 rend l'ancien parc. Rejoué sur un parc déjà posé : le met à jour s'il est plus ancien, sinon « déjà posé ».
Ne touche ni au parking souterrain, ni au Constancy Rex, ni aux gestes."""
import sys, os, json, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(p)), "assets/i18n")
# textes neufs : fr -> en, puis en -> de, es, pt, ru (clés des quatre autres dictionnaires = texte anglais)
T = {
 "TERRITOIRE DES CARNIVORES": ("CARNIVORE TERRITORY", "REVIER DER FLEISCHFRESSER", "TERRITORIO DE LOS CARNÍVOROS", "TERRITÓRIO DOS CARNÍVOROS", "ТЕРРИТОРИЯ ХИЩНИКОВ"),
 "VALLÉE DES GÉANTS": ("VALLEY OF GIANTS", "TAL DER GIGANTEN", "VALLE DE LOS GIGANTES", "VALE DOS GIGANTES", "ДОЛИНА ГИГАНТОВ"),
 "ROUTE DU VISITEUR · DANGER": ("VISITOR ROAD · DANGER", "BESUCHERSTRASSE · GEFAHR", "RUTA DEL VISITANTE · PELIGRO", "ROTA DO VISITANTE · PERIGO", "ДОРОГА ПОСЕТИТЕЛЕЙ · ОПАСНО"),
 "ROUTE DU VISITEUR · HERBIVORES": ("VISITOR ROAD · HERBIVORES", "BESUCHERSTRASSE · PFLANZENFRESSER", "RUTA DEL VISITANTE · HERBÍVOROS", "ROTA DO VISITANTE · HERBÍVOROS", "ДОРОГА ПОСЕТИТЕЛЕЙ · ТРАВОЯДНЫЕ"),
 "CARNIVORES · #": ("CARNIVORES · #", "FLEISCHFRESSER · #", "CARNÍVOROS · #", "CARNÍVOROS · #", "ХИЩНИКИ · #"),
 "HERBIVORES · #": ("HERBIVORES · #", "PFLANZENFRESSER · #", "HERBÍVOROS · #", "HERBÍVOROS · #", "ТРАВОЯДНЫЕ · #"),
 "CARNOTAURES": ("CARNOTAURUS", "CARNOTAURUS", "CARNOTAUROS", "CARNOTAUROS", "КАРНОТАВРЫ"),
 "SPINOSAURES": ("SPINOSAURUS", "SPINOSAURUS", "ESPINOSAURIOS", "ESPINOSSAUROS", "СПИНОЗАВРЫ"),
 "DILOPHOSAURES": ("DILOPHOSAURUS", "DILOPHOSAURUS", "DILOFOSAURIOS", "DILOFOSSAUROS", "ДИЛОФОЗАВРЫ"),
 "MEUTE DE RAPTORS": ("RAPTOR PACK", "RAPTOREN-RUDEL", "MANADA DE RAPTORES", "BANDO DE RAPTORES", "СТАЯ РАПТОРОВ"),
 "BARYONYX": ("BARYONYX", "BARYONYX", "BARYONYX", "BARYONYX", "БАРИОНИКСЫ"),
 "BRACHIOSAURES": ("BRACHIOSAURUS", "BRACHIOSAURUS", "BRAQUIOSAURIOS", "BRAQUIOSSAUROS", "БРАХИОЗАВРЫ"),
 "TRICÉRATOPS": ("TRICERATOPS", "TRICERATOPS", "TRICERATOPS", "TRICERÁTOPOS", "ТРИЦЕРАТОПСЫ"),
 "STÉGOSAURES": ("STEGOSAURUS", "STEGOSAURUS", "ESTEGOSAURIOS", "ESTEGOSSAUROS", "СТЕГОЗАВРЫ"),
 "ANKYLOSAURES": ("ANKYLOSAURUS", "ANKYLOSAURUS", "ANQUILOSAURIOS", "ANQUILOSSAUROS", "АНКИЛОЗАВРЫ"),
 "PARASAUROLOPHUS": ("PARASAUROLOPHUS", "PARASAUROLOPHUS", "PARASAUROLOPHUS", "PARASSAUROLOFOS", "ПАРАЗАУРОЛОФЫ"),
 "IGUANODONS": ("IGUANODON", "IGUANODON", "IGUANODONTES", "IGUANODONTES", "ИГУАНОДОНЫ")}
def dic():
    if not os.path.isdir(I): print("dictionnaires absents :", I); return
    for n, lg in enumerate(["en", "de", "es", "pt", "ru"]):
        f = os.path.join(I, lg + ".json")
        if not os.path.exists(f): print("absent :", f); continue
        raw = open(f, encoding="utf-8").read(); d = json.loads(raw); k = 0
        for fr, tr in T.items():
            key = fr if lg == "en" else tr[0]
            if key not in d: d[key] = tr[n]; k += 1
        if k:  # même mise en forme que le fichier d'origine
            m = re.match(r"\{\n( +)", raw); t = json.dumps(d, ensure_ascii=False, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=False, separators=(",", ":"))
            open(f, "w", encoding="utf-8").write(t + ("\n" if raw.endswith("\n") else ""))
        print(lg, ":", k, "textes ajoutés")
s = open(p, encoding="utf-8").read()
if "const PK2 = {" in s:  # déjà posé : le module est remis à la version de tools/parc_agrandi.js s'il est plus ancien
    J = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parc_agrandi.js"), encoding="utf-8").read(); a = s.index(J[:60]); e = "try { window.__PK2 = () => PK2; } catch (e) {}\n"; b = s.index(e, a) + len(e); o = s
    s = s[:a] + J + s[b:]; q = "* (PK2.on ? 0.5 : 1) }); }"; assert s.count(q) <= 1
    s = s.replace(q, "* (PK2.on ? 0.5 : 1) }); if (PK2.on) m.userData.noSolid = true; /* une Jeep roule : pas de mur invisible à son point de départ */ }")
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("mis à jour :" if s != o else "déjà posé :", p); dic(); sys.exit(0)
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "parc_agrandi.js"), encoding="utf-8").read()
# 1. le module, juste avant la boucle du safari
rep("const SAFARI = { jeeps: [] };\n", JS + "const SAFARI = { jeeps: [] };\n")
# 2. rien ne pousse sur la route du visiteur ni dans les enclos neufs (mêmes tirages, le reste du décor ne bouge pas)
rep('const q = r(); if (q < 0.45) jpalm(x, z, r, h - 0.1, q < 0.18);', 'const q = r(); if (PK2.on && pk2Busy(x, z)) { pk2Burn(r, q); continue; } /* V310.323 */ if (q < 0.45) jpalm(x, z, r, h - 0.1, q < 0.18);')
rep('if (POI_EXCL.some(([ex, ez, er]) => Math.hypot(x - ex, z - ez) < er)) continue; if (!ok(x, z, h)) continue;', 'if (POI_EXCL.some(([ex, ez, er]) => Math.hypot(x - ex, z - ez) < er) || pk2Busy(x, z)) continue; if (!ok(x, z, h)) continue;')
rep('function grassBlocked(x, z) { if (pkgHole(x, z, 1.2)) return true;', 'function grassBlocked(x, z) { if (pkgHole(x, z, 1.2)) return true; if (pk2Rd(x, z) < 4.6) return true; /* V310.323 */')
# 3. carnivores à l'ouest (enclos 0), herbivores à l'est (enclos 1)
rep("(/^(anky|styraco)/.test(k0) ? 0 : 2) : ci, sp, sc])", "(/^(anky|styraco)/.test(k0) ? 0 : 2) : ci, sp, sc]).map(d => PK2.on && d[1] < 2 ? [d[0], 1 - d[1], d[2], d[3]] : d) /* V310.323 : les T-rex à l'ouest, loin des diplodocus */")
rep("const [cx, cz, cr] = clear[ci]; JUNGLE.sauro.push(", "const [cx, cz, cr] = clear[PK2.on && ci === 0 ? 1 : ci]; JUNGLE.sauro.push(")
rep("{ const [cx, cz, cr] = JUNGLE.clear[1], a = Math.atan2(JW.hub[1] - cz", "{ const [cx, cz, cr] = JUNGLE.clear[PK2.on ? 0 : 1], a = Math.atan2(JW.hub[1] - cz")
rep("{ const [cx, cz, cr] = JUNGLE.clear[0], g = makeSauropod(0x6d7558);", "{ const [cx, cz, cr] = JUNGLE.clear[PK2.on ? 1 : 0], g = makeSauropod(0x6d7558);")
rep("    if (ci === 0) { const tx = Math.cos(ga + Math.PI / 2)", "    if (ci === (PK2.on ? 1 : 0)) { const tx = Math.cos(ga + Math.PI / 2)")
# 4. les enclos neufs, la route, les portails et la volière solide, dès que les clôtures d'origine sont posées
rep("await bwSlice(); buildJFence(clear.concat([[JG.lag[0], JG.lag[1], JG.lag[2] * 1.05]]));", "await bwSlice(); buildJFence(clear.concat([[JG.lag[0], JG.lag[1], JG.lag[2] * 1.05]])); await bwSlice(); try { pk2Build(); } catch (e) { console.warn(\"parc agrandi\", e); } /* V310.323 */")
rep("  const ok = pts.map(([x, z]) => (G0 ? Math.hypot(x - G0[0], z - G0[1]) > 17", "  if (PK2.on) pk2Wall(pts); /* V310.323 : l'enceinte du parc deux fois plus grand */\n  const ok = pts.map(([x, z]) => (G0 ? Math.hypot(x - G0[0], z - G0[1]) > 17")
# 5. moins de dessins, même image : néons, arceaux des coupoles et bannières fusionnés
rep("const mat = new THREE.MeshBasicMaterial({ color: col, fog: false }); [ptsT, ptsB].forEach((pts, j) =>", "const mat = PK2.on ? { color: new THREE.Color() } : new THREE.MeshBasicMaterial({ color: col, fog: false }); if (PK2.on) pk2Neon(ptsT, ptsB, N2, col); else [ptsT, ptsB].forEach((pts, j) =>")
rep("rib.rotateX(Math.PI / 2); scene.add(rib); }", "rib.rotateX(Math.PI / 2); if (PK2.on) addGeo(steel, rib.geometry, x, y + 2.5, z, rib.rotation.y, 1, 1, 1, rib.rotation.x, rib.rotation.z); else scene.add(rib); }")
rep("b.rotation.y = hd + Math.PI / 2; scene.add(b); }", "b.rotation.y = hd + Math.PI / 2; if (PK2.on) addGeo(banner, b.geometry, b.position.x, b.position.y, b.position.z, b.rotation.y); else scene.add(b); }")
# 6. les Jeeps suivent la route du visiteur, les réverbères du parking s'en écartent
rep("  SAFARI.loop = loop; SAFARI.WP = WP;", "  SAFARI.loop = PK2.on ? pk2Loop() : loop; SAFARI.WP = WP;")
rep("SAFARI.jeeps.push({ m, u: k / 3, sp: 0.0045 + k * 0.0006 });", "SAFARI.jeeps.push({ m, u: k / 3, sp: (0.0045 + k * 0.0006) * (PK2.on ? 0.5 : 1) }); if (PK2.on) m.userData.noSolid = true; /* une Jeep roule : pas de mur invisible à son point de départ */")
rep("j.m.position.set(x, Math.max(0.6, jgH(x, z)) + 0.05, z);", "j.m.position.set(x, PK2.on ? landH(x, z) + 0.13 : Math.max(0.6, jgH(x, z)) + 0.05, z);")
rep("if (isWater(x, z) || GH(x, z) < 0.4) return false; for (const [dx, dz] of [[0, 0], [1.3, 2.4]", "if (isWater(x, z) || GH(x, z) < 0.4 || pk2Rd(x, z) < 7.5) return false; for (const [dx, dz] of [[0, 0], [1.3, 2.4]")
# 7. à chaque image : les troupeaux, les lumières, la pente sous chaque dinosaure
rep("  JUNGLE.sauro.forEach(d => { d.g.visible = near; if (!near) return; d.a += d.s * dt;", "  try { pk2Tick(dt, near); } catch (e) { if (!PK2.err) { PK2.err = 1; console.warn(\"parc agrandi\", e); } }\n  JUNGLE.sauro.forEach(d => { d.g.visible = near; if (!near) return; d.a += d.s * dt;")
rep("n.rotation.y = Math.sin(T * 1.1 + d.ph - i * 0.4) * 0.07; }); });", "n.rotation.y = Math.sin(T * 1.1 + d.ph - i * 0.4) * 0.07; }); pk2Tilt(d, d.ph * 8 | 0); });")
rep("notify(\"gold\", \"<b>Attention, danger.</b> Garde tes distances avec les géants. On regarde, on ne touche pas.\", 5); } } d.g.rotation.y = -d.a + (d.s > 0 ? 0 : Math.PI); });", "notify(\"gold\", \"<b>Attention, danger.</b> Garde tes distances avec les géants. On regarde, on ne touche pas.\", 5); } } d.g.rotation.y = -d.a + (d.s > 0 ? 0 : Math.PI); pk2Tilt(d, d.callT | 0); });")
# 8. la carte montre la route du visiteur, la voiture y roule comme sur une route
rep("(c.z < -1500 && nearJT(c.x, c.z) < 6.5)));", "(c.z < -1500 && (nearJT(c.x, c.z) < 6.5 || pk2Rd(c.x, c.z) < 4.2))));")
rep("    (JUNGLE.fence || []).forEach(([fx, fz, R]) => { g.fillStyle = \"rgba(170,210,120,.35)\";", "    if (PK2.on) PK2.R.forEach(R => { g.beginPath(); R.forEach(([x, z], i) => i ? g.lineTo(MO + x, MO + z) : g.moveTo(MO + x, MO + z)); g.strokeStyle = \"#d9cdb2\"; g.lineWidth = 7; g.stroke(); }); /* V310.323 */\n    (JUNGLE.fence || []).forEach(([fx, fz, R]) => { g.fillStyle = \"rgba(170,210,120,.35)\";")
rep("JUNGLE.sauro.forEach(d => { d.g.visible = near; if", "JUNGLE.sauro.forEach(d => { d.g.visible = near && !pk2Far(d); if")
rep("if (d.esc) return; d.g.visible = near; if", "if (d.esc) return; d.g.visible = near && !pk2Far(d); if")
rep("(z - JG.cz) / JG.rz) < 1) return \"Jungle · Constancy Park\";", "(z - JG.cz) / JG.rz) < 1 || (PK2.on && z < -2620 && pk2In(x, z))) return \"Jungle · Constancy Park\";")
open(p, "w", encoding="utf-8").write(s); print("parc agrandi posé :", p); dic()
