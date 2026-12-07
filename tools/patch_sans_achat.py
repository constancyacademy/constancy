# V310.203 · ZÉRO CODE DE PAIEMENT DANS LES ZIPS DES PLATEFORMES SANS LIEN (GamePix a refusé 2 fois · tâche 3 de la file du 6/12 23h25, écrit et testé par l'expert le 7/12)
# Pose des balises dans index.html autour de TOUT le code d'achat : /*@ACHAT*/ <code complet> /*@SANS-ACHAT:<remplaçant>:@*/
# · constancy.fr, itch.io et Game Jolt : les balises sont des commentaires, rien ne change.
# · tools/mkportail.py (cg, pg, y8, pk, ng, gx) remplace chaque bloc par son remplaçant AVANT la minification : plus un seul mot de paiement dans le zip.
# Lancer une fois : python3 tools/patch_sans_achat.py index.html   (refuse de tourner deux fois)
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
assert "/*@ACHAT*/" not in s, "déjà posé"
def wrap(a, b, stub, incl_b=True):
    global s
    i = s.index(a); assert s.count(a) == 1, a[:60]
    j = s.index(b, i); assert s.count(b) == 1, b[:60]
    j = j + len(b) if incl_b else j
    assert "*/" not in stub and ":@" not in stub
    s = s[:i] + "/*@ACHAT*/" + s[i:j] + "/*@SANS-ACHAT:" + stub + ":@*/" + s[j:]
# 1. Réglage PayPal (SHOP_PAY) et son commentaire
wrap("/* V310.78 · LA BOUTIQUE DE GADGETS", "const shT = (fr, en)", "", incl_b=False)
# 2. Packs en euros, prix en euros, plafond de 20 € par mois
wrap('const NEON_PACKS = [', 'function payMonthAdd(eur) {', 'const gEur = n => "";', incl_b=False)
i = s.index('function payMonthAdd(eur) {'); j = s.index("\n", i)
s = s[:i] + "/*@ACHAT*/" + s[i:j] + "/*@SANS-ACHAT::@*/" + s[j:]
# 3. Onglet Néons : seule la version « Neons are earned by playing » + pub récompensée reste
wrap('/* V310.197 (GamePix 6/12 : aucun pack payant sur les plateformes) */ return `<div class="gpacks">', 'Secure payment.")}</p>`;', 'return "";')
# 4. Boutons des packs : seule la pub récompensée reste branchée
wrap('function bindPacks() { screen.querySelectorAll("[data-pk]")', 'on("gAd", () => adRewarded()); }', 'function bindPacks() { on("gAd", () => adRewarded()); }')
# 5. Achat, chargeur PayPal, écran de paiement, vérification par le script
wrap('/* ---------- packs : tout le parcours est codé', 'addEventListener("focus", () => setTimeout(payCheck, 800)); setTimeout(payCheck, 15000);', 'function payAllowed() { return false; }')
open(f, "w", encoding="utf-8").write(s)
print("balises ACHAT :", s.count("/*@ACHAT*/"))
# 6. tools/mkportail.py (à côté de ce script) : remplace chaque bloc par son remplaçant pour cg, pg, y8, pk, ng, gx et refuse de construire s'il reste un mot de paiement
import os
mp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mkportail.py"); m = open(mp, encoding="utf-8").read()
if "SANS-ACHAT" not in m:
    A = 'assert \'<html lang="en">\' in s and "Free to play" in s\n'
    assert m.count(A) == 1, "ancre de mkportail introuvable"
    B = A + '''if por in ("cg", "pg", "y8", "pk", "ng", "gx"):  # V310.203 : plateformes sans lien = zéro code de paiement dans le zip (GamePix a refusé 2 fois) · chaque bloc /*@ACHAT*/…/*@SANS-ACHAT:<remplaçant>:@*/ posé par tools/patch_sans_achat.py devient son remplaçant · itch, gj et constancy.fr gardent tout
    n_ = s.count("/*@ACHAT*/"); assert n_ >= 5, "balises ACHAT absentes : lancer tools/patch_sans_achat.py index.html"
    s = re.sub(r"/\\*@ACHAT\\*/[\\s\\S]*?/\\*@SANS-ACHAT:([\\s\\S]*?):@\\*/", lambda m: m.group(1), s)
    assert "/*@ACHAT*/" not in s and not re.search(r"paypal|SHOP_PAY|buyPack|Secure payment|client-id|NEON_EUR", s, re.I), "code de paiement restant"
else:
    s = re.sub(r"/\\*@SANS-ACHAT:[\\s\\S]*?:@\\*/", "", s).replace("/*@ACHAT*/", "")
'''
    m = m.replace(A, B)
    if '"gx": "GamePix"' not in m: m = m.replace('"pg": "Playgama"}', '"pg": "Playgama", "gx": "GamePix"}')
    open(mp, "w", encoding="utf-8").write(m); print("mkportail.py : retrait du code d'achat branché")
