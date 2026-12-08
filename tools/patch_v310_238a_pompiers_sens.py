# V310.238a (Thomas, 8/12 17h34 : « voitures et camions de pompiers qui roulent à l'envers ») · vérifié modèle par modèle (tests : vue depuis +Z = avant attendu) : seul le camion de pompiers Tripo (firetruck4, V310.226) était monté à l'envers · face "x" → "-x"
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238a" in s: print("déjà appliqué"); sys.exit(0)
a = 'firetruck4: { len: 10.5, face: "x" }'; assert s.count(a) == 1
s = s.replace(a, 'firetruck4: { len: 10.5, face: "-x" /* V310.238a : roulait à l\'envers */ }')
open(f, "w", encoding="utf-8").write(s); print("V310.238a appliqué", f)
