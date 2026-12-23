#!/usr/bin/env python3
# PR11 · Le convoyage à la 2e commande du Jour 1 (oui de Thomas du 23.12.2026 à 10h04).
#   Iris, la répartitrice, appelle : le joueur ramène la Constancy City au Dépôt. Un tremplin bas, une demi-seconde de ralenti, « Sans une rayure ».
#   Même paie, même suite du Jour 1. Au moindre doute, la livraison simple d'avant. ?convoyage=0 = coupé, ?mission=convoyage = lancé d'office, ?ralenti=0 = sans ralenti.
#   Pose aussi le ralenti (repris par LV1) et la carte d'appel (reprise par LM9). Image : assets/portraits/repartitrice.webp (10 Ko, dessin du • Graphiste).
# usage : python3 tools/patch_missions_pr11.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

PUB = 'try { y8Ad("next", "mission-complete"); } catch (e) {} }, 2500);'
poser("PR11", "const CV =", [
    ("  G6.n = n6; G6.fn++; G6.sn += n6;", "  dt = ralDt(dt, n6); /* ralenti */ G6.n = n6; G6.fn++; G6.sn += n6;"),
    ("G.j1Arm = 0; G.r3Goal = null; if (j1Spec()) return;", "G.j1Arm = 0; G.r3Goal = null; if (j1Spec()) return; if (cvTry()) return; /* PR11 */"),
    ("function landJump(dist, t) {\n", "function landJump(dist, t) {\n  if (CV.on === 2) { cvLand(dist); return; } /* PR11 : le saut du convoyage n'est ni un choc ni un record */\n"),
    (PUB, 'cvAd(() => { try { y8Ad("next", "mission-complete"); } catch (e) {} }); }, 2500);'),
    ("function chestCard() { ", "function chestCard() { if (CV.on) { setTimeout(chestCard, 3000); return; } /* PR11 : jamais par-dessus le convoyage */ "),
    ("function gstJumpOk() { ", "function gstJumpOk() { if (CV.on >= 2) return false; /* PR11 */ "),
    ("    const c = G.car, k = G.ride.kind, two = RIDES[k] && !RIDES[k].car;\n    c.v = 0;", "    if (CV.on >= 2) cvBack(CV.on === 3 ? \"arrivee\" : \"sortie\"); /* PR11 : il descend de sa voiture, pas de celle du Dépôt */\n    const c = G.car, k = G.ride.kind, two = RIDES[k] && !RIDES[k].car;\n    c.v = 0;"),
    ("function actEligible() { if (!P ||", "function actEligible() { if (CV.on || !P ||"),
    ("function txEligible() { return P &&", "function txEligible() { return P && !CV.on &&"),
    ("+ cmdKey(M);", "+ cmdKey(M) + (M.cv ? \"v\" + M.cvN : \"\");"),
    ('M.chain ? "livraison" :', 'M.cv ? "convoyage" : M.chain ? "livraison" :'),
    ('|| (M.courses ? "Mamie t', '|| (M.cv ? cvTxt(M) : M.courses ? "Mamie t'),
], js=["ralenti.js", "carte.js", "pr11.js"], tics="try { cvTick(dt); } catch (e) {}", cles={
    "Ici Iris, du Dépôt. Pas mal. Maintenant, ramène-moi cette voiture. Sans une rayure.": ("Iris here, from the Depot. Not bad. Now bring me this car. Not a scratch.", "Hier ist Iris vom Depot. Nicht schlecht. Jetzt bring mir dieses Auto. Ohne einen Kratzer.", "Soy Iris, del Depósito. Nada mal. Ahora tráeme este coche. Sin un rasguño.", "Aqui é a Iris, do Depósito. Nada mal. Agora me traga este carro. Sem um arranhão.", "Это Ирис со склада. Неплохо. Теперь пригони мне эту машину. Без единой царапины."),
    "Ici Iris, du Dépôt.": ("Iris here, from the Depot.", "Hier ist Iris vom Depot.", "Soy Iris, del Depósito.", "Aqui é a Iris, do Depósito.", "Это Ирис со склада."),
    "Pas mal.": ("Not bad.", "Nicht schlecht.", "Nada mal.", "Nada mal.", "Неплохо."),
    "Maintenant, ramène-moi cette voiture.": ("Now bring me this car.", "Jetzt bring mir dieses Auto.", "Ahora tráeme este coche.", "Agora me traga este carro.", "Теперь пригони мне эту машину."),
    "Sans une rayure.": ("Not a scratch.", "Ohne einen Kratzer.", "Sin un rasguño.", "Sem um arranhão.", "Без единой царапины."),
    "Sans une rayure": ("Not a scratch", "Ohne einen Kratzer", "Sin un rasguño", "Sem um arranhão", "Без единой царапины"),
    "Pas une rayure. Un jour, elle sera à toi.": ("Not a scratch. One day, she'll be yours.", "Kein Kratzer. Eines Tages gehört es dir.", "Ni un rasguño. Un día será tuyo.", "Nem um arranhão. Um dia ele será seu.", "Ни царапины. Однажды она будет твоей."),
    "Pas une rayure.": ("Not a scratch.", "Kein Kratzer.", "Ni un rasguño.", "Nem um arranhão.", "Ни царапины."),
    "Un jour, elle sera à toi.": ("One day, she'll be yours.", "Eines Tages gehört es dir.", "Un día será tuyo.", "Um dia ele será seu.", "Однажды она будет твоей."),
    "Iris · Dépôt": ("Iris · Depot", "Iris · Depot", "Iris · Depósito", "Iris · Depósito", "Ирис · Склад"),
    "Mission · convoyage": ("Mission · car delivery", "Mission · Überführung", "Misión · traslado", "Missão · traslado", "Миссия · перегон"),
})
