# V310.227a (Expert marketing 8/12 12h55) : constancy.fr · sous le logo de l'écran d'entrée, une phrase qui reprend la promesse du réseau d'où vient le joueur (?s= de CETTE visite), et le vrai cadeau de bienvenue pour un nouveau joueur · stat accueil-source-vu-<code>
import sys, re
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "srcLine" not in s
a = """${PORTAL ? "" : '<p class="bootph">Le jeu où ta régularité fait le score.</p>'}"""
assert s.count(a) == 1
b = """${PORTAL ? "" : '<p class="bootph">' + srcLine() + '</p>'}"""
s = s.replace(a, b, 1)
F = r'''/* V310.227a (Expert marketing) : phrase d'accueil selon la source de cette visite · le cadeau de 5 000 $ est versé à la création de la partie (vrai) */
function srcLine() { try { const c = String(SRC_NOW || ""), M = { tt: "Tu viens de TikTok ? Ta ville t'attend.", ig: "Tu viens d'Instagram ? Ta ville t'attend.", ig1: "Tu viens d'Instagram ? Ta ville t'attend.", ig2: "Tu viens d'Instagram ? Ta ville t'attend.", yt: "Tu viens de YouTube ? Ta ville t'attend.", ytt: "Tu viens de YouTube ? Ta ville t'attend.", pod: "Tu viens du podcast ? Ta ville t'attend.", jvc: "Salut jeuxvideo.com. Ta ville t'attend." };
    if (!c || c === "direct" || LANG === "en") return "Le jeu où ta régularité fait le score.";
    const t = M[c] || "Ta ville t'attend."; let gift = ""; try { if (!store.load()) gift = '<br><span class="bpGift">Cadeau : +5 000 $ dès ta partie créée.</span>'; } catch (e) {}
    setTimeout(() => { try { stat("accueil-source-vu-" + c.replace(/[^a-z0-9]/g, "").slice(0, 12)); } catch (e) {} }, 0); return t.replace(/'/g, "&#39;") + gift; } catch (e) { return "Le jeu où ta régularité fait le score."; } }
'''
a2 = 'function titleScreen() {'
assert s.count(a2) == 1
s = s.replace(a2, F + a2, 1)
a3 = '.boot .bootsub{'
assert s.count(a3) == 1
s = s.replace(a3, '.boot .bootph .bpGift{color:#ffd36e;font-size:.85em;white-space:nowrap} ' + a3, 1)
s, n = re.subn(r'GAME_V = "310\.226"', 'GAME_V = "310.227"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("227a ok")
