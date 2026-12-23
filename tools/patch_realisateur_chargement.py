# • Réalisateur · V310.322 · Écran de chargement des plateformes de nuit, sous la neige (Thomas, 23.12 16h01 : le chargement doit être sous la neige)
# Remplace dans la page les deux premières images et la phrase. Les 4 vidéos gardent leur nom (assets/load/v3 et v4, .mp4 et .webm) : à copier avec.
# Ajoute la traduction de la phrase dans les 4 dictionnaires (assets/i18n), l'ancienne reste.
# Usage : python3 tools/patch_realisateur_chargement.py index.html assets/load/v3_poster.webp assets/load/v4_poster.webp
import base64, json, os, re, sys

page, tel, pc = sys.argv[1:4]
s = open(page, encoding="utf8").read()


def uri(chemin):
    d = open(chemin, "rb").read()
    assert d[:4] == b"RIFF" and d[8:12] == b"WEBP", chemin + " : pas une image WebP"
    assert len(d) <= 28000, chemin + " : %d octets, 28000 au plus" % len(d)
    return "data:image/webp;base64," + base64.b64encode(d).decode()


def remplace(motif, neuf):
    global s
    s, n = re.subn(motif, lambda m: m.group(1) + neuf + m.group(2), s)
    assert n == 1, "%d endroits au lieu d'un : %s" % (n, motif)


remplace(r'(const PST = ")data:image/webp;base64,[A-Za-z0-9+/=]+(")', uri(tel))
remplace(r'(PST2 = VPC \? ")data:image/webp;base64,[A-Za-z0-9+/=]+(")', uri(pc))
remplace(r'(cap\.textContent = ")(?:Tornadoes\. Fires\. A volcano|Snow\. Neon\. Fireworks)\. Your city\.(")', "Snow. Neon. Fireworks. Your city.")
open(page, "w", encoding="utf8").write(s)

PHRASE = {
    "de": "Schnee. Neon. Feuerwerk. Deine Stadt.",
    "es": "Nieve. Neón. Fuegos artificiales. Tu ciudad.",
    "pt": "Neve. Neon. Fogos de artifício. Sua cidade.",
    "ru": "Снег. Неон. Фейерверки. Твой город.",
}
for langue, texte in PHRASE.items():
    f = os.path.join(os.path.dirname(os.path.abspath(page)), "assets", "i18n", langue + ".json")
    d = open(f, encoding="utf8").read()
    if "Snow. Neon. Fireworks. Your city." in json.loads(d):
        continue
    m = re.search(r'"Tornadoes\. Fires\. A volcano\. Your city\."(:\s*)"[^"]*"(,\s*)', d)
    assert m, f + " : ancienne phrase introuvable"
    d = d[: m.end()] + '"Snow. Neon. Fireworks. Your city."' + m.group(1) + json.dumps(texte, ensure_ascii=False) + m.group(2) + d[m.end() :]
    assert json.loads(d)["Snow. Neon. Fireworks. Your city."] == texte
    open(f, "w", encoding="utf8").write(d)
print("écran de chargement : 2 premières images, phrase et 4 traductions posées")
