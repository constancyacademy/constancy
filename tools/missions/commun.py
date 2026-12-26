# Outils communs des scripts tools/patch_missions_*.py (• Développeur · Missions, 23.12.2026).
# Règles : Chaque ancre est trouvée une seule fois, sinon rien n'est écrit. Un script rejoué dit « déjà posé ».
#          Les clés des dictionnaires s'ajoutent, aucune clé existante n'est écrasée, le format de chaque fichier est gardé.
import json, os, sys

ICI = os.path.dirname(os.path.abspath(__file__))
BOUCLE = "updateRouteBills(dt); j1sTick();"   # à chaque image du jeu, en partie
MODULE = "function loop(now) {"               # le code neuf se pose juste avant la boucle


def args():
    a = sys.argv[1:]
    return (a[0] if a else "index.html"), (a[1] if len(a) > 1 else None)


def lire(nom):
    return open(os.path.join(ICI, nom), encoding="utf-8").read().strip() + "\n"


def poser(nom, temoin, regles, js=None, tics=None, cles=None):
    """regles : liste de (ancre, remplacement) · js : un fichier de tools/missions, ou une liste · tics : appel à chaque image · cles : {fr: (en, de, es, pt, ru)}"""
    page, dico = args()
    s = open(page, encoding="utf-8").read()
    if temoin in s:
        print(nom, ": déjà posé")
    else:
        R = list(regles)
        if js:
            R.append((MODULE, "".join(lire(f) for f in ([js] if isinstance(js, str) else js)) + MODULE))
        if tics:
            R.append((BOUCLE, tics + " " + BOUCLE))
        for a, _ in R:
            n = s.count(a)
            if n != 1:
                sys.exit(f"{nom} : ancre trouvée {n} fois, rien n'est écrit : {a[:110]}")
        for a, b in R:
            if s.count(a) != 1:
                sys.exit(f"{nom} : ancre perdue en route, rien n'est écrit : {a[:110]}")
            s = s.replace(a, b)
        if temoin not in s:
            sys.exit(f"{nom} : témoin absent après la pose, rien n'est écrit")
        open(page, "w", encoding="utf-8").write(s)
        print(nom, ": posé,", len(R), "ancres")
    if cles:
        dictionnaires(dico or os.path.join(os.path.dirname(page) or ".", "assets/i18n"), cles)


def dictionnaires(d, cles):
    for i, l in enumerate(["en", "de", "es", "pt", "ru"]):
        f = os.path.join(d, l + ".json")
        raw = open(f, encoding="utf-8").read()
        j = json.loads(raw)
        n = 0
        for fr, tr in cles.items():
            k, v = (fr, tr[0]) if l == "en" else (tr[0], tr[i])
            if k not in j:
                j[k] = v
                n += 1
        if n:
            c = json.dumps(j, ensure_ascii=False, separators=(",", ":") if '":"' in raw[:400] else None, indent=None if "\n" not in raw[:200] else 1)
            open(f, "w", encoding="utf-8").write(c + ("\n" if raw.endswith("\n") else ""))
        print("  ", l, "+", n)
