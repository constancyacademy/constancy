# V310.266.1 : titres de missions d'histoire en phrase entière (la bulle bleue « Mission # · <titre>. » forme un seul nœud)
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
T = {"Les courses de Mamie": "Grandma's groceries", "Change de voiture": "Change cars", "Ta première séance": "Your first session", "Rencontre le Mentor": "Meet the Mentor", "Fais tes courses à la Supérette": "Do your shopping at the Mini-market", "Récupère": "Recover", "Street workout face à la mer": "Street workout facing the sea", "Protège Mamie": "Protect Grandma"}
for fr, en in T.items(): d["Mission # · " + fr + "."] = "Mission # · " + en + "."
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(T), "clés")
