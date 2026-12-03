# V310.175 (ex-V310.172 de l'expert, renuméroté le 3/12 17h30 car la conversation Jeu a pris 172-174) · savoir si la barre « figée » à 96-97 % est un onglet caché ou un vrai blocage.
# Le temps passé onglet caché pendant le chargement est ajouté à « Accueil · X % · N s » : « Accueil · 96 % · 182 s · caché 150 s » (à partir de 3 s cachées). Rien ne change à l'image.
import sys, re
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('try { PL.nl = +(sessionStorage.getItem("cst-pl-nl") || 0) + 1;',
    'const PLHID = { ms: 0, t: (typeof document !== "undefined" && document.hidden) ? performance.now() : 0 }; try { document.addEventListener("visibilitychange", () => { const n = performance.now(); if (document.hidden) { if (!PLHID.t) PLHID.t = n; } else if (PLHID.t) { PLHID.ms += n - PLHID.t; PLHID.t = 0; } }); } catch (e) {} function plHidTxt() { try { const n = performance.now(), cur = PLHID.t && n - PLHID.t > 2000 ? n - PLHID.t : 0, h = PLHID.ms + cur; return h >= 3000 ? " · caché " + Math.round(h / 1000) + " s" : ""; } catch (e) { return ""; } } try { window.__plHidTxt = plHidTxt; } catch (e) {} /* V310.175 (expert) : temps passé onglet caché pendant le chargement */\ntry { PL.nl = +(sessionStorage.getItem("cst-pl-nl") || 0) + 1;')
rep('window.__plPct + " % · " + Math.round(performance.now() / 1000) + " s" : ""',
    'window.__plPct + " % · " + Math.round(performance.now() / 1000) + " s" + plHidTxt() : ""')
s, k = re.subn(r'const GAME_V = "310\.\d+";', 'const GAME_V = "310.175";', s); assert k == 1, 'GAME_V'
open(p, "w", encoding="utf-8").write(s); print("OK accueil caché", p)
