#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · PLANTAGE2 : la page qui se recharge seule à l'horizontale, jeu ouvert depuis l'écran d'accueil (Thomas, 27.12, 17h27).
Cause NON prouvée (pas reproduite au cloud, aucune fuite de mémoire sur 7 rotations). Ce lot ne prétend pas la corriger. Il fait trois choses :
1. Moins de pics : une rotation qui n'a rien changé (ou une rafale d'événements d'iOS) ne refabrique plus les images de rendu.
2. Si ça coupe quand même : au retour, la partie reprend toute seule après l'écran d'entrée, sans repasser par l'accueil. Deux coupures en une heure = la partie suivante démarre en mode allégé (il existait, mais seulement pour une coupure dans les 45 premières secondes).
3. On saura : l'étape au tableau dit en plus application ou navigateur, délai avant la réouverture (court = rechargée seule), rotation dans les 15 dernières secondes. Aucune donnée personnelle.
?coupure=0 pour couper. Usage : python3 tools/patch_v310_325_coupure.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const CPR = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("""const LIGHT = (() => { let c = false; try { c = localStorage.getItem("cstBoot") === "1";""", r"""/* V310.325 (PLANTAGE2) · la partie d'avant s'est-elle coupée seule, au téléphone ? · ?coupure=0 */
const CPR = (() => { const r = { on: PHONE && !/[?&]coupure=0\b/.test(location.search), jeu: false, seul: false, n: 0, d: 0, rot: 0 }; if (!r.on) return r; try { const K = "constancy-vivant", a = sessionStorage.getItem(K), b = localStorage.getItem(K), w = a || b; if (!w) return r; const q = w.split("|"); r.d = Date.now() - (+q[1] || 0); r.jeu = q[0] === "jeu" && !!q[2] && r.d < 864e5 && (!!a || r.d > 6000);
    if (r.jeu) { r.seul = !!a && r.d < 60000; const L = (JSON.parse(localStorage.getItem("cst-coupures") || "[]") || []).filter(t => Date.now() - t < 36e5); L.push(Date.now()); r.n = L.length; localStorage.setItem("cst-coupures", JSON.stringify(L.slice(-5))); if (r.seul && r.n < 4) sessionStorage.setItem("cst-reprise", "1"); } } catch (e) {} return r; })();
const LIGHT = (() => { let c = false; try { c = localStorage.getItem("cstBoot") === "1" || CPR.n >= 2;""")

rep("""/* V310.324 (PLANTAGE1) : quand, où et dans quelle vue la partie d'avant s'est coupée toute seule */ } }""",
    """/* V310.324 (PLANTAGE1) : quand, où et dans quelle vue la partie d'avant s'est coupée toute seule */ if (CPR.jeu) { stat("coupe-retour-" + (CPR.d < 15000 ? "15s" : CPR.d < 60000 ? "1min" : "plus") + "-" + (q[4] || "web")); if (CPR.n >= 2) stat("coupe-mode-allege"); } } }""")
rep("""+ "|" + ou + "|" + GAME_V; localStorage.setItem(LIVE, v);""", """+ "|" + ou + "|" + GAME_V + (CPR.on ? "|" + (navigator.standalone || matchMedia("(display-mode: standalone)").matches || matchMedia("(display-mode: fullscreen)").matches ? "app" : "web") + (innerWidth > innerHeight ? "-h" : "-v") + (CPR.rot && performance.now() - CPR.rot < 15000 ? "-tourne" : "") : ""); localStorage.setItem(LIVE, v);""")
rep("""let RSZ = 0; window.addEventListener("resize", () => { clearTimeout(RSZ); RSZ = setTimeout(resize, 220); }); window.addEventListener("orientationchange", () => { clearTimeout(RSZ); RSZ = setTimeout(resize, 420); });""",
    """let RSZ = 0, RSW = 0, RSH = 0; /* V310.325 (PLANTAGE2) : même taille = rien à refabriquer */ const rszUtile = () => { const w = window.innerWidth, h = window.innerHeight, r = renderer ? renderer.getPixelRatio() : 0; if (CPR.on && renderer && w === RSW && h === RSH && renderer.domElement.width === Math.floor(w * r) && renderer.domElement.height === Math.floor(h * r)) return; RSW = w; RSH = h; resize(); };
window.addEventListener("resize", () => { clearTimeout(RSZ); RSZ = setTimeout(rszUtile, 220); }); window.addEventListener("orientationchange", () => { CPR.rot = performance.now(); clearTimeout(RSZ); RSZ = setTimeout(rszUtile, 420); });""")
open(f, "w", encoding="utf-8").write(s); print("posé")
