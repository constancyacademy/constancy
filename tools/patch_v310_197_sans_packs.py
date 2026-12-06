# V310.197 · BOUTIQUE SANS ACHAT SUR LES PLATEFORMES « SANS MAIL NI LIEN » (Directeur 6/12 10h25 : GamePix a renvoyé le jeu, « la boutique montre des
# packs de Néons payants en euros (0,99, 2,99, 4,99 EUR) avec Secure payment », seul Xsolla y est autorisé · à vérifier aussi sur CrazyGames, Playgama,
# Y8 et Newgrounds) · sur ces portes (GamePix, CrazyGames, Poki, Playgama, Y8, Newgrounds), l’onglet Néons ne montre plus aucun pack ni prix ni
# paiement : il explique comment les Néons se gagnent en jouant (et garde la pub récompensée quand la plateforme en fournit une) · le paiement
# (PayPal) ne peut pas s’ouvrir sur ces portes (payAllowed déjà fermé) · constancy.fr, itch.io et Game Jolt inchangés
import sys
P = sys.argv[1] if len(sys.argv) > 1 else 'index.html'; s = open(P, encoding='utf-8').read()
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit('ancre (%d) : %s' % (s.count(a), a[:80]))
    s = s.replace(a, b)
rep('function shopPacksHtml() { const ad = adAvailable(); return `<div class="gpacks">',
    'function shopPacksHtml() { const ad = adAvailable(); if (DOOR === "nomail") return `<div class="gearn"><h3 style="margin:6px 0 4px">◆ ${shT("Les Néons se gagnent en jouant", "Neons are earned by playing")}</h3><p class="lead" style="font-size:14px">${shT("Chaque livraison, chaque mission et chaque journée de jeu te rapportent des Néons.", "Every delivery, every mission and every day you play earn you Neons.")}</p></div>\n'
    '    ${ad ? `<button type="button" class="btn alt" id="gAd">▶ ${shT("Regarde une pub · +50 Néons", "Watch an ad · +50 Neons")}</button>` : ""}<p class="note">${shT("100 Néons ≈ 1 gadget. Aucun achat dans le jeu : tout se gagne en jouant.", "100 Neons ≈ 1 gadget. No purchases in the game: everything is earned by playing.")}</p>`; /* V310.197 (GamePix 6/12 : aucun pack payant sur les plateformes) */ return `<div class="gpacks">')
rep('function buyPack(k) { if (!k) return;', 'function buyPack(k) { if (!k || DOOR === "nomail") return;')
for a, b in (('const GAME_V = "310.196";', 'const GAME_V = "310.197";'),):
    s = s.replace(a, b)
open(P, 'w', encoding='utf-8').write(s); print('V310.197 (boutique sans achat) appliqué')
