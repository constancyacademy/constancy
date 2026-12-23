# V310.321 · défauts vus dans du validé, corrigés avec le oui de Thomas du 23.12.2026 à 10h04 (point D) et l'ordre du coordinateur de 10h25, 10h26 et 12h03
#   1. Textes restés en français (règle « 0 texte français ») : clés de dictionnaire seulement, aucune carte retouchée.
#      · carte du palier d'objectif, dès le Jour 2 : « Objectif principal atteint », « C'est fait. », bouton « Viser … » (les 8 paliers possibles du même bouton)
#      · panneau « Changer de compte ? » (constancy.fr) : titre, 2 phrases, « Annuler », et « Log in » dans les 4 autres langues
#      · miroir : « Au hasard », « Famille » · le sur-titre « Le miroir » est écrit en CSS (content), il reçoit sa version par langue
#   2. Bonshommes de neige et chalets du pied du sapin : absents depuis la 307. Deux fonctions s'appelaient snowTick, celle de la neige au sol (bas du fichier)
#      remplaçait celle des bonshommes. Celle des bonshommes devient snwTick et retrouve son appel. Les 2 appels existants restent (ils font tourner la neige au sol).
#      5 dessins de plus près du sapin, témoin ?bonhomme=0 (déjà là).
#   3. Constancy City garée qui disparaît quand le joueur à pied s'en approche (gameplay de Thomas, mesure du • Testeur du 23.12) : la boîte qui évite que la caméra
#      entre dans un objet prenait les effets de lumière de la voiture (halo de 16 m, faisceaux de 70 m, flaque) : 28 × 77 × 19 m. Elle suit maintenant la carrosserie seule.
# usage : python3 tools/patch_v310_321_defauts.py index.html   (les dictionnaires assets/i18n/*.json voisins reçoivent leurs clés, aucune clé existante n'est écrasée)
import sys, os, json
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

# 1. « Le miroir » : texte posé en CSS, une version par langue (html lang = langue du joueur)
L = {"en": "The mirror", "de": "Der Spiegel", "es": "El espejo", "pt": "O espelho", "ru": "Зеркало"}
css = "".join('html:lang(%s) body.mir3d .av3 .avh::before,html:lang(%s) .av3.miroir .avh::before{content:"%s"}' % (l, l, t) for l, t in L.items())
rep('.av3.miroir .avh::before{content:"Le miroir"', css + '/* V310.321 */.av3.miroir .avh::before{content:"Le miroir"')

# 2. bonshommes de neige et chalets du sapin
rep('function snowTick(dt) { if (SNW.off) return;', 'function snwTick(dt) { /* V310.321 : s\'appelait snowTick, comme la neige au sol du bas du fichier, qui la remplaçait : bonshommes et chalets absents depuis la 307 */ if (SNW.off) return;')
rep('const T = performance.now() / 1000; if (G6.L) try { snowTick(dt * G6.k); } catch (e) {} /* V310.223a */',
    'const T = performance.now() / 1000; if (G6.L) try { snowTick(dt * G6.k); } catch (e) {} /* V310.223a */ if (G6.L) try { snwTick(dt * G6.k); } catch (e) {} /* V310.321 */')

# 3. boîte anti-caméra : la carrosserie seule, sans les effets de lumière de la Constancy City
rep('b = new THREE.Box3().setFromObject(m); m.position.copy(p);',
    'b = new THREE.Box3(); (function add(o) { if (o.name === "nacreFX") return; /* V310.321 : halo, faisceaux et flaque de lumière ne comptent pas */ o.updateWorldMatrix(false, false); const g = o.geometry; if (g !== undefined) { if (g.boundingBox === null) g.computeBoundingBox(); CSH.b.copy(g.boundingBox).applyMatrix4(o.matrixWorld); b.union(CSH.b); } for (const c of o.children) add(c); })(m); m.position.copy(p);')
open(p, "w", encoding="utf-8").write(s)

# 4. dictionnaires : français → anglais, puis anglais → allemand, espagnol, portugais, russe
EN = {
 "Objectif principal atteint": "Main goal reached", "C'est fait.": "Done.",
 "Viser +# $": "Aim for +# $", "Viser # salariés": "Aim for # employees",
 "Viser Rembourser le crédit de tes parents": "Aim to pay off your parents' loan", "Viser Acheter une maison à ta famille": "Aim to get your family a house",
 "Viser +# cm de bras": "Aim for +# cm on your arms", "Viser +# cm de pecs": "Aim for +# cm on your chest", "Viser +# cm de cuisses": "Aim for +# cm on your thighs", "Viser +# cm de fessiers": "Aim for +# cm on your glutes",
 "Changer de compte ?": "Switch account?",
 "La partie de cet appareil (jour #) sera remplacée par celle du compte où tu te connectes.": "The game on this device (day #) will be replaced by the one from the account you log in to.",
 "Si elle est sauvegardée en ligne, tu la retrouveras avec son adresse.": "If it is saved online, you will get it back with its email address.",
 "Annuler": "Cancel", "Au hasard": "Random", "Famille": "Family",
}
X = {
 "de": {"Main goal reached": "Hauptziel erreicht", "Done.": "Geschafft.", "Aim for +# $": "Nächstes Ziel: +# $", "Aim for # employees": "Nächstes Ziel: # Angestellte",
        "Aim to pay off your parents' loan": "Nächstes Ziel: den Kredit deiner Eltern abzahlen", "Aim to get your family a house": "Nächstes Ziel: ein Haus für deine Familie",
        "Aim for +# cm on your arms": "Nächstes Ziel: +# cm am Arm", "Aim for +# cm on your chest": "Nächstes Ziel: +# cm an der Brust", "Aim for +# cm on your thighs": "Nächstes Ziel: +# cm am Oberschenkel", "Aim for +# cm on your glutes": "Nächstes Ziel: +# cm am Po",
        "Switch account?": "Konto wechseln?", "The game on this device (day #) will be replaced by the one from the account you log in to.": "Der Spielstand auf diesem Gerät (Tag #) wird durch den des Kontos ersetzt, bei dem du dich anmeldest.",
        "If it is saved online, you will get it back with its email address.": "Ist er online gespeichert, findest du ihn mit seiner E-Mail-Adresse wieder.", "Cancel": "Abbrechen", "Log in": "Anmelden", "Random": "Zufall", "Family": "Familie"},
 "es": {"Main goal reached": "Objetivo principal alcanzado", "Done.": "Hecho.", "Aim for +# $": "Siguiente meta: +# $", "Aim for # employees": "Siguiente meta: # empleados",
        "Aim to pay off your parents' loan": "Siguiente meta: pagar el préstamo de tus padres", "Aim to get your family a house": "Siguiente meta: una casa para tu familia",
        "Aim for +# cm on your arms": "Siguiente meta: +# cm de brazos", "Aim for +# cm on your chest": "Siguiente meta: +# cm de pecho", "Aim for +# cm on your thighs": "Siguiente meta: +# cm de muslos", "Aim for +# cm on your glutes": "Siguiente meta: +# cm de glúteos",
        "Switch account?": "¿Cambiar de cuenta?", "The game on this device (day #) will be replaced by the one from the account you log in to.": "La partida de este dispositivo (día #) se sustituirá por la de la cuenta con la que inicies sesión.",
        "If it is saved online, you will get it back with its email address.": "Si está guardada en línea, la recuperarás con su correo.", "Cancel": "Cancelar", "Log in": "Iniciar sesión", "Random": "Al azar", "Family": "Familia"},
 "pt": {"Main goal reached": "Objetivo principal alcançado", "Done.": "Feito.", "Aim for +# $": "Próxima meta: +# $", "Aim for # employees": "Próxima meta: # funcionários",
        "Aim to pay off your parents' loan": "Próxima meta: quitar o empréstimo dos seus pais", "Aim to get your family a house": "Próxima meta: uma casa para sua família",
        "Aim for +# cm on your arms": "Próxima meta: +# cm de braço", "Aim for +# cm on your chest": "Próxima meta: +# cm de peito", "Aim for +# cm on your thighs": "Próxima meta: +# cm de coxa", "Aim for +# cm on your glutes": "Próxima meta: +# cm de glúteo",
        "Switch account?": "Trocar de conta?", "The game on this device (day #) will be replaced by the one from the account you log in to.": "O jogo deste aparelho (dia #) será substituído pelo da conta em que você entrar.",
        "If it is saved online, you will get it back with its email address.": "Se estiver salvo online, você o recupera com o e-mail dele.", "Cancel": "Cancelar", "Log in": "Entrar", "Random": "Aleatório", "Family": "Família"},
 "ru": {"Main goal reached": "Главная цель достигнута", "Done.": "Готово.", "Aim for +# $": "Следующая цель: +# $", "Aim for # employees": "Следующая цель: # сотрудников",
        "Aim to pay off your parents' loan": "Следующая цель: погасить кредит родителей", "Aim to get your family a house": "Следующая цель: дом для семьи",
        "Aim for +# cm on your arms": "Следующая цель: +# см на руках", "Aim for +# cm on your chest": "Следующая цель: +# см на груди", "Aim for +# cm on your thighs": "Следующая цель: +# см на бёдрах", "Aim for +# cm on your glutes": "Следующая цель: +# см на ягодицах",
        "Switch account?": "Сменить аккаунт?", "The game on this device (day #) will be replaced by the one from the account you log in to.": "Игра на этом устройстве (день #) будет заменена игрой из аккаунта, в который ты войдёшь.",
        "If it is saved online, you will get it back with its email address.": "Если она сохранена онлайн, ты вернёшь её по адресу почты.", "Cancel": "Отмена", "Log in": "Войти", "Random": "Случайно", "Family": "Семья"},
}
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
def add(name, kv):
    f = os.path.join(d, name + ".json")
    if not os.path.exists(f): return
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); new = {k: v for k, v in kv.items() if k not in j}
    if not new: return
    body = raw.rstrip(); assert body.endswith("}")
    multi = "\n" in body.strip()[1:-1]
    extra = ("," + ("\n " if multi else " ")).join(json.dumps(k, ensure_ascii=False) + ": " + json.dumps(v, ensure_ascii=False) for k, v in new.items())
    body = body[:-1].rstrip() + ("," + ("\n " if multi else " ")) + extra + ("\n}" if multi else "}")
    json.loads(body); open(f, "w", encoding="utf-8").write(body)
if os.path.isdir(d):
    add("en", EN)
    for l, kv in X.items(): add(l, kv)
print("ok")
