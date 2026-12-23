#!/usr/bin/env python3
# V310.322 · Textes français dessinés dans des toiles en version anglaise (• Testeur, 23.12.2026 16h34, lus en captant tous les fillText) :
#   plan de l'appartement (« Lit », « Salon », « Cuisine »), stade (« STADE · BILLETS 40 $ », « 9e MANCHE »), stations (« GAZOLE »),
#   panneau du parc (« Tyrannosaure »), enseigne du club et répliques du videur et du policier (« Soyez constant. »), « Carrousel » (CAROUSEL en anglais).
# Les textes dessinés passent déjà par le dictionnaire (TRX, V310.194) : il manquait seulement les clés. Aucune ligne du jeu n'est touchée.
# « Soyez constant. » suit la devise déjà traduite (« SOIS CONSTANT. » → « BE CONSTANT. »).
# V310.322.2 · Le séisme (V310.159) était resté en français dans les 5 langues : bandeau « Séisme · Zone sûre à … · Réplique dans … », consigne,
#   badge « Sang-froid », deux messages de fin (vu sur une page de capture en anglais le 23.12.2026 à 17h20, contrôlé avec la vraie traduction de la page).
# usage : python3 tools/patch_v310_322_textes.py index.html assets/i18n   (index.html n'est pas lu · rejouable, n'écrase jamais une clé existante)
import json, os, sys

d = sys.argv[-1] if os.path.isdir(sys.argv[-1]) else "assets/i18n"  # appelé comme les autres scripts du lot : <index.html> <dossier des dictionnaires>
EN = {"Lit": "Bed", "Salon": "Lounge", "Cuisine": "Kitchen", "STADE · BILLETS # $": "STADIUM · TICKETS # $", "#e MANCHE": "#TH INNING", "GAZOLE": "DIESEL",
      "Tyrannosaure": "Tyrannosaurus", "Soyez constant.": "Be constant.", "Carrousel": "Carousel",
      "🌍 Séisme · Zone sûre à": "🌍 Earthquake · Safe zone", "· Réplique dans": "· Aftershock in",
      "La ville tremble. Rejoins la zone sûre à # m avant la réplique.": "The city is shaking. Reach the safe zone # m away before the aftershock.",
      "Badge · Sang-froid": "Badge · Cool Head", "La réplique passe, tout le monde va bien.": "The aftershock passes, everyone is fine.",
      "La réplique est passée. Personne n'est blessé, la ville se remet au travail.": "The aftershock has passed. Nobody is hurt, the city gets back to work."}
X = {
    "de": {"Bed": "Bett", "Lounge": "Wohnzimmer", "Kitchen": "Küche", "STADIUM · TICKETS # $": "STADION · TICKETS # $", "#TH INNING": "#. INNING", "Be constant.": "Bleib dran.", "Carousel": "Karussell"},
    "es": {"Bed": "Cama", "Lounge": "Salón", "Kitchen": "Cocina", "STADIUM · TICKETS # $": "ESTADIO · ENTRADAS # $", "#TH INNING": "#.ª ENTRADA", "DIESEL": "DIÉSEL", "Tyrannosaurus": "Tiranosaurio", "Be constant.": "Sé constante.", "Carousel": "Carrusel"},
    "pt": {"Bed": "Cama", "Lounge": "Sala", "Kitchen": "Cozinha", "STADIUM · TICKETS # $": "ESTÁDIO · INGRESSOS # $", "#TH INNING": "#ª ENTRADA", "Tyrannosaurus": "Tiranossauro", "Be constant.": "Seja constante.", "Carousel": "Carrossel"},
    "ru": {"Bed": "Кровать", "Lounge": "Гостиная", "Kitchen": "Кухня", "STADIUM · TICKETS # $": "СТАДИОН · БИЛЕТЫ # $", "#TH INNING": "#-Й ИННИНГ", "DIESEL": "ДИЗЕЛЬ", "Tyrannosaurus": "Тираннозавр", "Be constant.": "Будь постоянен.", "Carousel": "Карусель"},
}
SEISME = {
    "de": {"🌍 Earthquake · Safe zone": "🌍 Erdbeben · Sichere Zone", "· Aftershock in": "· Nachbeben in", "The city is shaking. Reach the safe zone # m away before the aftershock.": "Die Stadt bebt. Erreiche die sichere Zone in # m vor dem Nachbeben.", "Badge · Cool Head": "Abzeichen · Kühler Kopf", "The aftershock passes, everyone is fine.": "Das Nachbeben zieht vorbei, allen geht es gut.", "The aftershock has passed. Nobody is hurt, the city gets back to work.": "Das Nachbeben ist vorbei. Niemand ist verletzt, die Stadt arbeitet wieder."},
    "es": {"🌍 Earthquake · Safe zone": "🌍 Terremoto · Zona segura a", "· Aftershock in": "· Réplica en", "The city is shaking. Reach the safe zone # m away before the aftershock.": "La ciudad tiembla. Llega a la zona segura a # m antes de la réplica.", "Badge · Cool Head": "Insignia · Sangre fría", "The aftershock passes, everyone is fine.": "La réplica pasa, todos están bien.", "The aftershock has passed. Nobody is hurt, the city gets back to work.": "La réplica ha pasado. Nadie está herido, la ciudad vuelve al trabajo."},
    "pt": {"🌍 Earthquake · Safe zone": "🌍 Terremoto · Zona segura a", "· Aftershock in": "· Réplica em", "The city is shaking. Reach the safe zone # m away before the aftershock.": "A cidade treme. Chegue à zona segura a # m antes da réplica.", "Badge · Cool Head": "Selo · Sangue-frio", "The aftershock passes, everyone is fine.": "A réplica passa, todos estão bem.", "The aftershock has passed. Nobody is hurt, the city gets back to work.": "A réplica passou. Ninguém se feriu, a cidade volta ao trabalho."},
    "ru": {"🌍 Earthquake · Safe zone": "🌍 Землетрясение · Безопасная зона", "· Aftershock in": "· Афтершок через", "The city is shaking. Reach the safe zone # m away before the aftershock.": "Город трясёт. Доберись до безопасной зоны в # м до афтершока.", "Badge · Cool Head": "Значок · Хладнокровие", "The aftershock passes, everyone is fine.": "Афтершок проходит, все в порядке.", "The aftershock has passed. Nobody is hurt, the city gets back to work.": "Афтершок прошёл. Никто не пострадал, город возвращается к работе."},
}
for _l in SEISME:
    X[_l].update(SEISME[_l])
for l, K in [("en", EN)] + sorted(X.items()):
    f = os.path.join(d, l + ".json"); raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0
    for k, v in K.items():
        if k not in j: j[k] = v; n += 1
    c = json.dumps(j, ensure_ascii=False, separators=(",", ":") if '":"' in raw[:400] else None, indent=None if "\n" not in raw[:200] else 1)
    open(f, "w", encoding="utf-8").write(c + ("\n" if raw.endswith("\n") else "")); print(l, "+", n)
print("ok, textes dessinés traduits")
