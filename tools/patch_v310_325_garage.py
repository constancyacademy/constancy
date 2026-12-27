#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · Écran des accessoires, fumée de l'ancienne voiture, réparation payante au garage (retour de Thomas, 27.12 à 16h25).
· Accessoires : la vitrine montre le véhicule qu'on conduit (avant : toujours la voiture personnelle garée), avec toutes ses pièces. Une pièce cachée par le tri de la ville (roues, puis voiture entière quand elle était loin) restait cachée dans la vitrine. Carrosserie sans la neige, pour voir la couleur et l'accessoire. Téléphone couché : la voiture tient en entier dans l'écran.
· Fumée : la voiture abîmée ne fume que moteur en marche, donc quand on la conduit. Dès qu'on prend un autre véhicule, les bouffées de l'ancien disparaissent (moteur et pneus).
· Garage : on arrive avec une voiture abîmée, le prix s'affiche, on répare ou on passe. Le prix suit les dégâts et la voiture. Avant : réparation faite sans demander, au prix de ce qui restait en poche, gratuite en mode développeur.
· repCarte({ titre, txt, prix, ok, non }) est réutilisable (EAU1, voiture tombée à l'eau).
?garage325=0 pour revenir. Usage : python3 tools/patch_v310_325_garage.py index.html · rejouable."""
MARQUE = "const GAR3 = "
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function dmgSmkClear() {", """/* V310.325 · accessoires, fumée, réparation payante · ?garage325=0 */
const GAR3 = { on: !/[?&]garage325=0\\b/.test(location.search), cm: null };
/* véhicule changé : la fumée de l'ancien ne passe pas sur le nouveau */
function garFumee() { if (!GAR3.on || GAR3.cm === carMesh) return; GAR3.cm = carMesh; if (!carMesh) return; dmgSmkClear(); for (const q of TSMK.pool) if (q) q.visible = false; }
/* prix : 50 $ au moins, suit les dégâts (0 à 1) et le prix de la voiture */
function repPrix(lv, id) { const c = CARS.find(x => x.id === (id || P.car)); return Math.max(50, Math.round(lv * (400 + Math.min(1600, ((c && c.price) || 0) * 0.002)) / 10) * 10); }
function repPaye(prix) { if ((P.cash || 0) < prix && !CREATOR) return false; P.cash = Math.max(0, (P.cash || 0) - prix); G.shownCash = P.cash; return true; }
/* la carte de réparation, pour le garage et tout autre lieu */
function repCarte(o) { const peut = CREATOR || (P.cash || 0) >= o.prix, F = n => LANG === "en" ? "$" + fmt(n) : fmtSp(n) + "\\u202f$"; setMode("menu");
  show(`<div class="panel"><div class="kicker">${o.lieu || shT("Garage", "Garage")}</div><h2>${o.titre}</h2><p class="lead">${o.txt}</p>
    <div class="row"><button class="btn pink" id="repOk" ${peut ? "data-focus" : "disabled style=\\"opacity:.45\\""} type="button">${peut ? shT("Réparer", "Repair") + " · " + F(o.prix) : shT("Il te manque ", "You need ") + F(o.prix - (P.cash || 0)) + (LANG === "en" ? " more" : "")}</button><button class="btn alt" id="repNon" ${peut ? "" : "data-focus"} type="button">${shT("Plus tard", "Later")}</button></div></div>`, "clear");
  on("repOk", () => { if (!repPaye(o.prix)) return; try { sfx.cash && sfx.cash(); } catch (e) {} resume(); o.ok(); try { saveNow(); } catch (e) {} }); on("repNon", () => { resume(); if (o.non) o.non(); }); }
function repGarage() { const prix = repPrix(dmgLevel()), k = P.car; GARAGE.cool = 30; GARAGE.t = 0; if (G.gpsDest === "garage") G.gpsDest = null; G.car.v = 0; try { stat("garage-devis"); } catch (e) {}
  repCarte({ titre: shT("Ta voiture est abîmée", "Your car is damaged"), txt: shT("Carrosserie redressée, plus de fumée : elle repart comme neuve.", "Body straightened, no more smoke: good as new."), prix,
    ok: () => { if (P.dmgs && P.dmgs[k]) P.dmgs[k].length = 0; DMG.dirty = true; DMG.warned = 0; dmgSmkClear(); try { stat("garage-repare"); } catch (e) {} help(shT(`<b>Voiture réparée.</b> −${fmtSp(prix)}\\u202f$`, `<b>Car repaired.</b> −$${fmt(prix)}`), 5); } }); }
function dmgSmkClear() {""")
rep("if (DMG.rt < 0.5) return true; DMG.rt = 0;\n", "if (DMG.rt < 0.5) return true; DMG.rt = 0; if (GAR3.on) { repGarage(); return true; }\n")
rep("function dmgTick(dt) { if (DMG.off || !P) return;", "function dmgTick(dt) { if (DMG.off || !P) return; garFumee();")
rep("DMG.smT -= dt; if (bb && lv >= 0.5", "DMG.smT -= dt; if (bb && !(GAR3.on && m !== carMesh) && lv >= 0.5")
rep('help(shT("<b>Voiture abîmée.</b> Le garage la répare : GPS, Garage.", "<b>Your car is damaged.</b> The garage fixes it: GPS, Garage."), 5);', 'const px = GAR3.on ? repPrix(dmgLevel()) : 0; help(px ? shT(`<b>Voiture abîmée.</b> Le garage la répare pour ${fmtSp(px)}\\u202f$ : GPS, Garage.`, `<b>Your car is damaged.</b> The garage fixes it for $${fmt(px)}: GPS, Garage.`) : shT("<b>Voiture abîmée.</b> Le garage la répare : GPS, Garage.", "<b>Your car is damaged.</b> The garage fixes it: GPS, Garage."), 5);')

# la vitrine : le véhicule conduit, entier, sans neige
rep('let src = (G.parked && G.parked.mesh) || carMesh; if (!src || !src.userData || !src.userData.isCar) src = null;', 'const VV = GAR3.on ? vCur() : null; let src = (VV && VV.mesh) || (G.parked && G.parked.mesh) || carMesh; if (!src || !src.userData || !(src.userData.isCar || VV)) src = null;')
rep('try { if (src) { car = src.clone(true); car.traverse(o => {', 'try { if (src) { car = src.clone(true); if (GAR3.on) vitEntiere(car); car.traverse(o => {')
rep("function shopPreviewModel(g) {", """/* V310.325 : toutes les pièces redeviennent visibles pour la vitrine (le tri de la ville les avait ôtées du dessin), sans conducteur ni neige */
function vitSec(m) { if (Array.isArray(m)) return m.map(vitSec); if (!m || m.isShaderMaterial || m.transparent || (m.userData && (m.userData.gShop || m.userData.noSnow))) return m; const D = GAR3.sec || (GAR3.sec = new Map()); let c = D.get(m); if (!c) { c = m.clone(); if (Object.prototype.hasOwnProperty.call(m, "onBeforeCompile")) c.onBeforeCompile = m.onBeforeCompile; c.userData.noSnow = true; D.set(m, c); } if (c.color && m.color) c.color.copy(m.color); return c; }
function vitEntiere(car) { car.visible = true; const vieux = []; car.traverse(o => { if (o.isSkinnedMesh || (o.userData && o.userData.tlod)) { vieux.push(o); return; } if (o.isMesh) { o.layers.mask = 1; if (!(o.userData && o.userData.gShop)) o.material = vitSec(o.material); } }); vieux.forEach(o => { if (o.parent) o.parent.remove(o); }); }
function shopPreviewModel(g) {""")
rep(".gvit canvas{display:block;width:100%;height:auto;aspect-ratio:13/9}", ".gvit canvas{display:block;width:100%;height:auto;aspect-ratio:13/9}\n@media(orientation:landscape) and (max-height:560px){.gvit canvas{width:auto;height:52vh;max-width:100%;margin:0 auto}}")
open(f, "w", encoding="utf-8").write(s); print("posé")
