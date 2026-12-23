#!/usr/bin/env python3
# V310.322 · Textes français dessinés dans des toiles en version anglaise (• Testeur, 23.12.2026 16h34, lus en captant tous les fillText) :
#   plan de l'appartement (« Lit », « Salon », « Cuisine »), stade (« STADE · BILLETS 40 $ », « 9e MANCHE »), stations (« GAZOLE »),
#   panneau du parc (« Tyrannosaure »), enseigne du club et répliques du videur et du policier (« Soyez constant. »), « Carrousel » (CAROUSEL en anglais).
# Les textes dessinés passent déjà par le dictionnaire (TRX, V310.194) : il manquait seulement les clés. Aucune ligne du jeu n'est touchée.
# « Soyez constant. » suit la devise déjà traduite (« SOIS CONSTANT. » → « BE CONSTANT. »).
# usage : python3 tools/patch_v310_322_textes.py index.html assets/i18n   (index.html n'est pas lu · rejouable, n'écrase jamais une clé existante)
import json, os, sys

d = sys.argv[-1] if os.path.isdir(sys.argv[-1]) else "assets/i18n"  # appelé comme les autres scripts du lot : <index.html> <dossier des dictionnaires>
EN = {"Lit": "Bed", "Salon": "Lounge", "Cuisine": "Kitchen", "STADE · BILLETS # $": "STADIUM · TICKETS # $", "#e MANCHE": "#TH INNING", "GAZOLE": "DIESEL",
      "Tyrannosaure": "Tyrannosaurus", "Soyez constant.": "Be constant.", "Carrousel": "Carousel"}
X = {
    "de": {"Bed": "Bett", "Lounge": "Wohnzimmer", "Kitchen": "Küche", "STADIUM · TICKETS # $": "STADION · TICKETS # $", "#TH INNING": "#. INNING", "Be constant.": "Bleib dran.", "Carousel": "Karussell"},
    "es": {"Bed": "Cama", "Lounge": "Salón", "Kitchen": "Cocina", "STADIUM · TICKETS # $": "ESTADIO · ENTRADAS # $", "#TH INNING": "#.ª ENTRADA", "DIESEL": "DIÉSEL", "Tyrannosaurus": "Tiranosaurio", "Be constant.": "Sé constante.", "Carousel": "Carrusel"},
    "pt": {"Bed": "Cama", "Lounge": "Sala", "Kitchen": "Cozinha", "STADIUM · TICKETS # $": "ESTÁDIO · INGRESSOS # $", "#TH INNING": "#ª ENTRADA", "Tyrannosaurus": "Tiranossauro", "Be constant.": "Seja constante.", "Carousel": "Carrossel"},
    "ru": {"Bed": "Кровать", "Lounge": "Гостиная", "Kitchen": "Кухня", "STADIUM · TICKETS # $": "СТАДИОН · БИЛЕТЫ # $", "#TH INNING": "#-Й ИННИНГ", "DIESEL": "ДИЗЕЛЬ", "Tyrannosaurus": "Тираннозавр", "Be constant.": "Будь постоянен.", "Carousel": "Карусель"},
}
for l, K in [("en", EN)] + sorted(X.items()):
    f = os.path.join(d, l + ".json"); raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0
    for k, v in K.items():
        if k not in j: j[k] = v; n += 1
    c = json.dumps(j, ensure_ascii=False, separators=(",", ":") if '":"' in raw[:400] else None, indent=None if "\n" not in raw[:200] else 1)
    open(f, "w", encoding="utf-8").write(c + ("\n" if raw.endswith("\n") else "")); print(l, "+", n)
print("ok, textes dessinés traduits")
