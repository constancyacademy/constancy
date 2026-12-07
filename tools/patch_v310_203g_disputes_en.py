# V310.203 · 7 répliques des petites disputes de rue restaient en français sur les plateformes (recette « textes » de Playgama : « T'as raison. Merci, vraiment. »)
# Ajoute seulement des clés absentes : en.json (français → anglais), puis de/es/pt (anglais → langue). Rejouable sans effet.
import json, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = [  # français, anglais, allemand, espagnol, portugais
 ("Bon… On se gare chacun son tour ?", "Okay… Take turns parking?", "Okay… Parken wir abwechselnd?", "Vale… ¿Aparcamos por turnos?", "Tá bom… Cada um estaciona na sua vez?"),
 ("T'as raison. Merci, vraiment.", "You're right. Thank you, really.", "Du hast recht. Danke, wirklich.", "Tienes razón. Gracias, de verdad.", "Você tem razão. Obrigado, de verdade."),
 ("Demain matin. Promis.", "Tomorrow morning. Promise.", "Morgen früh. Versprochen.", "Mañana por la mañana. Prometido.", "Amanhã de manhã. Prometo."),
 ("Je note. Demain matin.", "Noted. Tomorrow morning.", "Notiert. Morgen früh.", "Apuntado. Mañana por la mañana.", "Anotado. Amanhã de manhã."),
 ("T'avais dit 18 h, il est 19 h !", "You said 6 pm, it's 7 pm!", "Du hast 18 Uhr gesagt, es ist 19 Uhr!", "¡Dijiste a las 18 h y son las 19 h!", "Você disse 18h, já são 19h!"),
 ("Doucement, champion…", "Easy, champ…", "Langsam, Champion…", "Tranquilo, campeón…", "Calma, campeão…"),
 ("Tranquille, hein…", "Chill, okay…", "Ganz ruhig, ja…", "Tranqui, ¿eh?…", "Tranquilo, hein…"),
]
def add(lang, pairs):
    p = os.path.join(R, "assets", "i18n", lang + ".json"); d = json.load(open(p, encoding="utf-8")); n = 0
    for k, v in pairs:
        if k not in d: d[k] = v; n += 1
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":"))); print(lang, "+%d" % n)
add("en", [(f, e) for f, e, *_ in T])
for i, l in ((2, "de"), (3, "es"), (4, "pt")): add(l, [(t[1], t[i]) for t in T])
