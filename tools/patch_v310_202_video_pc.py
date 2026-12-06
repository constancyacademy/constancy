# V310.202 · VIDÉO DE CHARGEMENT ORDINATEUR EN VRAIE PRISE HORIZONTALE (Thomas 5/12 18h58 : « trop zoomé… t'as fait du format vertical élargi ») ·
# 11 plans filmés en 16:9 dans le jeu (tools/capd_h.js + tools/video_chargement_pc_h.py : tornade dans l'avenue, météore et impact, T-rex sous les
# faisceaux, tours et feux d'artifice, île du volcan, grande roue, ville de jour…), 0,8 s par plan, un bruitage par plan · assets/load/v2.mp4 (1,1 Mo)
# · remise en route de la vidéo ordinateur coupée en V310.194 (même lecteur : sons du jeu coupés sous l'écran, bruitages de la vidéo seulement
# quand la musique joue) · téléphone inchangé (v1 verticale)
import sys, base64, re
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
a = 'const VPC = false && /* V310.194 (Thomas 5/12 18h58 : « trop zoomé… du format vertical élargi ») : vidéo horizontale coupée en attendant les plans refilmés à l’horizontale */ ('
if s.count(a) != 1:
    a = a.replace('’', "'")
assert s.count(a) == 1, 'ancre VPC'
s = s.replace(a, 'const VPC = /* V310.202 : vraie prise horizontale (tools/video_chargement_pc_h.py) */ (')
b64 = base64.b64encode(open(sys.argv[2] if len(sys.argv) > 2 else 'assets/load/v2_poster.webp', 'rb').read()).decode()
s, k = re.subn(r'PST2 = VPC \? "data:image/webp;base64,[A-Za-z0-9+/=]+"', 'PST2 = VPC ? "data:image/webp;base64,' + b64 + '"', s); assert k == 1, k
s = s.replace('const GAME_V = "310.201";', 'const GAME_V = "310.202";')
open(P, 'w', encoding='utf-8').write(s); print('V310.202 appliqué')
