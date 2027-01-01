#!/usr/bin/env python3
# Vente des Néons (constancy.fr seulement) · fabrique les pages à partir des textes de ce dossier et de champs.json
#   python3 tools/vente/pages.py                    → mentions-legales.html, conditions.html, retractation.html, confidentialite.html à la racine
#   python3 tools/vente/pages.py --script <fichier>  → en plus, les textes que le script « Comptes joueurs » envoie par e-mail
#   python3 tools/vente/pages.py --pret              → refuse s'il reste un champ vide (à lancer avant la mise en ligne)
# Un champ vide s'affiche « [À COMPLÉTER · …] ». Rien n'est inventé. Le champ « date » s'écrit AAAA-MM-JJ.
import os, re, sys, json, html
ICI = os.path.dirname(os.path.abspath(__file__)); RAC = os.path.dirname(os.path.dirname(ICI))
CH = json.load(open(ICI + "/champs.json", encoding="utf-8")); VIDES = []
NOMS = {"nom": "Nom légal", "statut": "Statut", "adresse": "Adresse", "telephone": "Téléphone", "immatriculation": "Immatriculation", "responsable": "Responsable de la publication", "tva": "TVA", "tva_phrase": "Mention de TVA", "mediateur": "Médiateur, nom, adresse postale et site", "mediation_langue": "Langue de la médiation", "date": "Date de mise en ligne"}
MOIS = ("janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split(), "January February March April May June July August September October November December".split())
def champ(k, lg):
    if k == "vendeur": return ", ".join(champ(x, lg) for x in ("nom", "statut", "adresse", "telephone"))
    if k == "vendeur_modele": return ", ".join(champ(x, lg) for x in ("nom", "adresse")) + ", constancy.game@gmail.com"
    v = CH.get(k, ""); v = v.get(lg, "") if isinstance(v, dict) else v; v = v.strip()
    if k == "date" and v:
        a, m, j = v.split("-"); return ("%d %s %s" % (int(j), MOIS[0][int(m) - 1], a)).replace("1 ", "1er ", 1 if int(j) == 1 else 0) if lg == "fr" else "%s %d, %s" % (MOIS[1][int(m) - 1], int(j), a)
    if v: return v
    if k == "mediation_langue" and lg == "fr": return ""
    if k not in VIDES: VIDES.append(k)
    return "[À COMPLÉTER · %s]" % NOMS[k]
def remplit(t, lg): return re.sub(r"\{\{(\w+)\}\}", lambda m: champ(m.group(1), lg), t)
PAGES = {"constancy.fr/mentions-legales": "mentions-legales.html", "constancy.fr/conditions": "conditions.html", "constancy.fr/confidentialite.html": "confidentialite.html"}
def ligne(t, lg, joint):
    t = html.escape(remplit(t, lg), quote=False)
    if "Modèle de message" in t or "Model message" in t: t = re.sub(r"\[((?!À COMPLÉTER)[^\]]+)\]", r"(\1)", t)  # les blancs du joueur, entre parenthèses : aucun crochet en ligne
    t = re.sub(r"\[À COMPLÉTER[^\]]*\]", lambda m: '<mark>' + m.group(0) + '</mark>', t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"constancy\.game@gmail\.com", '<a href="mailto:constancy.game@gmail.com">constancy.game@gmail.com</a>', t)
    t = re.sub(r"https://support\.github\.com/contact", '<a href="https://support.github.com/contact">support.github.com/contact</a>', t)
    for a, f in PAGES.items(): t = re.sub(re.escape(a) + r"(?![\w/.-]*\w)", '<a href="%s%s">%s</a>' % ("https://constancy.fr/" + f.replace(".html", "") if joint and f != "confidentialite.html" else ("https://constancy.fr/" if joint else "") + f, "#en" if lg == "en" else "", a), t)
    return t
def corps(nom, lg, joint=False):
    o, ul, boite = [], 0, 0
    def ferme(n=0):
        nonlocal ul
        while ul > n: o.append("</ul>"); ul -= 1
    for l in open("%s/%s.%s.txt" % (ICI, nom, lg), encoding="utf-8").read().split("\n"):
        if not l.startswith("> ") and boite: o.append("</div>"); boite = 0
        if not l.strip(): continue
        if l.startswith("## "): ferme(); o.append("<h2>%s</h2>" % ligne(l[3:], lg, joint))
        elif l.startswith("> "):
            ferme()
            if not boite: o.append('<div class="cadre">'); boite = 1
            o.append("<p>%s</p>" % ligne(l[2:], lg, joint))
        else:
            n = 2 if l.startswith("  - ") else 1; n = 1 if n == 2 and not ul else n
            if ul < n: o.append("<ul>"); ul += 1
            ferme(n); o.append("<li>%s</li>" % ligne(l.split("- ", 1)[1], lg, joint))
    if boite: o.append("</div>")
    ferme()
    if nom == "mentions" and CH.get("hebergeur_telephone"): o = [x.replace("</li>", "</li>\n<li><b>%s</b> %s</li>" % ("Téléphone de l'hébergeur\u00a0:" if lg == "fr" else "Hosting phone:", html.escape(CH["hebergeur_telephone"])), 1) if "support.github.com" in x else x for x in o]
    return "\n".join(o)
STYLE = re.search(r"<style>\n([\s\S]*?)</style>", open(ICI + "/confidentialite.modele.html", encoding="utf-8").read()).group(1)
PLUS = """.cadre{border:1px solid var(--or);border-radius:12px;padding:6px 18px;margin:14px 0}
.liens{margin-top:36px;font-size:14px}.liens a{margin-right:14px;display:inline-block;padding:6px 0}.liens .ren{display:block;font-size:16px;font-weight:600;padding:10px 0}
mark{background:#ffd54a;color:#1b1300;border-radius:4px;padding:0 4px}
"""
TETE = """<!doctype html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:wght@400;600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
%s</style>
</head>
<body>
<main>
"""
def liens(lg):
    T = [("mentions-legales.html", "Mentions légales", "Legal notice"), ("conditions.html", "Conditions de vente", "Terms of sale"), ("confidentialite.html", "Confidentialité", "Privacy"), ("retractation.html", "Renoncer au contrat ici", "Withdraw from contract here")]
    return '<p class="liens">' + "".join('<a%s href="%s%s">%s</a>' % (' class="ren"' if f[0] == "r" else "", f, "" if lg == "fr" else "#en", a if lg == "fr" else b) for f, a, b in T) + "</p>"
def page(fichier, titre, desc, sous, fr, en, fin=""):
    s = TETE % ("fr", "Constancy · " + titre[0], desc, STYLE + PLUS)
    for lg, t in (("fr", fr), ("en", en)):
        i = lg == "en"
        if i: s += "\n<hr>\n\n"
        s += '%s<h1%s>Constancy</h1>\n<p class="mut"%s>%s</p>\n' % ('<div lang="en" id="en">\n' if i else "", "", "", remplit(sous[i], lg).replace("[", "<mark>[").replace("]", "]</mark>") + (' · <a href="#en">English</a>' if not i else ""))
        s += t + "\n" + liens(lg) + ("\n</div>" if i else "") + "\n"
    open(RAC + "/" + fichier, "w", encoding="utf-8").write(s + "</main>\n" + fin + "</body>\n</html>\n")
def tout():
    page("mentions-legales.html", ("Mentions légales",), "Mentions légales du jeu Constancy (constancy.fr).", ("Mentions légales", "Legal notice"), corps("mentions", "fr"), corps("mentions", "en"))
    page("conditions.html", ("Conditions de vente",), "Conditions de vente des packs de Néons du jeu Constancy (constancy.fr).", ("Conditions de vente · Version du {{date}}", "Terms of sale · Version of {{date}}"), corps("conditions", "fr"), corps("conditions", "en"))
    r = open(ICI + "/retractation.modele.html", encoding="utf-8").read(); fr, en, js = r.split("<!--COUPE-->\n")
    page("retractation.html", ("Renoncer à un achat",), "Renoncer à un achat de Néons sur constancy.fr.", ("Renoncer à un achat", "Withdraw from a purchase"), fr.strip(), en.strip(), js)
    c = open(ICI + "/confidentialite.modele.html", encoding="utf-8").read()
    for lg in ("fr", "en"): c = c.replace("{{date.%s}}" % lg, champ("date", lg)).replace("{{liens.%s}}" % lg, liens(lg))
    c = c.replace("</style>", "\n".join(x for x in PLUS.split("\n") if x.startswith(".liens")) + "\n</style>", 1)
    open(RAC + "/confidentialite.html", "w", encoding="utf-8").write(c)
def joint(lg):
    """Les conditions en un seul fichier, sans rien charger de l'extérieur : pièce jointe de l'e-mail de confirmation"""
    return '<!doctype html><html lang="%s"><head><meta charset="utf-8"><title>Constancy</title><style>body{font:11pt/1.5 Helvetica,Arial,sans-serif;color:#1e1824;max-width:720px;margin:24px auto;padding:0 16px}h1{font-size:20pt}h2{font-size:13pt;margin:20px 0 6px}.cadre{border:1px solid #1e1824;padding:4px 14px}a{color:#be1e69}</style></head><body><h1>Constancy · %s</h1><p>%s</p>%s</body></html>' % (lg, "Conditions de vente" if lg == "fr" else "Terms of sale", ("Version du " if lg == "fr" else "Version of ") + champ("date", lg), corps("conditions", lg, True).replace("\n", ""))
if __name__ == "__main__":
    tout()
    if "--script" in sys.argv:
        d = {"vendeur": {lg: champ("vendeur", lg) for lg in ("fr", "en")}, "cgv": {lg: joint(lg) for lg in ("fr", "en")}}
        open(sys.argv[sys.argv.index("--script") + 1], "w", encoding="utf-8").write("// • VENTE · TEXTES [Fichier fabriqué par tools/vente/pages.py, ne pas corriger à la main]\nvar VENTE_TXT_ = " + json.dumps(d, ensure_ascii=False, indent=1) + ";\n")
    print("Pages faites · Champs vides :", ", ".join(NOMS[k] for k in VIDES) or "aucun")
    if VIDES and "--pret" in sys.argv: sys.exit("PAS PRÊT : Champs vides")
