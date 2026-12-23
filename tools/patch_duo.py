# Jeu à deux : 7 crochets dans index.html, tout le reste vit dans assets/duo.js, chargé seulement avec ?duo=<code> ou en touchant « Jouer à deux »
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
# 3. même heure et même météo que l'ami (écart nul quand on joue seul)
rep("function hourNow() { return (24 + 8 -", "function hourNow() { return (24 + 8 + (DUO && DUO.dh || 0) + 24 -")
rep("  if (G.wxForce != null) return G.wxForce;\n", "  if (G.wxForce != null) return G.wxForce;\n  if (DUO && DUO.wx != null) return DUO.wx; /* jeu à deux */\n")
# 4. pendant une course à deux, la course contre une voiture de la ville reste à l'écart
rep("  const R = G.race;\n  if (!R) {\n    if (LD.el", "  const R = G.race; if (R && R.duo) return; /* jeu à deux */\n  if (!R) {\n    if (LD.el")
# 5. la tuile du menu pause, seulement quand un relais existe et hors plateformes
rep('''      <button class="pm-t" id="sndT" type="button">''', '''      ${duoOffert() ? `<button class="pm-t pk" id="duoM" type="button" translate="no">${pmIcon("share")}<span>${duoNom()}</span></button>` : ""}
      <button class="pm-t" id="sndT" type="button">''')
rep('''  on("res", resume); on("stopG", stopMenu);''', '''  on("duoM", duoPanneau); on("res", resume); on("stopG", stopMenu);''')
# 6. le chargement
bloc = r'''/* JEU À DEUX · ?duo=<code de 8 signes> ou tuile « Jouer à deux » · sinon : rien n'est téléchargé, un seul test par image */
var DUO = { x: null, dh: null, wx: null, local: "", relais: "" /* adresse du relais en ligne : vide tant que Thomas n'a pas dit oui, et la tuile n'existe pas */ };
function duoOffert() { return !!(DUO && DUO.relais && (!PORTAL || DUO.local) && !CREATOR && P && !(typeof DREAM !== "undefined" && DREAM.on)); }
function duoNom() { return ({ fr: "Jouer à deux", en: "Play together", de: "Zu zweit spielen", es: "Jugar a dos", pt: "Jogar a dois", ru: "Играть вдвоём" })[LANG2 || LANG] || "Play together"; }
const DUO_A = { duo: DUO, get relais() { return DUO.relais; }, G, CARS, SKIN_TONES, sfx, makeCar, makeRide, makeHuman, lookOf, setClip, spinWheels, brakeLights, glowTexture, humains: HUMANS, NB, rc, show, resume, stat, menu: () => openMenu(), envoi: invSend,
  get lang() { return LANG2 || LANG; }, get P() { return P; }, get scene() { return scene; }, get camera() { return camera; }, get carMesh() { return carMesh; }, get meMesh() { return meMesh; }, get nightK() { return nightK; }, get humainsPrets() { return !!HQ.ready; }, get reve() { return !!DREAM.on; }, get balise() { return destBeacon; },
  heure: () => hourNow(), vitesseHeure: 24 / DAY_SECONDS, pluie: () => clamp(SNOW.k > 0.5 ? 0 : wxTarget(), 0, 1), occupe: () => !!((typeof TX !== "undefined" && TX.on) || actOn() || CINE.on || REXE.on || CY.on), vole: k => { const R = RIDES[k]; return !!(R && (R.plane || R.boat || !R.car && !/moto|scoot/.test(k))); }, compte: t => ldCount(t, true), gain: n => { addCash(n, true); try { saveNow(); } catch (e) {} },
  lien: c => (DUO.local ? location.origin + location.pathname : GAME_URL) + "?duo=" + c + "&p=" + pid() + (DUO.local ? "&relais=" + encodeURIComponent(DUO.local) : ""),
  nouveau: () => { const c = Array.from(crypto.getRandomValues(new Uint8Array(8)), v => "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[v & 31]).join(""); duoLance(c); stat("duo-invite"); return c; },
  arrete: () => { if (DUO.x) DUO.x.quitte(); DUO.x = null; duoAdresse(null); } };
function duoAdresse(c) { try { const u = new URL(location.href); if (c) u.searchParams.set("duo", c); else u.searchParams.delete("duo"); history.replaceState(history.state, "", u); } catch (e) {} } /* la page rechargée retrouve la même partie à deux */
function duoCharge(f) { if (window.CST_DUO) return f(); const sc = document.createElement("script"); sc.src = "assets/duo.js"; sc.onload = f; document.head.appendChild(sc); }
function duoLance(c) { DUO.x = window.CST_DUO(DUO_A, c); duoAdresse(c); }
function duoPanneau() { duoCharge(() => window.CST_DUO_PANNEAU(DUO_A)); }
try { const q = new URLSearchParams(location.search), code = q.get("duo") || "", ess = q.get("relais") || ""; if (/^wss?:\/\/(127\.0\.0\.1|localhost):\d+$/.test(ess)) DUO.relais = DUO.local = ess; /* un relais donné par l'adresse n'est accepté que sur la machine elle-même */
  if (/^[A-HJ-NP-Z2-9]{8}$/.test(code) && DUO.relais && (!PORTAL || DUO.local)) duoCharge(() => duoLance(code)); } catch (e) { console.warn("duo", e); }
'''
a = "window.__W = () => ({ SHUT, WALKERS,"; assert s.count(a) == 1; i = s.index(a); s = s[:i] + bloc + s[i:]
open(p, "w", encoding="utf-8").write(s); print("jeu à deux posé :", p)
