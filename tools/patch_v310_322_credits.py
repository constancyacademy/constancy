# V310.322 · Crédits des modèles 3D sous licence CC-BY 3.0 (demande de Thomas du 23.12.2026 à 14h27, textes du • Réalisateur du 23.12 à 14h39) · base V310.321, GAME_V inchangé
#   La licence CC-BY 3.0 exige l'auteur, le lien de la licence et la mention des changements. CrazyGames fait certifier les droits au dépôt.
#   Écran Crédits (menu) : une seule ligne change.
#     Ajoutés : la moto (jamais créditée), la mention « compressés et redimensionnés », l'adresse de la licence en texte simple (pas de lien cliquable).
#     Retirés : le bus, les avions, l'hélicoptère et le petit avion de Vojtěch Balák, tous remplacés depuis par des modèles Tripo (bus le 17.11, note V273 · m_heli, m_plane_liner
#       et m_jet portent la signature Tripo · petit avion remplacé dans le commit 5e4a831 de la V310.13 : 584 triangles et 2 pièces nommées avant, 3 294 triangles d'une autre forme
#       après, vérifié par le • Réalisateur sur les deux fichiers décodés, le 23.12 à 15h00).
#   Dictionnaires (en, de, es, pt, ru) : la clé de l'ancienne ligne est remplacée par celle de la nouvelle, à la même place, rien d'autre ne bouge.
#   Le fichier assets/credits.txt (liste complète, licences MIT et OFL comprises) est un fichier du dépôt : mkportail.py copie tout le dossier assets dans chaque zip.
# usage : python3 tools/patch_v310_322_credits.py index.html   (les dictionnaires assets/i18n/*.json voisins sont mis à jour)
import sys, os, json, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

OLD_FR = "Ambulance, bus, avions, hélicoptère, voilier, mouette, chat : Poly by Google (CC-BY 3.0) · Camion de pompiers : Ivan Klus (CC-BY 3.0) · Petit avion : Vojtěch Balák (CC-BY 3.0) · Yacht : Alex Safayan (CC-BY 3.0) · Flamant rose : Хмара Сергей (CC-BY 3.0) · modèles via Poly Pizza."
NEW_FR = "Ambulance, moto, voilier, mouette, chat : Poly by Google (CC-BY 3.0) · Camion de pompiers : Ivan Klus (CC-BY 3.0) · Yacht : Alex Safayan (CC-BY 3.0) · Flamant rose : Хмара Сергей (CC-BY 3.0) · modèles via Poly Pizza, compressés et redimensionnés · creativecommons.org/licenses/by/3.0"
rep("    " + OLD_FR + "<br>\n", "    " + NEW_FR + "<br>\n")
open(p, "w", encoding="utf-8").write(s)

# Dictionnaires : les nombres d'une clé sont remplacés par « # » (règle I18N.NUM du jeu), en.json part du français, les 4 autres partent de l'anglais
NUM = re.compile("\\d[\\d\u00a0\u202f .,]*\\d|\\d")
def key(t): return NUM.sub("#", t)
OLD_EN = "Ambulance, bus, planes, helicopter, sailboat, seagull, cat: Poly by Google (CC-BY 3.0) · Fire truck: Ivan Klus (CC-BY 3.0) · Small plane: Vojtěch Balák (CC-BY 3.0) · Yacht: Alex Safayan (CC-BY 3.0) · Flamingo: Хмара Сергей (CC-BY 3.0) · models via Poly Pizza."
NEW = {
    "en": "Ambulance, motorcycle, sailboat, seagull, cat: Poly by Google (CC-BY 3.0) · Fire truck: Ivan Klus (CC-BY 3.0) · Yacht: Alex Safayan (CC-BY 3.0) · Flamingo: Хмара Сергей (CC-BY 3.0) · models via Poly Pizza, compressed and resized · creativecommons.org/licenses/by/3.0",
    "de": "Krankenwagen, Motorrad, Segelboot, Möwe, Katze: Poly by Google (CC-BY 3.0) · Feuerwehrauto: Ivan Klus (CC-BY 3.0) · Jacht: Alex Safayan (CC-BY 3.0) · Flamingo: Хмара Сергей (CC-BY 3.0) · Modelle über Poly Pizza, komprimiert und skaliert · creativecommons.org/licenses/by/3.0",
    "es": "Ambulancia, moto, velero, gaviota, gato: Poly by Google (CC-BY 3.0) · Camión de bomberos: Ivan Klus (CC-BY 3.0) · Yate: Alex Safayan (CC-BY 3.0) · Flamenco: Хмара Сергей (CC-BY 3.0) · modelos vía Poly Pizza, comprimidos y redimensionados · creativecommons.org/licenses/by/3.0",
    "pt": "Ambulância, moto, veleiro, gaivota, gato: Poly by Google (CC-BY 3.0) · Caminhão de bombeiros: Ivan Klus (CC-BY 3.0) · Iate: Alex Safayan (CC-BY 3.0) · Flamingo: Хмара Сергей (CC-BY 3.0) · modelos via Poly Pizza, comprimidos e redimensionados · creativecommons.org/licenses/by/3.0",
    "ru": "Скорая, мотоцикл, парусник, чайка, кот: Poly by Google (CC-BY 3.0) · Пожарная машина: Ivan Klus (CC-BY 3.0) · Яхта: Alex Safayan (CC-BY 3.0) · Фламинго: Хмара Сергей (CC-BY 3.0) · модели через Poly Pizza, сжаты и изменены в размере · creativecommons.org/licenses/by/3.0",
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
for name in ("en", "de", "es", "pt", "ru"):
    f = os.path.join(d, name + ".json"); raw = open(f, encoding="utf-8").read(); j = json.loads(raw)
    ok = key(OLD_FR if name == "en" else OLD_EN); nk = key(NEW_FR if name == "en" else NEW["en"]); nv = key(NEW[name])
    if nk in j and ok not in j and j[nk] == nv: continue   # déjà fait (le script est rejoué sur la page d'essai, qui partage ces dictionnaires)
    assert ok in j and nk not in j, (name, ok in j, nk in j)
    done = False
    for asc in (False, True):
        m = re.search(re.escape(json.dumps(ok, ensure_ascii=asc)) + r"(\s*:\s*)" + re.escape(json.dumps(j[ok], ensure_ascii=asc)), raw)
        if m:
            raw = raw[:m.start()] + json.dumps(nk, ensure_ascii=asc) + m.group(1) + json.dumps(nv, ensure_ascii=asc) + raw[m.end():]; done = True; break
    assert done, name
    j2 = json.loads(raw); assert len(j2) == len(j) and j2.get(nk) == nv and ok not in j2, name
    open(f, "w", encoding="utf-8").write(raw)
c = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "credits.txt")
assert os.path.exists(c) and "CC-BY 3.0" in open(c, encoding="utf-8").read(), "assets/credits.txt manquant"
print("ok")
