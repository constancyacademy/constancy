# Expert jeu (6/12 19h50) · Porte « 0 texte français » : chaque morceau en gras (<b>…</b>) d'un texte d'index.html doit être traduit tout seul,
# car <b> coupe la phrase en nœuds de texte séparés. Échec (code 1) si un morceau français manque dans assets/i18n/en.json.
# Usage : python3 tests/b_fr.py [index.html]
import json, re, sys, os
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, "index.html"), encoding="utf-8").read()
e = json.load(open(os.path.join(R, "assets", "i18n", "en.json"), encoding="utf-8"))
NUM = re.compile(r"\d[\d   .,]*\d|\d")
FR = re.compile(r"[àâçéèêëîïôûùüÿœ]|\b(le|la|les|du|de|des|ton|ta|tes|et|ou|pour|avec|sur|dans|un|une)\b|\s[:!?]$|^«", re.I)
miss = {}
for f in re.findall(r"<b>([^<]{1,120}?)</b>", src):
    k = NUM.sub("#", f.strip())
    if "${" in k or '"' in k or "+" in k or not re.search(r"[a-zA-Zà-ÿ]{2}", k) or k in e: continue
    ps = re.split(r"(?<=[.!?:…])\s+", k)
    if all((p in e) or (p.endswith(".") and p[:-1] in e) for p in ps): continue
    if FR.search(k) or re.match(r"^(Avancer|Accueil|Avance|Bateau|bateau|Bouge|Chasse|Descends|Enregistrer|Jumelles|Maintiens|Partager|Pousse|Regarde|Tire|double-tape)\b", k): miss[k] = miss.get(k, 0) + 1
print("b_fr : %d morceau(x) en gras sans traduction" % len(miss))
for k in sorted(miss): print("  " + repr(k))
sys.exit(1 if miss else 0)
