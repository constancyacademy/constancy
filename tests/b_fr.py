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
# V310.204i (Expert 7/12 6h20) : textes affichés en jeu et composés · titres et sous-titres de STORY_STEPS,
# et le gras « Mission N · <titre>. » tel que storyStart le compose (découpé comme trText : fins de phrase et « · »)
def tr_ok(k):
    k = NUM.sub("#", k.strip())
    if k in e: return True
    ps = [q for i, q in enumerate(re.split(r"((?<=[.!?:…])\s+|\s+·\s+)", k)) if not i & 1]
    return all((q in e) or (q.endswith(".") and q[:-1] in e) or not re.search(r"[a-zA-Zà-ÿ]{2}", q) or q == "Mission #" for q in ps)
m = re.search(r"const STORY_STEPS = \{(.*?)\n\};", src, re.S)
if m:
    blk = m.group(1)
    for f in re.findall(r"\b[ts]: \"([^\"]+)\"", blk):
        if not tr_ok(f): miss["(mission) " + f] = 1
    for f in re.findall(r"\bt: \"([^\"]+)\"", blk):
        if not tr_ok("Mission 2 · " + f + "."): miss["(bandeau) Mission # · " + f + "."] = 1
else: miss["STORY_STEPS introuvable"] = 1
if "|\\s+·\\s+)/)" not in src: miss["trText ne découpe pas sur « · » (bandeau « Mission # · titre. » en français)"] = 1
print("b_fr : %d morceau(x) en gras sans traduction" % len(miss))
for k in sorted(miss): print("  " + repr(k))
sys.exit(1 if miss else 0)
