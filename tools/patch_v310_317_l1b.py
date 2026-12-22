# V310.317 · lot L1 bis (base V310.316 lot I, à appliquer après tools/patch_v310_316_lotI.py) · rien d'autre du validé ne change, GAME_V inchangé
#   · L1d : en anglais sans portail, le bouton « J'ai déjà un compte » de l'écran titre est traduit (clé seule ajoutée, l'écran français ne lit pas les dictionnaires)
#   · L1a : la décapotable du crew prend son virage en courbe, sans recul au carrefour
#   · R70 : les 2 palmiers de la plage est tirés dans l'emprise de la tour Sea-View (un dedans, un collé à la façade) sont poussés à 16 m de son centre, mêmes tirages, aucun autre palmier ne bouge
#   · Avion : les deux textes d'aide (montée à bord, décollage) existent en anglais, allemand, espagnol, portugais et russe (le français ne change pas)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# ---------- L1a ----------
rep('const rx = ACT.fx, rz = ACT.fz, choose = chooseTo(rx, rz); stepAgent(a, dt, choose);',
    'const rx = ACT.fx, rz = ACT.fz, choose = chooseTo(rx, rz); if (a.to && a.t > 0.5 && !a.nextTo) { try { a.nextTo = choose({ from: a.to, prev: a.from }) || null; } catch (e) {} } /* V310.317 · L1a (Testeur 22.12 : « la décapotable recule d\'un coup au 1er virage ») : le virage suivant du crew est connu avant le carrefour, comme pour la circulation · la courbe d\'entrée se fait, la voiture ne saute plus au milieu de la courbe de sortie */ stepAgent(a, dt, choose);')

# ---------- R70 ----------
rep('    palm(HALF + 8 + r() * 20, a + r() * 8, r); palm(-HALF - 8 - r() * 20, a + r() * 8, r);',
    '    { let px = HALF + 8 + r() * 20, pz = a + r() * 8; const tx = HALF + 25, dl = Math.hypot(px - tx, pz); if (dl < 16) { const k = 16 / (dl || 1); px = tx + (px - tx) * k; pz *= k; } palm(px, pz, r); } /* V310.317 · R70 (« Vue Mer » : un palmier dans la tour Sea-View, plage est, x 425, z 0) : la tour (19 × 13 m, demi-diagonale 11,5 m) se pose après les palmiers · un palmier de la plage est tiré à moins de 16 m de son centre (demi-diagonale + houppier) est poussé à 16 m, sur le sable · mêmes tirages, aucun autre palmier ne bouge */ palm(-HALF - 8 - r() * 20, a + r() * 8, r);')

open(p, "w", encoding="utf-8").write(s)

# ---------- i18n : fr → en (en.json), en → de/es/pt/ru · format gardé, aucune clé écrasée ----------
FR_COMPTE = "J'ai déjà un compte"
FR_BORD = "Pousse vers le haut pour rouler, prends de la vitesse sur la piste et garde le pouce en haut pour décoller. En vol : haut = monter, bas = descendre, côtés = virer. TURBO = plein gaz."
FR_VOL = "Haut = monter · bas = descendre · côtés = virer. Pour atterrir : descends doucement au-dessus d'une piste, ou touche SORTIR pour sauter en parachute."
assert s.count(">" + FR_COMPTE + "</button>") == 1 and s.count("</b> " + FR_BORD + "`") == 1 and s.count("</b> " + FR_VOL + '"') == 1
EN_COMPTE = "I already have an account"
EN_BORD = "Push up to roll, build speed on the runway and keep your thumb up to take off. In flight: up = climb, down = descend, sides = turn. TURBO = full throttle."
EN_VOL = "Up = climb · down = descend · sides = turn. To land: come down gently over a runway, or tap EXIT to parachute out."
ADD = {
  "en": {FR_COMPTE: EN_COMPTE, "Avion.": "Plane.", "Avion de ligne.": "Airliner.", "Avion de chasse.": "Fighter jet.", FR_BORD: EN_BORD, FR_VOL: EN_VOL},
  "de": {EN_COMPTE: "Ich habe schon ein Konto", "Plane.": "Flugzeug.", "Airliner.": "Linienflugzeug.", "Fighter jet.": "Kampfjet.",
         EN_BORD: "Nach oben drücken zum Rollen, auf der Piste Tempo aufnehmen und den Daumen oben halten zum Abheben. Im Flug: oben = steigen, unten = sinken, Seiten = kurven. TURBO = Vollgas.",
         EN_VOL: "Oben = steigen · unten = sinken · Seiten = kurven. Zum Landen: sanft über einer Piste sinken oder RAUS tippen und mit dem Fallschirm abspringen."},
  "es": {EN_COMPTE: "Ya tengo una cuenta", "Plane.": "Avión.", "Airliner.": "Avión de línea.", "Fighter jet.": "Avión de caza.",
         EN_BORD: "Empuja hacia arriba para rodar, gana velocidad en la pista y mantén el pulgar arriba para despegar. En vuelo: arriba = subir, abajo = bajar, lados = girar. TURBO = a fondo.",
         EN_VOL: "Arriba = subir · abajo = bajar · lados = girar. Para aterrizar: baja suavemente sobre una pista, o toca SALIR para saltar en paracaídas."},
  "pt": {EN_COMPTE: "Já tenho uma conta", "Plane.": "Avião.", "Airliner.": "Avião de linha.", "Fighter jet.": "Caça.",
         EN_BORD: "Empurre para cima para rolar, ganhe velocidade na pista e mantenha o polegar para cima para decolar. Em voo: cima = subir, baixo = descer, lados = virar. TURBO = potência máxima.",
         EN_VOL: "Cima = subir · baixo = descer · lados = virar. Para pousar: desça devagar sobre uma pista, ou toque em SAIR para saltar de paraquedas."},
  "ru": {EN_COMPTE: "У меня уже есть аккаунт", "Plane.": "Самолёт.", "Airliner.": "Авиалайнер.", "Fighter jet.": "Истребитель.",
         EN_BORD: "Толкай вверх, чтобы катиться, набери скорость на полосе и держи палец вверху, чтобы взлететь. В полёте: вверх = набор высоты, вниз = снижение, в стороны = поворот. ТУРБО = полный газ.",
         EN_VOL: "Вверх = набор высоты · вниз = снижение · в стороны = поворот. Чтобы сесть: плавно снижайся над полосой или нажми ВЫХОД, чтобы прыгнуть с парашютом."},
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
for lg, kv in ADD.items():
    f = os.path.join(d, lg + ".json"); t = open(f, encoding="utf-8").read(); cur = json.loads(t); multi = "\n" in t.strip()
    new = [(k, v) for k, v in kv.items() if k not in cur]
    if not new: continue
    body = t.rstrip(); assert body.endswith("}")
    if multi:
        add = "".join(",\n " + json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1].rstrip() + add + "\n}" + t[len(body):]
    else:
        add = "".join("," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(v, ensure_ascii=False) for k, v in new)
        out = body[:-1] + add + "}" + t[len(body):]
    chk = json.loads(out); assert all(chk[k] == cur[k] for k in cur) and len(chk) == len(cur) + len(new)
    open(f, "w", encoding="utf-8").write(out); print(lg, "+", len(new))
print("ok lot L1 bis")
