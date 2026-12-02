# V310.164 (suite) · tâche 1c de l'expert jeu : sur constancy.fr, un NOUVEAU visiteur ne télécharge plus avant le rêve ce qui ne sert pas au rêve
# Le chargement léger des plateformes (CG_LATER : ferme, faune, Mont, parc, lieux de la campagne, leurs modèles et sons) s'applique aussi au site pour un visiteur sans partie
# Différence avec les plateformes : tout repart dès le DÉBUT DU RÊVE (le rêve, puis le miroir, laissent 40 s pour le construire), pas seulement en jeu · ?cgall=1 pour tout charger
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)
rep('CGL = { on: /^(cg|pg|y8|pk|ng)$/.test(PORTAL || "") /* V310.157 : chargement léger sur toutes les plateformes sans e-mail */ && !CREATOR',
    'CGL = { site: !PORTAL && !CREATOR && !(() => { try { return store.load(); } catch (e) { return true; } })(), on: (/^(cg|pg|y8|pk|ng)$/.test(PORTAL || "") || (!PORTAL && !(() => { try { return store.load(); } catch (e) { return true; } })())) /* V310.157 : chargement léger sur toutes les plateformes sans e-mail · V310.164 : et sur constancy.fr pour un nouveau visiteur, jusqu\'au début du rêve */ && !CREATOR')
rep('function cgLater() { if (!CGL.on || CGL.p || G.mode !== "play") return;',
    'function cgLater() { if (!CGL.on || CGL.p || (G.mode !== "play" && !(CGL.site && ((typeof DREAM !== "undefined" && DREAM.on) || (typeof MIR !== "undefined" && MIR.on) || G.started)))) return; /* V310.164 : sur le site, tout repart au début du rêve */')
open(p, "w", encoding="utf-8").write(s); print("OK site léger", p)
