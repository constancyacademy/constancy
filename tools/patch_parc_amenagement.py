#!/usr/bin/env python3
"""• Développeur · Parc : parc des dinosaures réaménagé (V310.324, Thomas, 24.12.2026 10h30).
usage : python3 tools/patch_parc_amenagement.py index.html [assets/i18n]
À poser après patch_parc_agrandi.py puis patch_parc_dinos2.py. Code : tools/parc_amenagement_plan.js (plan) et tools/parc_amenagement.js (constructions).
Modèles : assets/3d/pd1_hotel, manege, russes, guichet et oeuf (.glb). Remplace le lot PD1 du • Graphiste · Modèles 3D : ne pas poser les deux.
Témoin : ?amenage=0 rend les 17 enclos ronds, sans attraction. Rejoué sur un parc déjà aménagé : met à jour le code, sinon « déjà posé »."""
import sys, os, json, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"; I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(p)), "assets/i18n"); D = os.path.dirname(os.path.abspath(__file__))
# textes neufs : fr -> en, de, es, pt, ru (clés des quatre autres dictionnaires = texte anglais)
T = {
 "PLACE DES EXPLORATEURS": ("EXPLORERS' SQUARE", "PLATZ DER ENTDECKER", "PLAZA DE LOS EXPLORADORES", "PRAÇA DOS EXPLORADORES", "ПЛОЩАДЬ ИССЛЕДОВАТЕЛЕЙ"),
 "MANÈGE · CHAISES VOLANTES": ("CAROUSEL · SWING RIDE", "KARUSSELL · KETTENFLIEGER", "TIOVIVO · SILLAS VOLADORAS", "CARROSSEL · CADEIRAS VOADORAS", "КАРУСЕЛЬ · ЦЕПОЧНАЯ КАРУСЕЛЬ"),
 "GRANDE ROUE": ("FERRIS WHEEL", "RIESENRAD", "NORIA GIGANTE", "RODA-GIGANTE", "КОЛЕСО ОБОЗРЕНИЯ"),
 "VUE SUR TOUT LE PARC": ("VIEW OVER THE WHOLE PARK", "BLICK ÜBER DEN GANZEN PARK", "VISTA DE TODO EL PARQUE", "VISTA DE TODO O PARQUE", "ВИД НА ВЕСЬ ПАРК"),
 "VOLCAN EXPRESS": ("VOLCANO EXPRESS", "VULKAN-EXPRESS", "VOLCÁN EXPRESS", "VULCÃO EXPRESS", "ВУЛКАН-ЭКСПРЕСС"),
 "DESCENTE EN BATEAU": ("LOG FLUME RIDE", "WILDWASSERBAHN", "DESCENSO EN BARCA", "DESCIDA DE BARCO", "СПУСК НА ЛОДКЕ"),
 "MONTAGNES RUSSES": ("ROLLER COASTER", "ACHTERBAHN", "MONTAÑA RUSA", "MONTANHA-RUSSA", "АМЕРИКАНСКИЕ ГОРКИ"),
 "SENSATIONS FORTES": ("BIG THRILLS", "NERVENKITZEL", "EMOCIONES FUERTES", "EMOÇÕES FORTES", "ОСТРЫЕ ОЩУЩЕНИЯ"),
 "ARÈNE DE LA LAGUNE": ("LAGOON ARENA", "LAGUNEN-ARENA", "ARENA DE LA LAGUNA", "ARENA DA LAGOA", "АРЕНА У ЛАГУНЫ"),
 "LE BAIN DES GÉANTS": ("BATH OF THE GIANTS", "DAS BAD DER GIGANTEN", "EL BAÑO DE LOS GIGANTES", "O BANHO DOS GIGANTES", "КУПАНИЕ ГИГАНТОВ"),
 "HÔTEL DU PARC": ("PARK HOTEL", "PARKHOTEL", "HOTEL DEL PARQUE", "HOTEL DO PARQUE", "ОТЕЛЬ ПАРКА"),
 "BIENVENUE": ("WELCOME", "WILLKOMMEN", "BIENVENIDOS", "BEM-VINDOS", "ДОБРО ПОЖАЛОВАТЬ"),
 "HÔTEL DE LA CANOPÉE": ("CANOPY HOTEL", "BAUMKRONEN-HOTEL", "HOTEL DEL DOSEL", "HOTEL DO DOSSEL", "ОТЕЛЬ «КРОНЫ»"),
 "VUE SUR LA LAGUNE": ("LAGOON VIEW", "BLICK AUF DIE LAGUNE", "VISTA A LA LAGUNA", "VISTA PARA A LAGOA", "ВИД НА ЛАГУНУ"),
 "LODGES DE LA JUNGLE": ("JUNGLE LODGES", "DSCHUNGEL-LODGES", "CABAÑAS DE LA JUNGLA", "CABANAS DA SELVA", "ДОМИКИ В ДЖУНГЛЯХ"),
 "DORMIR PRÈS DES DINOSAURES": ("SLEEP NEAR THE DINOSAURS", "SCHLAFEN BEI DEN DINOSAURIERN", "DORMIR JUNTO A LOS DINOSAURIOS", "DORMIR PERTO DOS DINOSSAUROS", "НОЧЬ РЯДОМ С ДИНОЗАВРАМИ"),
 "ENVOL DES PTÉRANODONS": ("PTERANODON FLIGHT", "FLUG DER PTERANODONS", "VUELO DE LOS PTERANODONES", "VOO DOS PTERANODONTES", "ПОЛЁТ ПТЕРАНОДОНОВ"),
 "CHAISES VOLANTES": ("SWING RIDE", "KETTENFLIEGER", "SILLAS VOLADORAS", "CADEIRAS VOADORAS", "ЦЕПОЧНАЯ КАРУСЕЛЬ"),
 "GRAND MANÈGE": ("GRAND CAROUSEL", "GROSSES KARUSSELL", "GRAN TIOVIVO", "GRANDE CARROSSEL", "БОЛЬШАЯ КАРУСЕЛЬ"),
 "POUR PETITS ET GRANDS": ("FOR ALL AGES", "FÜR GROSS UND KLEIN", "PARA TODAS LAS EDADES", "PARA TODAS AS IDADES", "ДЛЯ ВСЕХ ВОЗРАСТОВ"),
 "BOISSONS": ("DRINKS", "GETRÄNKE", "BEBIDAS", "BEBIDAS", "НАПИТКИ"),
 "BIEN FRAÎCHES": ("ICE COLD", "EISKALT", "BIEN FRÍAS", "BEM GELADAS", "ХОЛОДНЫЕ"),
 "GLACES": ("ICE CREAM", "EIS", "HELADOS", "SORVETES", "МОРОЖЕНОЕ"),
 "FAITES SUR PLACE": ("MADE RIGHT HERE", "FRISCH GEMACHT", "HECHOS AQUÍ", "FEITOS AQUI", "СВЕЖЕЕ"),
 "SOUVENIRS": ("GIFT SHOP", "SOUVENIRS", "RECUERDOS", "LEMBRANÇAS", "СУВЕНИРЫ"),
 "PELUCHES ET T-SHIRTS": ("PLUSHIES AND T-SHIRTS", "PLÜSCHTIERE UND T-SHIRTS", "PELUCHES Y CAMISETAS", "PELÚCIAS E CAMISETAS", "ИГРУШКИ И ФУТБОЛКИ"),
 "POP-CORN": ("POPCORN", "POPCORN", "PALOMITAS", "PIPOCA", "ПОПКОРН"),
 "SUCRÉ OU SALÉ": ("SWEET OR SALTY", "SÜSS ODER SALZIG", "DULCES O SALADAS", "DOCE OU SALGADA", "СЛАДКИЙ ИЛИ СОЛЁНЫЙ"),
 "DINO RESORT": ("DINO RESORT", "DINO RESORT", "DINO RESORT", "DINO RESORT", "DINO RESORT"),
 "ENTRÉE PAR LA RAMPE": ("ENTRANCE UP THE RAMP", "EINGANG ÜBER DIE RAMPE", "ENTRADA POR LA RAMPA", "ENTRADA PELA RAMPA", "ВХОД ПО ПАНДУСУ")}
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
rd = lambda n: open(os.path.join(D, n), encoding="utf-8").read()
s = open(p, encoding="utf-8").read(); o = s; PL, JS = rd("parc_amenagement_plan.js"), rd("parc_amenagement.js"); EP, EJ = "/* fin du plan du parc */\n", "/* fin de l'aménagement du parc */\n"
assert "const PK2 = {" in s and "const PD2 = {" in s, "Poser d'abord patch_parc_agrandi.py puis patch_parc_dinos2.py"
if "const PKA = {" in s:  # déjà posé : les deux modules sont remis à la version du dossier tools
    if JS[:60] not in s: s = s.replace("const SAFARI = { jeeps: [] };\n", JS + EJ + "const SAFARI = { jeeps: [] };\n")  # patch_parc_dinos2.py rejoué : il remet son module jusqu'à SAFARI
    for J, E in ((PL, EP), (JS, EJ)):
        a = s.index(J[:60]); b = s.index(E, a) + len(E); s = s[:a] + J + E + s[b:]
    if s != o: open(p, "w", encoding="utf-8").write(s)
    print("mis à jour :" if s != o else "déjà posé :", p); dic(); sys.exit(0)
assert "pk2Pen" in s, "Relancer patch_parc_agrandi.py : son module est d'avant l'aménagement"
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:140]); s = s.replace(a, b)
# 1. le plan, dès le début (le sol le lit), et les constructions, après le module du parc
a = "/* clairières des enclos (connues avant la construction du parc, pour que l'enceinte les englobe) */\n"; rep(a, a + PL + EP)
rep("const SAFARI = { jeeps: [] };\n", JS + EJ + "const SAFARI = { jeeps: [] };\n")
# 2. les places sont planes, avec une pente douce autour, et rien n'y pousse
rep("function landH(x, z) { const h = landH0(x, z); return CONT.on ? Math.max(h, fillH(x, z)) : h; }", "function landH(x, z) { let h = landH0(x, z); if (CONT.on) h = Math.max(h, fillH(x, z)); return z < -2580 && z > -3240 ? pkaH(x, z, h) : h; /* V310.324 : places du parc */ }")
rep("z = JG.cz + (r() - 0.5) * JG.rz * 2, h = jgH(x, z); if (h < 1 || jgMask(x, z) > 0.9 || !free(x, z) || mtnH(x, z) > h) continue;", "z = JG.cz + (r() - 0.5) * JG.rz * 2, hj = jgH(x, z), h = pkaH(x, z, hj); if (hj < 1 || jgMask(x, z) > 0.9 || !free(x, z) || mtnH(x, z) > hj) continue;")
rep("if (pk2Rd(x, z) < 4.6) return true; /* V310.323 */", "if (pk2Rd(x, z) < 4.6) return true; /* V310.323 */ if (PKA.on && z < -2600 && z > -3220 && (pkaTe(x, z) < 0.6 || pkaAl(x, z) < 0.6)) return true; /* V310.324 */")
# 3. les clôtures d'origine prennent leur forme : grillage chez les carnivores, clôture basse chez les herbivores
rep("clear.forEach(([cx, cz, cr], ci) => { const R = cr + 4, n = Math.max(24, Math.round(2 * Math.PI * R / 9)); JUNGLE.fence.push([cx, cz, R]); let prev = null;",
    "clear.forEach(([cx, cz, cr], ci) => { const R = cr + 4, n = Math.max(24, Math.round(2 * Math.PI * R / 9)), FS = PK2.on ? pkaC(ci, cx, cz, cr) : null; if (!FS) JUNGLE.fence.push([cx, cz, R]); let prev = null; if (FS) pkaFence(ci, cx, cz, FS, NEONC[ci % NEONC.length], signM, sign); /* V310.324 */")
rep("{ // néons Vice City sur le haut et le bas de la clôture", "if (!FS) { // néons Vice City sur le haut et le bas de la clôture")
rep("    for (let k = 0; k <= n; k++) { const a = k / n * Math.PI * 2, px = cx + Math.cos(a) * R, pz = cz + Math.sin(a) * R, py = GH(px, pz);\n      if (k < n) { addGeo(postM", "    if (!FS) for (let k = 0; k <= n; k++) { const a = k / n * Math.PI * 2, px = cx + Math.cos(a) * R, pz = cz + Math.sin(a) * R, py = GH(px, pz);\n      if (k < n) { addGeo(postM")
rep("const a = ci * 1.3 + k * Math.PI, x = cx + Math.cos(a) * (cr + 10), z = cz + Math.sin(a) * (cr + 10), y", "const a = ci * 1.3 + k * Math.PI, fs = pkaC(ci, cx, cz, cr), rt = fs ? fs(a) + 6 : cr + 10, x = cx + Math.cos(a) * rt, z = cz + Math.sin(a) * rt, y")
# 4. la clôture arrête la voiture et le piéton là où on la voit
rep("JUNGLE.fence.forEach(([fx, fz, R]) => { const dd = Math.hypot(o.x - fx, o.z - fz); if (dd < R + 1.4 && dd > 0.01) {", "JUNGLE.fence.forEach(([fx, fz, R, F]) => { const dd = Math.hypot(o.x - fx, o.z - fz); if (F && dd < R + 1.4) R = F(Math.atan2(o.z - fz, o.x - fx)); if (dd < R + 1.4 && dd > 0.01) {")
# 5. la carte : enclos à leur forme, places et allées
rep('(JUNGLE.fence || []).forEach(([fx, fz, R]) => { g.fillStyle = "rgba(170,210,120,.35)"; g.beginPath(); g.arc(MO + fx, MO + fz, R, 0, 6.283); g.fill();', 'try { pkaMap(g, MO); } catch (e) {} (JUNGLE.fence || []).forEach(([fx, fz, R, F]) => { g.fillStyle = "rgba(170,210,120,.35)"; g.beginPath(); if (F) { for (let k = 0; k < 60; k++) { const a = k / 30 * Math.PI, q = F(a); g.lineTo(MO + fx + Math.cos(a) * q, MO + fz + Math.sin(a) * q); } g.closePath(); } else g.arc(MO + fx, MO + fz, R, 0, 6.283); g.fill();')
# 6. construction et vie
rep('catch (e) { console.warn("parc agrandi", e); } /* V310.323 */\n', 'catch (e) { console.warn("parc agrandi", e); } /* V310.323 */ await bwSlice(); try { pkaBuild(); } catch (e) { console.warn("parc aménagé", e); } /* V310.324 */\n')
rep('  try { pk2Tick(dt, near); } catch (e)', '  try { pkaTick(dt); } catch (e) { if (!PKAX.err) { PKAX.err = 1; console.warn("parc aménagé", e); } }\n  try { pk2Tick(dt, near); } catch (e)')
open(p, "w", encoding="utf-8").write(s); print("posé :", p); dic()
