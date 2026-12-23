# Jeu à deux (prototype) : 3 crochets dans index.html, tout le reste vit dans assets/duo.js, chargé seulement avec ?duo=<code>
# usage : python3 tools/patch_duo.py index.html    (se rejoue sur une autre version du jeu, refuse si un repère a bougé ou s'il est déjà posé)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read(); assert "var DUO" not in s, "déjà posé"
def rep(a, b):
    global s
    c = s.count(a); assert c == 1, (c, a[:90]); s = s.replace(a, b)
# 1. à chaque image, après la conduite et avant le rendu (dernier petit pas seulement)
rep("beaconFx(destBeacon, dt); clwTick(dt);", "beaconFx(destBeacon, dt); clwTick(dt); if (L6 && DUO && DUO.x) try { DUO.x.tick(dT6); } catch (e) { if (!DUO.err) { DUO.err = 1; console.warn(\"duo\", e); } } /* jeu à deux */")
# 2. le point de l'ami sur la mini-carte
rep("const ht = hintTarget(), pulse = (Math.sin(performance.now() / 160) + 1) / 2;", "const ht = hintTarget(), pulse = (Math.sin(performance.now() / 160) + 1) / 2; if (DUO && DUO.x) try { DUO.x.carte(blip); } catch (e) {}")
# 3. le chargement, seulement avec un code dans l'adresse
bloc = r'''/* JEU À DEUX (prototype) · ?duo=<code de 8 signes> · sans ce code : rien n'est téléchargé, un seul test par image */
var DUO = { x: null, relais: "" /* adresse du relais en ligne : vide tant que Thomas n'a pas dit oui */ };
try { const q = new URLSearchParams(location.search), code = q.get("duo") || "", ess = q.get("relais") || ""; if (/^wss?:\/\/(127\.0\.0\.1|localhost):\d+$/.test(ess)) DUO.relais = ess; /* un relais donné par l'adresse n'est accepté que sur la machine elle-même */
  if (/^[A-HJ-NP-Z2-9]{8}$/.test(code) && DUO.relais) { const sc = document.createElement("script"); sc.src = "assets/duo.js"; sc.onload = () => { DUO.x = window.CST_DUO({ relais: DUO.relais, G, CARS, SKIN_TONES, sfx, makeCar, makeRide, makeHuman, lookOf, setClip, spinWheels, brakeLights, glowTexture, humains: HUMANS, get lang() { return LANG2 || LANG; }, get P() { return P; }, get scene() { return scene; }, get camera() { return camera; }, get carMesh() { return carMesh; }, get meMesh() { return meMesh; }, get nightK() { return nightK; }, get humainsPrets() { return !!HQ.ready; }, get reve() { return !!DREAM.on; } }, code); }; document.head.appendChild(sc); } } catch (e) { console.warn("duo", e); }
'''
a = "window.__W = () => ({ SHUT, WALKERS,"; assert s.count(a) == 1; i = s.index(a); s = s[:i] + bloc + s[i:]
open(p, "w", encoding="utf-8").write(s); print("jeu à deux posé :", p)
