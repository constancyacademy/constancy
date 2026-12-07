# V310.204 · NOËL · LA NEIGE TOMBE DÈS LE 1ER DÉCEMBRE (Directeur 6/12 16h54 et 17h16, ordre de Thomas : « neige sur la ville… flocons qui tombent, sans perte d'images par seconde »)
# Elle tombait seulement à partir du 20 · 700 flocons sur téléphone (1 400 sur ordinateur), un seul objet, coupée à l'intérieur · le sol blanc reste pour le 20 (file de l'Expert)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('function xmasSnowInit() { const N = 1400,', 'function xmasSnowInit() { const N = TOUCH_DEV() ? 700 : 1400, /* V310.204 */')
rep('  if (XM.day >= 20) { if (!XM.snow) xmasSnowInit();', '  if (XM.day >= 1) { if (!XM.snow) xmasSnowInit(); /* V310.204 : dès le 1er décembre */')
open(P, 'w', encoding='utf-8').write(s); print('V310.204g appliqué')
