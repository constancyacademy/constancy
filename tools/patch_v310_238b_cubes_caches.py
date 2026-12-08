# V310.238b (Thomas, 8/12 17h34, point 2 : « bonhommes en cubes… ça commence à m'énerver ») · mesuré (personnages 3D retardés de 8 s) : 75 passants de secours visibles pendant 10 à 25 s avant leur remplacement (235a)
# · un passant de secours n'est plus jamais montré : il reste caché jusqu'à son remplacement par le vrai personnage 3D (rien plutôt que des cubes)
import sys
f = sys.argv[1]; s = open(f, encoding="utf-8").read()
if "V310.238b" in s: print("déjà appliqué"); sys.exit(0)
a = "if (h && !HQ.ready && !o.player) { try { h.userData.opt0 = o0; } catch (e) {} }"; assert s.count(a) == 1
s = s.replace(a, "if (h && !HQ.ready && !o.player) { try { h.userData.opt0 = o0; h.children.forEach(ch => { ch.visible = false; }); h.userData.hid0 = 1; } catch (e) {} } /* V310.238b : jamais de bonhomme de secours à l'écran */")
open(f, "w", encoding="utf-8").write(s); print("V310.238b appliqué", f)
