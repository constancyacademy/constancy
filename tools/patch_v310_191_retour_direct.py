# V310.191 · demande du Directeur (5/12 10h58) : la QA CrazyGames de V310.189 a mesuré 22,8 Mo avant loadingStop (V310.188 : 14,1 Mo) → « Game is not eligible for mobile homepage (>20MB) »
# CAUSE MESURÉE (tests/barre_fin.js, SDK CrazyGames simulé, serveur compressé comme leur CDN) : nouveau joueur 15,1 Mo (188) / 15,7 Mo (190, avec la musique) · JOUEUR QUI REVIENT (la QA) :
# aucun loadingStop tant qu'il ne touche pas « C'est parti » sur l'écran de série « Tu es revenu » → le téléchargement de la suite continuait et était compté (188 comme 189/190)
# 1) plateformes : plus d'écran de série entre le chargement et la conduite (lot zéro blocage du Directeur) · la prime est versée comme avant, la série s'affiche en bandeau doré en jeu, la partie démarre seule
# 2) loadingStop dès que l'écran de chargement s'en va, quel que soit le chemin (jamais suspendu à un clic)
import re, sys
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('function welcomeBack() {\n',
    'function welcomeBack() {\n  if (PORTAL) { /* V310.191 : plateformes, aucun écran avant la conduite · la série en bandeau doré, la partie démarre seule */ G.newDay = false; stat("ecran-retour-direct"); const n = P.streakDays || 1; { const t = todayStr(); if (!P.playDates) P.playDates = []; if (!P.playDates.includes(t)) P.playDates.push(t); } const ph = G.pendingHelp; G.pendingHelp = null; try { cj2Back(); } catch (e) {} setTimeout(() => { try { notify("gold", `<b>${n > 1 ? `Jour ${n} d\'affilée` : "Te revoilà"}</b>` + (ph ? `<br>${ph}` : ""), 6); } catch (e) {} }, 2500); P.mePos || P.carPos ? startPlay() : startPlayHome(); return; }\n')
LS = ' try { if (PSDK.cg && !PSDK.ready) { PSDK.ready = true; PSDK.cg.game.loadingStop(); } } catch (e) {} /* V310.191 : loadingStop dès que l\'écran de chargement s\'en va */'
rep('stat("portail-libere-" + (sc || "x"));', 'stat("portail-libere-" + (sc || "x"));' + LS)
rep('ov.style.transition = "opacity .6s .3s"; /* V310.189', LS + ' ov.style.transition = "opacity .6s .3s"; /* V310.189')
rep('const GAME_V = "310.190";', 'const GAME_V = "310.191";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612051430', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
print('V310.191 appliqué')
