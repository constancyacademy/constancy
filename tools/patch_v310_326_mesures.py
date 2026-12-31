#!/usr/bin/env python3
"""• Développeur · Multijoueur, 30.12.2026 · MES1, les étapes de mesure de l'essai de la tornade (fiche 23, point o bis, et fiche 25, étape 0 bis).
· 10 étapes : tempete-a-oui et tempete-a-non (entré en jeu), puis pour chaque groupe -livraison1 (1re livraison finie), -livraison2 (2e, ajoutée le 31.12 : La variante TORNADE2 arrive après la 1re paie), -5min (5 min jouées, page visible), -retour (jeu rouvert un autre jour).
· La liste de mesHit accepte « tempete-a- », « abri- » (étape R, • Développeur · Missions) et « boutique- » (fiche 25). Ces étapes-là partent une seule fois par appareil. Les autres ne changent pas.
· Robots, comptes d'essai et ?nostat=1 exclus, comme aujourd'hui (stat). Aucune étape pour CrazyGames, ?tempete=1, ?tempete=0 ni un ancien joueur.
Après patch_v310_326_tempete.py, et après patch_v310_326_abri.py quand les deux sont réunis. Usage : python3 tools/patch_v310_326_mesures.py index.html · rejouable."""
MARQUE = "function tqMesure("
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if MARQUE in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

# • Développeur · Missions pose la même ouverture de mesHit dans patch_v310_326_abri.py (branche chat-326) : si elle est déjà là, on n'y touche pas
SEUL = "tempete-a-" not in s.split("function mesHit(name) {")[1].split("\n")[0]
if SEUL: rep("|commande[23]-|c[23]-rappel-8s-1$)/.test(name)) return;", "|commande[23]-|c[23]-rappel-8s-1$|tempete-a-|abri-|boutique-)/.test(name)) return;")
if SEUL: rep("if (S.has(k)) return; S.add(k); fetch(VERIFY_URL + \"?action=ev&e=\"", "if (S.has(k)) return; S.add(k); if (/^(tempete-a-|abri-|boutique-)/.test(k) && mesVu(k)) return; fetch(VERIFY_URL + \"?action=ev&e=\"")
rep("function mesHit(name) {", """/* V310.326 · MES1 : ces étapes-là partent une seule fois par appareil */
function mesVu(k) { try { const L = JSON.parse(localStorage.getItem("cst-mes") || "[]"); if (L.includes(k)) return true; L.push(k); localStorage.setItem("cst-mes", JSON.stringify(L.slice(-200))); } catch (e) {} return false; }
/* essai de la tornade : l'étape porte le groupe, le tableau ne relie pas les étapes d'un joueur · d : { g, j : 1er jour en jeu, s : secondes jouées } */
const TPME = { d: null, t: 0, w: 0, vu: {} };
function tqEtape(q) { const T = TPME; if (T.vu[q]) return; T.vu[q] = 1; stat("tempete-a-" + T.d.g + (q ? "-" + q : "")); }
function tqGarde() { try { localStorage.setItem("cst-tempete", JSON.stringify(TPME.d)); } catch (e) {} }
function tqLit() { if (TPME.d) return true; const g = tqGroupe(); if (g !== "oui" && g !== "non") return false; let d = null; try { d = JSON.parse(localStorage.getItem("cst-tempete") || "null"); } catch (e) {} TPME.d = d && d.g === g ? d : { g }; return true; }
function tqMesure() { if (!G.started || G.mode !== "play" || !P || P.dream || CREATOR || !tqLit()) return; const T = TPME, d = T.d, n = performance.now(), dt = T.t ? Math.min(1, (n - T.t) / 1000) : 0; T.t = n;
  if (!d.j) { d.j = todayStr(); d.s = 0; tqGarde(); } tqEtape(""); if (document.hidden) return; d.s = (d.s || 0) + dt; if ((T.w += dt) > 10) { T.w = 0; tqGarde(); } if ((P.deliveries || 0) >= 1) tqEtape("livraison1"); if (P.deliveries >= 2) tqEtape("livraison2"); if (d.s >= 300) { if (!T.vu["5min"]) tqGarde(); tqEtape("5min"); } }
setTimeout(() => { try { if (!TEMP1.q && tqLit() && TPME.d.j && TPME.d.j !== todayStr()) tqEtape("retour"); } catch (e) {} }, 3000);
function mesHit(name) {""")
rep("updateCyclone = function (dt) { uy0(dt); try { HOR.tick(dt); }", "updateCyclone = function (dt) { uy0(dt); try { tqMesure(); } catch (e) {} try { HOR.tick(dt); }")

open(f, "w", encoding="utf-8").write(s)
print("mesures posées")
