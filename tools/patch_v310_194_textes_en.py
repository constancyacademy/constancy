# V310.194 · porte « 0 texte français » du Directeur (5/12 15h35, Thomas : « des textes qui figurent encore en français… pas que sur Y8 »)
# Le test (tests/temps_mort.js … textes : Jour 1 complet + menu, carte, carte 3D, téléphone, boutique · tout texte affiché ou dessiné relevé) a trouvé 105 textes français sur la porte
# CrazyGames, presque tous DESSINÉS dans le monde 3D (panneaux de route, enseignes, écrans géants, panneaux des dinosaures, bulles des passants, message de Thomas)
# et 4 messages du fil social : le dictionnaire anglais avait déjà la plupart de ces phrases, mais le dessin sur les textures ne passait pas par lui.
# 1) tout texte dessiné passe par la traduction (avec une version en majuscules du dictionnaire pour les enseignes), et les textes coupés en lignes sont traduits AVANT la coupe
#    (écrans géants, bulles, panneaux des dinosaures, fil social) · 2) les phrases qui manquaient sont ajoutées au dictionnaire · constancy.fr (français) ne change pas
# 3) Thomas 16h03 : sur constancy.fr, l'écran titre prend toujours le thème synthwave (le rock retiré du tirage)
import re, sys, json
P = 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n: sys.exit('introuvable (%d) : %s' % (c, a[:90]))
    s = s.replace(a, b)
rep('  if (I18N.cache.size > 20000) I18N.cache.clear(); I18N.cache.set(t, r); return r; }',
    '''  if (I18N.cache.size > 20000) I18N.cache.clear(); I18N.cache.set(t, r); return r; }
/* V310.194 : les textes dessinés (enseignes, panneaux, écrans, bulles) passent aussi par la traduction · version en majuscules du dictionnaire pour les enseignes */
function TRX(t) { try { if (LANG !== "en" || !I18N.d || typeof t !== "string" || !t || !/[a-zA-Zà-ÿ]{2}/.test(t)) return t; const o = trText(t); if (o !== t) return o; if (t === t.toUpperCase()) { const U = I18N.U || (I18N.U = (() => { const m = new Map(); for (const k in I18N.d) { const v = I18N.d[k]; if (typeof v === "string") m.set(k.toUpperCase(), v.toUpperCase()); } return m; })()); const nums = t.match(I18N.NUM) || [], u = U.get(t.trim().replace(I18N.NUM, "#")); if (u) { let i = 0; return u.replace(/#/g, () => (nums[i++] != null ? nums[i - 1] : "#")); } } return t; } catch (e) { return t; } }
if (LANG === "en") { try { const C = CanvasRenderingContext2D.prototype; for (const f of ["fillText", "strokeText", "measureText"]) { const o = C[f]; C[f] = function (t, ...a) { return o.call(this, TRX(t), ...a); }; } } catch (e) {} }''')
rep('function bigScreenDraw(S, line, th) {', 'function bigScreenDraw(S, line, th) { line = TRX(line); /* V310.194 : traduit avant la coupe en lignes */')
rep('function bubbleText(sp, txt, hot, who) {', 'function bubbleText(sp, txt, hot, who) { txt = TRX(txt); /* V310.194 */')
rep('const words = txt.split(" "); let line = "", y = 150;', 'const words = TRX(txt).split(" "); let line = "", y = 150; /* V310.194 */')
rep('function feedPost(who, text, opt = {}) {', 'function feedPost(who, text, opt = {}) { text = TRX(text); /* V310.194 : traduit avant d\'être coupé dans le bandeau */')
rep('const THEMES = [["assets/mus_rock.mp3", 29.0909], ["assets/mus_theme.mp3", 38.4]]', 'const THEMES = [["assets/mus_theme.mp3", 38.4]] /* V310.194 (Thomas, 5/12 16h03) : toujours le thème synthwave */')
rep('const GAME_V = "310.193";', 'const GAME_V = "310.194";')
open(P, 'w', encoding='utf-8').write(s)
w = open('sw.js', encoding='utf-8').read(); w = re.sub(r"constancy-\d{12}", 'constancy-202612051730', w, count=1); open('sw.js', 'w', encoding='utf-8').write(w)
ADD = {
 "CAFÉ": "CAFE", "CRÈME": "CREAM", "SOLÈNE": "SOLENE", "ENTRÉE": "ENTRANCE", "F# · Est": "F# · East", "Est": "East",
 "LES TERRES · # KM": "THE LANDS · # KM", "LES TERRES · #,# KM": "THE LANDS · #.# KM", "PTÉRODACTYLES": "PTERODACTYLS", "VOLIÈRE": "AVIARY",
 "ZONE # · ESPÈCE HYBRIDE · ACCÈS INTERDIT": "ZONE # · HYBRID SPECIES · NO ENTRY", "PÉRIPHÉRIQUE · F# · AÉROPORT": "RING ROAD · F# · AIRPORT",
 "Il y a # millions d'années. # mètres de long. Sa morsure broyait les os.": "# million years ago. # metres long. Its bite crushed bones.",
 "# mètres du nez à la queue. Il mangeait toute la journée, sans jamais s'arrêter.": "# metres from nose to tail. It ate all day long, without ever stopping.",
 "Bienvenue à": "Welcome to", "Ouvert dès # h.": "Open from # am.",
 "Un jeune a porté les cartons de mon voisin jusqu'à chez lui. Sans rien demander. Ça existe encore. ❤️": "A young guy carried my neighbour's boxes all the way home. Didn't ask for anything. That still happens. ❤️",
 "#e voisin aidé par le livreur du quartier. Les petits gestes réguliers font les bonnes villes. 🤝": "Neighbour no. # helped by the local courier. Small, regular gestures make good cities. 🤝",
 "# défis du jour réussis. Un petit truc chaque jour, et regardez où il en est. 💪": "# daily challenges done. One small thing every day, and look where he is now. 💪",
 "# matins d'affilée que je le croise en train de courir sur le front de mer. Ça force le respect. 🌅": "# mornings in a row I've seen him running on the seafront. Respect. 🌅",
 "Séisme ce matin : la ville a tremblé, personne n'est blessé. Les livreurs ont gardé leur sang-froid. 🌍": "Earthquake this morning: the city shook, nobody hurt. The couriers kept their cool. 🌍",
 "Un météore vient de tomber près du Constancy Park. Le cratère fume encore. ☄️": "A meteor just fell near Constancy Park. The crater is still smoking. ☄️",
 "Reviens chaque jour : chaque objet se gagne avec la régularité.": "Come back every day: every item is earned through consistency.",
}
for l in ['en']:
    p = 'assets/i18n/%s.json' % l; d = json.load(open(p, encoding='utf-8')); d.update(ADD)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print('V310.194 appliqué ·', len(ADD), 'phrases ajoutées')
