# V310.270 : textes anglais de l'Escadrille
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
T = {"ESCADRILLE": "SQUADRON", "Passe dans les anneaux.": "Fly through the rings.", "Escadrille.": "Squadron.", "# anneaux de lumière t'attendent dans le ciel.": "# rings of light are waiting in the sky.", "Passe dedans avant la fin du chrono.": "Fly through them before the clock runs out.",
 "# anneaux de lumière t'attendent dans le ciel. Passe dedans avant la fin du chrono.": "# rings of light are waiting in the sky. Fly through them before the clock runs out.",
 "# / #": "# / #", "Anneau # sur #": "Ring # of #", "à # m": "# m away", "Anneau # sur # · à # m": "Ring # of # · # m away", "ESCADRILLE · # / #": "SQUADRON · # / #",
 "# anneaux sur #.": "# rings out of #.", "Pilote d'élite.": "Elite pilot.", "Pilote d'élite. +# $": "Elite pilot. +$#", "Bien joué, pilote.": "Nice flying, pilot.", "Bien joué, pilote. +# $": "Nice flying, pilot. +$#",
 "Aucun anneau cette fois.": "No rings this time.", "Vise le centre du prochain.": "Aim for the center of the next one.", "Vise le centre du prochain. +# $": "Aim for the center of the next one. +$#"}
d.update(T); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(T), "clés")
