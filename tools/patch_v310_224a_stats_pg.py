# V310.224a (Directeur 8/12 11h10 : « aucun vrai joueur pg dans notre tableau depuis 214 ») : sur les plateformes, la ligne joueur (action=pl) part aussi par une image si fetch est refusé par le cadre (CSP connect-src), et porte l'identifiant de la plateforme Playgama (&pf=playgama, qa_tool…) pour séparer vrais joueurs et robots
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "&pf=" not in s
a = '+ (plTest() ? "&t=1" : "");\n    fetch(VERIFY_URL + q, { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(() => {});'
assert s.count(a) == 1
b = '+ (plTest() ? "&t=1" : "") + (PORTAL === "pg" ? "&pf=" + encodeURIComponent(String((PSDK.pg && PSDK.pg.platform && PSDK.pg.platform.id) || "inconnu")).slice(0, 24) : "");\n    const plImg = () => { try { const im = new Image(); im.src = VERIFY_URL + q + "&via=img"; (window.__plImg = window.__plImg || []).push(im); if (!PL.viaImg) { PL.viaImg = 1; window.__stats.push("pl-via-image"); } } catch (e) {} }; /* V310.224a : cadre qui refuse fetch → image */\n    try { fetch(VERIFY_URL + q, { mode: "no-cors", keepalive: true, cache: "no-store" }).catch(plImg); } catch (e) { plImg(); }'
s = s.replace(a, b, 1)
import re
s, n = re.subn(r'GAME_V = "310\.223"', 'GAME_V = "310.224"', s); assert n >= 1
open(p, "w", encoding="utf-8").write(s); print("224a ok")
