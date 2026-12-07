# V310.204 · textes du lot B (carte du joueur qui revient, calendrier de l'Avent) dans les 4 dictionnaires · ajoute seulement des clés absentes, rejouable
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = [  # français, anglais, allemand, espagnol, portugais
 ("Ta série continue", "Your streak continues", "Deine Serie geht weiter", "Tu racha continúa", "Sua sequência continua"),
 ("Ouvrir la case du jour", "Open today's box", "Heutiges Türchen öffnen", "Abrir la casilla de hoy", "Abrir a casinha de hoje"),
 ("✓ +# $ + scooter", "✓ +$# + scooter", "✓ +# $ + Roller", "✓ +# $ + scooter", "✓ +# $ + scooter"),
 ("Calendrier de l'Avent · # décembre", "Advent calendar · December #", "Adventskalender · #. Dezember", "Calendario de Adviento · # de diciembre", "Calendário do Advento · # de dezembro"),
 ("Ta case du jour", "Today's box", "Dein Türchen für heute", "Tu casilla de hoy", "Sua casinha de hoje"),
 ("Le # : un véhicule d'hiver", "Dec #: a winter vehicle", "Am #.: ein Winterfahrzeug", "El #: un vehículo de invierno", "Dia #: um veículo de inverno"),
 ("Joyeux Noël !", "Merry Christmas!", "Frohe Weihnachten!", "¡Feliz Navidad!", "Feliz Natal!"),
 ("✓ +# $", "✓ +$#", "✓ +# $", "✓ +# $", "✓ +# $"),
 ("Demain : ta case du # décembre.", "Tomorrow: your December # box.", "Morgen: dein Türchen vom #. Dezember.", "Mañana: tu casilla del # de diciembre.", "Amanhã: sua casinha de # de dezembro."),
 ("+ ta case du calendrier de l'Avent", "+ your Advent calendar box", "+ dein Adventskalender-Türchen", "+ tu casilla del calendario de Adviento", "+ sua casinha do calendário do Advento"),
]
def add(lang, pairs):
    p = os.path.join(R, "assets", "i18n", lang + ".json"); d = json.load(open(p, encoding="utf-8")); n = 0
    for k, v in pairs:
        if k not in d: d[k] = v; n += 1
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":"))); print(lang, "+%d" % n)
add("en", [(f, e) for f, e, *_ in T])
for i, l in ((2, "de"), (3, "es"), (4, "pt")): add(l, [(t[1], t[i]) for t in T if t[1] != t[i]])
