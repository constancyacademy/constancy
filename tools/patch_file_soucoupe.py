#!/usr/bin/env python3
# FILE · LN8 · Regarder dehors depuis la soucoupe volante, avec l'œil
# Usage : python3 tools/patch_file_soucoupe.py index.html assets/i18n
# Demande : Thomas, 23.12 09h56 (« changer notre vision, l'œil, quand on est emporté par la secousse volante. Comme ça, on peut
# regarder les extérieurs sur la droite et sur la gauche. »)
# Avant : Pendant le trajet, l'œil ne changeait rien à l'image, et le doigt posé en bas de l'écran ne tournait pas la vue.
# Après : L'œil (touche V, molette, pincement aussi) passe à une vue à bord : On regarde à gauche, à droite, derrière, et en baissant
# la tête on se penche au-dessus du bord pour voir la ville défiler dessous. L'œil ramène la vue extérieure. Tout l'écran sert à
# tourner la tête. Aide affichée au premier trajet. La montée à bord et la dépose gardent leurs plans.
# Témoin : ?ln8=0. 0 dessin de plus.
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

if "FILE · LN8" in s:
    print("LN8 : déjà posé")
else:
    rep('function updateUfoRide(dt) {', r'''/* FILE · LN8 (Thomas, 23.12 09h56 : « changer notre vision, l'œil, quand on est emporté… regarder les extérieurs sur la droite et sur la gauche ») : l'œil passe à une vue à bord de la soucoupe · ?ln8=0 pour couper */
const LN8 = !/[?&]ln8=0\b/.test(location.search);
function ufoEye(v) { const R = G.ufoRide; if (!LN8 || !R) return false; const on = v == null ? !R.ob : v === 3; if (on !== !!R.ob) { R.ob = on; R.orb = false; G.lookYaw = 0; G.lookPitch = 0; const vb = $("viewBtn"); if (vb) vb.classList.toggle("on", on); if (on) stat("ovni-vue-a-bord"); } document.body.classList.remove("ufotip"); return true; }
function ufoEyeCam(R, M, ft, dt) { /* vue à bord, de l'envol à la descente · vrai si la caméra est posée */
  if (!LN8) return false; const [T1, T2, T3, T4] = R.T, on = !!R.ob && ft >= T1 && ft < T4 - 1.5; if (meMesh && R.obv !== on) { R.obv = on; meMesh.visible = !on; }
  if (ft >= T2 + 3.5 && !R.tip8) { R.tip8 = 1; if (!(P.ufoTip > 1)) { P.ufoTip = (P.ufoTip || 0) + 1; document.body.classList.add("ufotip"); help0("<b>Touche l'œil</b> pour regarder dehors depuis la soucoupe. Glisse pour tourner la tête.", 6); setTimeout(() => document.body.classList.remove("ufotip"), 6200); } }
  if (!on) return false;
  const yaw = M.rotation.y + (G.lookYaw || 0), pit = clamp((G.lookPitch || 0) * 1.1 + 0.16, -1.1, 1.15), q = clamp((pit - 0.2) / 0.5, 0, 1), dn = R.obd = R.obd == null ? q : R.obd + (q - R.obd) * Math.min(1, dt * 5), r = 2.9 + dn * 4.9, sx = Math.sin(yaw), cz = Math.cos(yaw); /* tête baissée : on se penche au-dessus du bord */
  camera.position.set(M.position.x + sx * r, M.position.y + 2.6 - dn * 1.5, M.position.z + cz * r); camera.lookAt(camera.position.x + sx * Math.cos(pit) * 10, camera.position.y - Math.sin(pit) * 10, camera.position.z + cz * Math.cos(pit) * 10); return true; }
function updateUfoRide(dt) {''')
    rep('const loc = (x, y, z) => new THREE.Vector3(x, y, z).applyMatrix4(M.matrixWorld);\n    if (ft < T1) {',
        'const loc = (x, y, z) => new THREE.Vector3(x, y, z).applyMatrix4(M.matrixWorld);\n    if (ufoEyeCam(R, M, ft, dt)) fv = window.innerWidth < window.innerHeight ? 78 : 68; /* FILE · LN8 */\n    else if (ft < T1) {')
    rep('if (e.clientY < window.innerHeight * (e.pointerType === "mouse" ? 0.58 : 0.62) ||', 'if ((LN8 && G.ufoRide) || e.clientY < window.innerHeight * (e.pointerType === "mouse" ? 0.58 : 0.62) ||')
    rep('if (joyId === null && G.mode === "play" && (e.buttons & 1) && e.pointerType !== "mouse"', 'if (joyId === null && !(LN8 && G.ufoRide) && G.mode === "play" && (e.buttons & 1) && e.pointerType !== "mouse"')
    rep('$("viewBtn").addEventListener("click", () => { G.camView = ', '$("viewBtn").addEventListener("click", () => { if (ufoEye()) return; G.camView = ')
    rep('const setV = v => { G.camView = v;', 'const setV = v => { if (ufoEye(v)) return; G.camView = v;')
    # fin du trajet : l'œil reprend l'état de la vue choisie avant
    rep('U.beam.visible = false; G.ufoRide = null; UFO.leave = {', 'U.beam.visible = false; G.ufoRide = null; if (LN8) { const vb = $("viewBtn"); if (vb) vb.classList.toggle("on", !!G.fpv); document.body.classList.remove("ufotip"); if (meMesh) meMesh.visible = true; } UFO.leave = {')
    rep('body.ufoon #minimap{visibility:hidden!important;pointer-events:none!important}', 'body.ufoon #minimap{visibility:hidden!important;pointer-events:none!important}body.ufoon.ufotip #help{visibility:visible!important}')
    open(p, "w", encoding="utf-8").write(s)
    print("LN8 : posé (8 remplacements) · témoin ?ln8=0")

K = {
  "Touche l'œil": ["Tap the eye", "Tippe auf das Auge", "Toca el ojo", "Toque no olho", "Нажми на глаз"],
  "pour regarder dehors depuis la soucoupe. Glisse pour tourner la tête.": ["to look outside from the saucer. Drag to turn your head.", "und schau aus der Untertasse hinaus. Wische, um den Kopf zu drehen.", "para mirar afuera desde el platillo. Desliza para girar la cabeza.", "para olhar para fora do disco. Deslize para virar a cabeça.", "чтобы смотреть наружу из тарелки. Проведи, чтобы повернуть голову."],
}
if len(sys.argv) > 2:
    d = sys.argv[2]; n = 0
    for i, l in enumerate(["en", "de", "es", "pt", "ru"]):
        f = os.path.join(d, l + ".json"); raw = open(f, encoding="utf-8").read(); J = json.loads(raw); c = 0
        for fr, t in K.items():
            k = fr if l == "en" else t[0]
            if k in J: continue
            q = raw.rindex("}"); raw = raw[:q].rstrip() + "," + json.dumps(k, ensure_ascii=False) + ":" + json.dumps(t[i], ensure_ascii=False) + raw[q:]; c += 1
        if c: json.loads(raw); open(f, "w", encoding="utf-8").write(raw); n += c
    print("LN8 : dictionnaires,", n, "textes ajoutés")
