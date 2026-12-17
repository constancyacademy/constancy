#!/usr/bin/env python3
# V310.292 · portail GameDistribution (grande sortie du 20-21.12, ordre de Thomas 17.12 17h53)
#  · même famille de SDK que GameMonetize (événements SDK_GAME_PAUSE / SDK_GAME_START) : gmInter sert les deux
#  · gdsdk.showAd("interstitial") aux mêmes moments que GameMonetize (départ, après une livraison, fin du prologue), pause + son coupé
#  · porte « nomail » : aucun mail, aucun lien, zéro code de paiement (tools/mkportail.py gd)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

rep('gm: { door: "nomail", s: "gm", n: "GameMonetize" } /* V310.248a */ };',
    'gm: { door: "nomail", s: "gm", n: "GameMonetize" } /* V310.248a */, gd: { door: "nomail", s: "gd", n: "GameDistribution" } /* V310.292 */ };')
rep('PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm")', 'PORTAL === "gp" || PORTAL === "gs" || PORTAL === "gm" || PORTAL === "gd")', 4)
rep('PORTAL !== "gs" && PORTAL !== "gm")', 'PORTAL !== "gs" && PORTAL !== "gm" && PORTAL !== "gd")', 2)
rep('if (PORTAL === "gm" && !gmInter.started && !CREATOR)', 'if ((PORTAL === "gm" || PORTAL === "gd") && !gmInter.started && !CREATOR)')
rep('function gmInter(why) { const k = window.sdk; if (PORTAL !== "gm" || CREATOR || !k || typeof k.showBanner !== "function" || pgInter.busy) return;',
    'function gmInter(why) { const gd = PORTAL === "gd", k = gd ? window.gdsdk : window.sdk; if ((PORTAL !== "gm" && !gd) || CREATOR || !k || typeof (gd ? k.showAd : k.showBanner) !== "function" || pgInter.busy) return;')
rep('try { k.showBanner(); } catch (e) { end(); return; }',
    'try { if (gd) { const pr = k.showAd("interstitial"); if (pr && pr.catch) pr.catch(() => end()); } else k.showBanner(); } catch (e) { end(); return; }')
rep('function pgInter() { if (PORTAL === "gm") return gmInter();', 'function pgInter() { if (PORTAL === "gm" || PORTAL === "gd") return gmInter();')

open(P, "w", encoding="utf-8").write(s)
print("ok")
