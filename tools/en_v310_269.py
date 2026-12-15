# V310.269 : textes anglais du Cascadeur (nombres = #)
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
T = {"CASCADEUR": "STUNT DRIVER", "Saute, dérape, fonce !": "Jump, drift, go flat out!", "# secondes de cascades.": "# seconds of stunts.", "Sauts, dérapages, vitesse : fais crier la foule.": "Jumps, drifts, speed: get the crowd screaming.",
 "# secondes de cascades. Sauts, dérapages, vitesse : fais crier la foule.": "# seconds of stunts. Jumps, drifts, speed: get the crowd screaming.",
 "SAUT +#": "JUMP +#", "# pts · prochaine médaille à #": "# pts · next medal at #", "# pts": "# pts", "prochaine médaille à #": "next medal at #", "médaille d'or !": "gold medal!", "# pts · médaille d'or !": "# pts · gold medal!",
 "CASCADEUR · OR": "STUNT DRIVER · GOLD", "CASCADEUR · ARGENT": "STUNT DRIVER · SILVER", "CASCADEUR · BRONZE": "STUNT DRIVER · BRONZE",
 "Médaille d'or.": "Gold medal.", "La foule est debout.": "The crowd is on its feet.", "La foule est debout. +# $": "The crowd is on its feet. +$#",
 "Médaille d'argent.": "Silver medal.", "Encore un saut et c'était l'or.": "One more jump and it was gold.", "Encore un saut et c'était l'or. +# $": "One more jump and it was gold. +$#",
 "Médaille de bronze.": "Bronze medal.", "Vise les tremplins pour l'or.": "Go for the ramps to get gold.", "Vise les tremplins pour l'or. +# $": "Go for the ramps to get gold. +$#",
 "Pas de médaille cette fois.": "No medal this time.", "Prends les tremplins à fond.": "Hit the ramps flat out.", "Prends les tremplins à fond. +# $": "Hit the ramps flat out. +$#"}
d.update(T); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(T), "clés")
