# V310.298 : textes anglais des cartes de mission et de la carte de l'adresse (titre, récompense, séance de salle) restés en français
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
T = {"Livraison": "Delivery", "Dormir": "Sleep", "Rentrer dormir": "Go home to sleep", "Mamie en danger": "Grandma in danger", "# questions.": "# questions.",
     "Récompense : Cash + business": "Reward: Cash + business", "Récompense : Mindset + business": "Reward: Mindset + business", "Récompense : Statut + cash": "Reward: Status + cash", "Récompense : + muscle": "Reward: + muscle",
     "Récompense : + tour de bras": "Reward: + arm size", "Récompense : + tour de pecs": "Reward: + chest size", "Récompense : + tour de cuisses": "Reward: + thigh size", "Récompense : + tour de fessiers": "Reward: + glute size",
     "Curl à la barre à # kg. Objectif : # répétitions, à ton rythme.": "Barbell curl at # kg. Goal: # reps, at your own pace.", "Développé couché à # kg. Objectif : # répétitions, à ton rythme.": "Bench press at # kg. Goal: # reps, at your own pace.",
     "Squat à # kg. Objectif : # répétitions, à ton rythme.": "Squat at # kg. Goal: # reps, at your own pace.", "Hip thrust à # kg. Objectif : # répétitions, à ton rythme.": "Hip thrust at # kg. Goal: # reps, at your own pace.",
     "ton@email.com": "you@email.com", "Choisir mon mot de passe": "Choose my password", "Me connecter": "Log in", "Mot de passe": "Password", "6 caractères minimum": "6 characters minimum", "Voir": "Show", "Cacher": "Hide"}
for k, v in T.items(): assert k not in d or d[k] == v, k
d.update(T); json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); print(len(T), "clés")
