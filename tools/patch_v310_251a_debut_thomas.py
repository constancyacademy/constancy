# V310.251a · RETOURS DE THOMAS 12/12 20h46 · DÉBUT DE JEU
# 1) Écran titre constancy.fr : « LE JEU » remontait de 22 px sur la ligne néon (top:calc(-6vh - 22px)) → même hauteur que la ligne, 14 px d'écart
# 2) Appartement NOIR : le budget de dessin (ma 242a) cachait tout l'intérieur (centre du budget hors de l'appart) → aucun budget dans un intérieur
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('.panel.boot .bootsub{margin-top:8px!important;top:calc(-6vh - 22px);', '.panel.boot .bootsub{margin-top:14px!important;top:-6vh;')
rep('function budKeep(S, o) { const r = S.radius;', 'function budKeep(S, o) { if (G.inside) return true; /* V310.251a : jamais dans un intérieur (appart noir) */ const r = S.radius;')
open(p, "w", encoding="utf-8").write(s); print("251a ok")
# 3) SABLE ET BLANCS QUI ÉBLOUISSENT (« bug flashy », retour d'un joueur, Thomas 12/12) : le détail du sol multipliait la couleur jusqu'à ×2,2 (le sable clair passait au-dessus du blanc sous les lampes)
#    et la nuit le halo (bloom) partait dès 64 % de luminosité, force 0,74 → sable, voitures blanches et avion en blanc brûlé · maintenant : détail ×1,3 max, halo seulement au-dessus de 82 % la nuit, force 0,48 max
#    Les couleurs ne changent pas (mêmes teintes), seul l'éblouissement part · les néons et lampes gardent leur halo
s = open(p, encoding="utf-8").read()
rep('diffuseColor.rgb *= clamp(det, 0.25, 2.2);', 'diffuseColor.rgb *= clamp(det, 0.25, 1.3); /* V310.251a : plus de sable brûlé */', 2)
rep('FXR.bloom.strength = 0.22 + nk * 0.52; FXR.bloom.threshold = 0.86 - nk * 0.22; FXR.bloom.radius = 0.35 + nk * 0.2;', 'FXR.bloom.strength = 0.22 + nk * 0.26; FXR.bloom.threshold = 0.86 - nk * 0.04; FXR.bloom.radius = 0.35 + nk * 0.15; /* V310.251a : plus d\'éblouissement la nuit */')
open(p, "w", encoding="utf-8").write(s); print("251a-3 ok")
# 4) RÉVEIL TROP LUMINEUX (Thomas : « trop gros contraste ensuite devant le miroir ») : la lampe de la chambre passait à 1,25 au réveil → 0,8 (même teinte)
s = open(p, encoding="utf-8").read()
rep('stat("reveil"); try { auraRestore(); } catch (e) {} if (homeLight) homeLight.intensity = 1.25;', 'stat("reveil"); try { auraRestore(); } catch (e) {} if (homeLight) homeLight.intensity = 0.8; /* V310.251a : réveil moins lumineux */')
open(p, "w", encoding="utf-8").write(s); print("251a-4 ok")
# 5) BOUTON NÉON DE LA BOUTIQUE (Thomas : « les gens doivent pouvoir acheter dès le départ ») : il était caché les 5 premières minutes et jusqu'à la 1re livraison → visible dès l'entrée en jeu
s = open(p, encoding="utf-8").read()
rep('const show = G.mode === "play" && (P.deliveries || 0) >= 1 && (P.gadT || 0) > 300 || (P.gadSeen && G.mode === "play");', 'const show = G.mode === "play"; /* V310.251a : dès le départ (Thomas 12/12) */')
open(p, "w", encoding="utf-8").write(s); print("251a-5 ok")
