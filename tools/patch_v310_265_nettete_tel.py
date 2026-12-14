# V310.265 · Thomas 14/12 22h10 : « la qualité d'image… se dénature beaucoup », « les graphiques sur les téléphones sont vraiment pas top »
# Cause : sur téléphone, la qualité auto ne visait que 52 i/s (iPhone en économie d'énergie = 30 i/s → on baissait la définition sans fin jusqu'à 0,5 = image floue)
# · plancher de définition 1,0 sur les écrans Retina (0,75 avant) et 0,8 / 0,9 au pire (0,5 / 0,6 avant)
# · sur téléphone on ne baisse que sous 40 i/s, et sous 25 i/s si l'écran est bridé à 30 i/s · on remonte dès que c'est fluide pour l'écran
# · on réduit d'abord la distance d'affichage, pas la netteté
# OVNI « Retour en ville » : un appel refusé le dit (avant : rien ne se passait) + stats ovni-refus-<raison> et ovni-depose
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('function PR_MIN() { const fine = window.matchMedia && matchMedia("(pointer:fine)").matches; return fine ? Math.min(1, PR_MAX()) : 0.75; }',
    'function PR_MIN() { const fine = window.matchMedia && matchMedia("(pointer:fine)").matches; return fine ? Math.min(1, PR_MAX()) : Math.min(PR_MAX(), (window.devicePixelRatio || 1) >= 2 ? 1.0 : 0.75); } /* V310.265 : téléphone Retina jamais sous 1,0 (image nette) */')
rep('function qualBas(n) { try { const pr = n >= 2 ? 0.5 : 0.6;',
    'function qualBas(n) { try { if ((G.viewK || 1) > 0.56) { G.viewK = 0.55; try { stat("qualite-auto-vue-" + n); } catch (e) {} if (n < 2) return; } const ret_ = (window.devicePixelRatio || 1) >= 2; const pr = ret_ ? (n >= 2 ? 0.8 : 0.9) : (n >= 2 ? 0.5 : 0.6); /* V310.265 : d\'abord la distance d\'affichage, et plus jamais l\'image à moitié floue sur iPhone */')
rep('PF.good = fps > 58.5 ? (PF.good || 0) + 1 : 0;\n      PF.bad = fps < 52 ? (PF.bad || 0) + 1 : 0;',
    'const TEL_ = !(PF.fine == null ? (PF.fine = !!(window.matchMedia && matchMedia("(pointer:fine)").matches)) : PF.fine); if (TEL_) { PF.c30n = fps > 26.5 && fps < 32.5 ? (PF.c30n || 0) + 1 : fps > 40 ? 0 : (PF.c30n || 0); PF.c30 = PF.c30n >= 3; } /* V310.265 : écran de téléphone bridé à 30 i/s (économie d\'énergie) */ PF.good = fps > (TEL_ && PF.c30 ? 29 : 58.5) ? (PF.good || 0) + 1 : 0;\n      PF.bad = fps < (TEL_ ? (PF.c30 ? 25 : 40) : 52) ? (PF.bad || 0) + 1 : 0;')
rep('function callUfo() {\n  if (!G.onFoot || G.ufoRide || UFO.st || G.mode !== "play") return;',
    'function callUfo() {\n  if (!G.onFoot || G.ufoRide || UFO.st || G.mode !== "play") { const why = !G.onFoot ? "vehicule" : G.ufoRide ? "deja" : UFO.st ? "ovni" : "mode-" + G.mode; try { stat("ovni-refus-" + why); } catch (e) {} if (!G.onFoot) help("<b>Sors de ton véhicule</b> pour appeler l\'OVNI.", 3); else if (!G.ufoRide) help("<b>L\'OVNI arrive dès que tu reprends la partie.</b>", 3); return; } /* V310.265 (Thomas 14/12 22h09 : « le retour en ville avec les extraterrestres ne fonctionne pas ») */')
open(dst, "w", encoding="utf-8").write(s); print("ok")
