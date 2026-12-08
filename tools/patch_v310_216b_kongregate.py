# V310.216b · nouvelles plateformes (Directeur 7/12 21h16, Rés. 1 de l'Expert) : porte Kongregate « kg » · sans e-mail, sans lien sortant, sans paiement (comme CrazyGames), source kg
# Pas de SDK Kongregate (leur API est facultative pour un jeu HTML5) · l'image de démarrage des plateformes s'affiche aussi pour kg
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = 'dc: { door: "nomail", s: "dc", n: "Discord" } /* V310.204 : Activité Discord */ };'
assert s.count(a) == 1
s = s.replace(a, 'dc: { door: "nomail", s: "dc", n: "Discord" } /* V310.204 : Activité Discord */, kg: { door: "nomail", s: "kg", n: "Kongregate" } /* V310.216b */ };')
b = 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc)$/.test(q))return;'
assert s.count(b) == 1
s = s.replace(b, 'if(!/^(itch|ng|gj|y8|cg|pk|pg|dc|kg)$/.test(q))return;')
open(p, "w", encoding="utf-8").write(s); print("216b ok")
