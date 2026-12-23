# V310.322 · Défauts du validé (oui de Thomas du 23.12.2026 à 10h04 au point D, ordre du • Planificateur) · base V310.321, GAME_V inchangé
#   L1k · Carte 3D noire de nuit quand on l'ouvre depuis un intérieur (Gameplay · Jour 1 à 14:31, prouvé par le • Testeur le 23.12 à 11h23)
#     Avant : la lumière douce des intérieurs (soleil × 0,18, ambiance 0,32) restait active pendant la carte, puis la nuit de la carte la divisait encore par 2 : îles noires.
#     Après : pendant la carte, la lumière est celle du dehors, que le joueur l'ouvre de chez lui, de la salle de sport, du club, d'un appartement ou de la rue.
#     La pièce elle-même ne change pas : dès que la carte se ferme, la lumière douce revient.
#   Bonhomme de neige percuté (carrés blancs), avion au sol qui traversait les immeubles (L1m) et dictionnaire qui suit la version sur constancy.fr (L1f, point a) : voir plus bas.
# usage : python3 tools/patch_v310_322_defauts.py index.html
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# L1k
rep('if (G.inside) { sun.intensity *= 0.18; hemi.intensity = 0.32 + day * 0.12; }',
    'if (G.inside && !G.map3d) { sun.intensity *= 0.18; hemi.intensity = 0.32 + day * 0.12; } /* V310.322 (L1k) : pas pendant la carte 3D, qui montre le dehors (elle était noire la nuit, ouverte depuis un intérieur) */')

# L1k, suite (• Testeur, 23.12 à 15h40) : ouverte depuis la salle de sport ou l'appartement, la carte 3D ne montrait que la mer : ces pièces sont bâties loin de la ville
#   (x = 3000). La carte vise maintenant le lieu par où le joueur est entré (faisceau, centrage, bouton « Ma position »). La fermeture revient toujours au joueur.
rep('const target = () => G.onFoot ? G.me : G.car;',
    'const target = () => G.onFoot ? G.me : G.car;\n/* V310.322 (L1k) : sur la carte 3D, un joueur dans une pièce est montré à la porte par où il est entré (les pièces sont bâties hors de la ville) */\nfunction m3Me() { const p = target(); if (!G.inside || !G.onFoot) return p; try { if (G.inside === "home") return LM.home; if (G.inside === true) return LM.gym; if (G.inside === "club" && CLUB.x != null) return CLUB; } catch (e) {} return p; }')
rep('const o = target(); M3.x = o.x; M3.z = o.z; M3.d = 560;', 'const o = m3Me(); M3.x = o.x; M3.z = o.z; M3.d = 560;')
rep('on("m3me", () => { const p = target(); M3.goX = p.x; M3.goZ = p.z; });', 'on("m3me", () => { const p = m3Me(); M3.goX = p.x; M3.goZ = p.z; });')
rep('const o = target(), sc = Math.min(M3.d, 1500) / 600; M3.beams[0].position.set(o.x, GH(o.x, o.z), o.z);', 'const o = m3Me(), sc = Math.min(M3.d, 1500) / 600; M3.beams[0].position.set(o.x, GH(o.x, o.z), o.z);')

# Bonhomme de neige percuté : poudre au lieu de gros carrés blancs (signalé par le • Monteur, relayé par le • Directeur le 23.12 à 14h24)
#   XM.snow est un ShaderMaterial depuis la neige en shader : son « map » n'existe plus, la texture du flocon est dans XM.snowU.map.value.
#   Sans texture, les points et les lutins de l'éclat se dessinaient en carrés pleins. Comportement de la V310.307 en ligne retrouvé.
rep('map: XM.snow ? XM.snow.material.map : null,', 'map: XM.snow ? (XM.snow.material.map || XM.snowU.map.value) : null,')
rep('map: XM.snow ? XM.snow.material.map : glowTexture(),', 'map: XM.snow ? (XM.snow.material.map || XM.snowU.map.value) : glowTexture(),')

# L1m · Au sol, l'avion traversait les immeubles de Constancy Sud (Gameplay · Jour 2 à 12:24, prouvé 3 fois sur 3 par le • Testeur le 23.12 à 11h23)
#   Les 4 tests de collision sautaient l'avion « en vol » dès que son altitude dépassait 2 m. L'altitude est absolue et le sol de Constancy Sud est à 3 m :
#   un avion posé y comptait comme en vol. Le seuil se mesure maintenant au-dessus du sol (2 m), comme le fait déjà updatePlane pour savoir s'il vole.
#   En ville et sur la piste (sol à 0 m) rien ne change. En vol, rien ne change : l'avion survole toujours les tours.
rep('RIDES[G.ride.kind].plane && G.car.alt > 2)', 'RIDES[G.ride.kind].plane && G.car.alt > planeGround(G.car.x, G.car.z) + 2)', 4)

# L1f, point a · Sur constancy.fr, un joueur étranger (?lang=en) qui revient juste après une mise en ligne gardait l'ancien dictionnaire pendant
#   toute sa première partie (sw.js sert d'abord sa copie des fichiers de assets/, puis la rafraîchit pour la fois suivante) : les textes neufs
#   de la version sortaient en français. L'adresse du dictionnaire porte maintenant le numéro de version : l'ancienne copie n'est plus prise,
#   le bon fichier vient du réseau dès la première page, même avec l'ancien sw.js encore en place. sw.js n'est pas modifié.
#   Plateformes (zips) : adresse inchangée, elles n'ont pas de sw.js. GAME_V est déclaré quelques lignes plus haut pour être lisible à cet endroit.
import re
m = re.search(r'const GAME_V = "[^"]*"; /\* V310\.171 : version envoyée au tableau \(demande 4 de l\'expert\) \*/\n', s); assert m and s.count(m.group(0)) == 1
decl = m.group(0); s = s.replace(decl, "")
rep('if (LANG === "en") { try { document.documentElement.lang = LANG2 || "en"; } catch (e) {}\n  Promise.all([fetch("assets/i18n/en.json").then(r => r.json()), LANG2 ? fetch("assets/i18n/" + LANG2 + ".json").then(',
    decl + 'if (LANG === "en") { try { document.documentElement.lang = LANG2 || "en"; } catch (e) {} const IV = PORTAL ? "" : "?v=" + GAME_V; /* V310.322 (L1f, point a) : sur le site, le dictionnaire suit la version (l\'ancien sw.js servait sa vieille copie pendant toute la 1re partie après une mise en ligne) */\n  Promise.all([fetch("assets/i18n/en.json" + IV).then(r => r.json()), LANG2 ? fetch("assets/i18n/" + LANG2 + ".json" + IV).then(')
# « QUITTER » et « JUMELLES » (bouton des jumelles du parc et de la longue-vue) : les clés manquaient dans les dictionnaires, les mots restaient en français sur les plateformes (• Testeur, 23.12 15h39, bloquant pour CrazyGames) · « EXIT » existait déjà dans les 4 autres langues
import os as _os, json as _json
_dd = _os.path.join(_os.path.dirname(_os.path.abspath(p)), "assets", "i18n")
def _cle(nom, kv):
    f = _os.path.join(_dd, nom + ".json")
    if not _os.path.exists(f): return
    raw = open(f, encoding="utf-8").read(); j = _json.loads(raw); new = {k: v for k, v in kv.items() if k not in j}
    if not new: return
    b = raw.rstrip(); assert b.endswith("}")
    b = b[:-1].rstrip() + "".join("," + _json.dumps(k, ensure_ascii=False) + ":" + _json.dumps(v, ensure_ascii=False) for k, v in new.items()) + "}"
    j2 = _json.loads(b); assert all(j2[k] == v for k, v in new.items()) and len(j2) == len(j) + len(new); open(f, "w", encoding="utf-8").write(b)
_cle("en", {"QUITTER": "EXIT", "JUMELLES": "BINOCULARS"})
for _l, _v in {"de": "FERNGLAS", "es": "PRISMÁTICOS", "pt": "BINÓCULOS", "ru": "БИНОКЛЬ"}.items(): _cle(_l, {"BINOCULARS": _v})
open(p, "w", encoding="utf-8").write(s)
print("ok")
