# V310.272 : textes anglais des feux d'artifice de Noël et du Nouvel An
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
T = {"BONNE ANNÉE !": "HAPPY NEW YEAR!", "JOYEUX NOËL !": "MERRY CHRISTMAS!", "Bonne année, Constancy City.": "Happy New Year, Constancy City.", "Le feu d'artifice est pour toi.": "The fireworks are for you.", "Joyeux Noël, Constancy City.": "Merry Christmas, Constancy City.", "Lève les yeux.": "Look up."}
d.update(T); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(T), "clés")
