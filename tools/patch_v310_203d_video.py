# V310.203 · VIDÉO AVANT DE JOUER SANS LA VIEILLE VOITURE (ordre de Thomas du 6/12 23h19, relayé par le Directeur : « il faut qu'on vire la vieille voiture »)
# Ouverture : la Constancy City qui passe de nuit sous le portique « Welcome to Constancy » (caméra en mouvement dès l'image 1), puis les plans d'action
# · téléphone : assets/load/v3.mp4 (vertical 540 × 960, bruitages) remplace v1 · ordinateur : assets/load/v4.mp4 (16:9, 960 × 540, bruitages) remplace v2
# · nouveaux noms de fichiers : aucun navigateur ne ressert l'ancienne vidéo depuis son cache · affiches (poster) = 1re image de chaque vidéo, en base64 comme avant
# Usage : python3 tools/patch_v310_203d_video.py index.html
import sys, base64, re
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('(VPC ? "assets/load/v2.mp4" : "assets/load/v1.mp4") : (VPC ? "assets/load/v2.webm" : "assets/load/v1.webm");',
    '(VPC ? "assets/load/v4.mp4" : "assets/load/v3.mp4") : (VPC ? "assets/load/v4.webm" : "assets/load/v3.webm"); /* V310.203 : sans la vieille voiture */')
b4 = base64.b64encode(open('assets/load/v4_poster.webp', 'rb').read()).decode()
b3 = base64.b64encode(open('assets/load/v3_poster.webp', 'rb').read()).decode()
s, k = re.subn(r'PST2 = VPC \? "data:image/webp;base64,[A-Za-z0-9+/=]+"', lambda m: 'PST2 = VPC ? "data:image/webp;base64,' + b4 + '"', s); assert k == 1, k
s, k = re.subn(r'const PST = "data:image/webp;base64,[A-Za-z0-9+/=]+"', lambda m: 'const PST = "data:image/webp;base64,' + b3 + '"', s); assert k == 1, k
open(P, 'w', encoding='utf-8').write(s); print('V310.203d appliqué')
