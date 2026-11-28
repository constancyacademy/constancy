# V310.143 · tâche 2 de l'expert (retour vidéo d'un joueur) : AUCUN AVATAR QUI A L'AIR NU
# Les vêtements sont des couleurs posées sur le corps : haut beige 0xe8dcc8, chino 0xcbb89a, short 0xe8e2d0 (et le blanc) ont moins de 25 d'écart (Lab) avec les 2 peaux claires,
# le pantalon noir avec la peau la plus foncée → « corps nu avec une ceinture ». Correctif dans makeHuman (joueur, passants, boutique, costumes) : si le haut ou le bas est
# à moins de 32 d'écart Lab de la peau, sa clarté est poussée (même teinte) jusqu'à 32 au moins, du côté qui demande le moins de changement.
import os, re
R = os.getcwd(); p = os.path.join(R, "index.html"); s = open(p, encoding="utf-8").read(); n = 0
def rep(a, b):
    global s, n
    if s.count(a) != 1: raise SystemExit("REFUS : texte de départ trouvé %d fois : %s" % (s.count(a), a[:90]))
    s = s.replace(a, b); n += 1
rep('function makeHuman(o) { if (o.player && P && P.equip && P.equip.costume && HQ.ready) o = Object.assign({}, o, costumeLook(P.equip.costume));',
    '''/* V310.143 : contraste peau / vêtements (écart Lab ≥ 32) */
function hexLab(h) { const f = c => { c /= 255; return c > 0.04045 ? Math.pow((c + 0.055) / 1.055, 2.4) : c / 12.92; }; const r = f((h >> 16) & 255), g = f((h >> 8) & 255), b = f(h & 255); let x = (r * 0.4124 + g * 0.3576 + b * 0.1805) / 0.95047, y = r * 0.2126 + g * 0.7152 + b * 0.0722, z = (r * 0.0193 + g * 0.1192 + b * 0.9505) / 1.08883; const t = v => v > 0.008856 ? Math.cbrt(v) : 7.787 * v + 16 / 116; x = t(x); y = t(y); z = t(z); return [116 * y - 16, 500 * (x - y), 200 * (y - z)]; }
function labDE(a, b) { const A = hexLab(a), B = hexLab(b); return Math.hypot(A[0] - B[0], A[1] - B[1], A[2] - B[2]); }
function clothFix(c, skin, min) { if (c == null || skin == null || typeof c !== "number" || typeof skin !== "number") return c; if (labDE(c, skin) >= min) return c; const col = new THREE.Color(c), hsl = {}; col.getHSL(hsl); let best = c, bd = 9; for (const dir of [-1, 1]) for (let k = 1; k <= 24; k++) { const l = hsl.l + dir * k * 0.03; if (l < 0.04 || l > 0.97) break; const h2 = new THREE.Color().setHSL(hsl.h, hsl.s, l).getHex(); if (labDE(h2, skin) >= min) { if (k * 0.03 < bd) { bd = k * 0.03; best = h2; } break; } } return best; }
function clothContrast(o) { try { const sk = o.skin; if (typeof sk !== "number") return o; const sh = clothFix(o.shirt, sk, 32), pa = clothFix(o.pants, sk, 32); if (sh === o.shirt && pa === o.pants) return o; return Object.assign({}, o, { shirt: sh, pants: pa }); } catch (e) { return o; } }
function makeHuman(o) { if (o.player && P && P.equip && P.equip.costume && HQ.ready) o = Object.assign({}, o, costumeLook(P.equip.costume)); o = clothContrast(o);''')
open(p, "w", encoding="utf-8").write(s)
w = os.path.join(R, "sw.js"); ws = open(w, encoding="utf-8").read(); ws2 = re.sub(r"const V = 'constancy-\d+';", "const V = 'constancy-202611281830';", ws, count=1); assert ws2 != ws; open(w, "w", encoding="utf-8").write(ws2)
print("OK", n, "remplacements")
# (suite) applyGlowOutfit : la tenue de départ (SHABBY) et la tenue choisie passent aussi par clothFix avec la peau du joueur
# (suite) à pied seulement : vitesse ×0,78 au départ (obèse), qui revient à ×1 avec la transformation · une fois après la 1re livraison : « T'inquiète, ton corps va changer si tu restes constant. »
# (suite) 1re livraison sur les plateformes : une seule consigne (bandeau) · ligne du haut de la mission masquée tant que le bandeau est là · plus de bulle « Un client t'attend · +600 $ » au départ
# (suite, démarrage CrazyGames, Thomas 17h46 : « le jeu est censé démarrer quasiment instantanément ») :
#  - pendant l'écran de chargement opaque des plateformes, une image toutes les 1,5 s au lieu de 60 (renderFrame0)
#  - cg : stego3, trice3, trex3 (parc), gyro (jungle), barn3, tractor3 (campagne) téléchargés après l'entrée en jeu (zones construites ensuite)
#  - cg : anims_mixamo.json (0,9 Mo, salle/plage/rue) n'attend plus avant l'entrée en jeu
