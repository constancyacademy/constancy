# V310.157 (expert jeu, 2/12 16h) : le chargement léger de CrazyGames (V310.133) pour toutes les plateformes sans e-mail (Playgama, Y8, Poki, Newgrounds)
# Usage : python3 tools/patch_chargement_leger.py index.html tools/mkportail.py
import sys
src, mk = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
a = 'CGL = { on: PORTAL === "cg" && !CREATOR'
b = 'CGL = { on: /^(cg|pg|y8|pk|ng)$/.test(PORTAL || "") /* V310.157 : chargement léger sur toutes les plateformes sans e-mail */ && !CREATOR'
assert s.count(a) == 1, "CGL"; s = s.replace(a, b)
a = 'if (PORTAL === "cg") setInterval(() => { try { cgLater(); } catch (e) {} }, 1000);'
b = 'if (CGL.on) setInterval(() => { try { cgLater(); } catch (e) {} }, 1000); /* V310.157 */'
assert s.count(a) == 1, "cgLater"; s = s.replace(a, b)
open(src, "w", encoding="utf-8").write(s)
m = open(mk, encoding="utf-8").read()
a = 'if por == "cg":  # V310.133'
b = 'if por in ("cg", "pg", "y8", "pk", "ng"):  # V310.133 (V310.157 : toutes les plateformes sans e-mail)'
assert m.count(a) == 1, "mk"; m = m.replace(a, b)
open(mk, "w", encoding="utf-8").write(m)
print("OK chargement léger : cg, pg, y8, pk, ng")
