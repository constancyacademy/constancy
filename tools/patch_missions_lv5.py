#!/usr/bin/env python3
# LV5 · La régularité qui se gagne (ex PR20, validée par Thomas le 23.12.2026 à 10h04). Les cadeaux en place restent, on ajoute.
#   Paliers visibles sur la voiture (jours 2, 3, 5, 7, 14, 30), style seulement. 2e jour : la Constancy City prêtée 10 minutes, rendue toute seule. Annonce la veille.
#   ?lv5=0 = coupé · ?serie=N = série de N jours (essais, rien n'est écrit dans la série du joueur).
#   À poser après PR15 (plaque), LM2, LM9, LV2 et LV3.
# usage : python3 tools/patch_missions_lv5.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("LV5", "const SR =", [
    ("rose = [2.4, 0.12, 0.85];", "rose = srCadre() /* LV5 */, lettre = srLettre();"),
    ("0.022, [2.6, 2.1, 2.4])", "0.022, lettre)"),
    ('key = P.car + "|" + txt + "|" + nom;', 'key = P.car + "|" + txt + "|" + nom + "|" + srTier();'),
    ("function smokeKind() { return (G.codeSmoke) || (P && P.smoke) || null; }", "function smokeKind() { return (G.codeSmoke) || (P && P.smoke) || srSmoke() /* LV5 */; }"),
    ("if (sk && Math.random() < (PHONE ? 0.45 : 0.7))", "if (sk && Math.random() < (srRare() ? 0.07 : PHONE ? 0.45 : 0.7))"),
    ("(Math.random() < 0.68 ? 0xff1430 : 0xfff4f4) : 0xff4fae);", '(Math.random() < 0.68 ? 0xff1430 : 0xfff4f4) : kind === "or" ? 0xffc83d : 0xff4fae);'),
    ('<div class="cx">🔥 Ta série passe à ${sd} jours</div>', '${srTxt()}<div class="cx">🔥 Ta série passe à ${sd} jours</div>'),
    ('$ + ton premier scooter</div>${cal7(1)}', '$ + ton premier scooter</div>${srTxt()}${cal7(1)}'),
    ('$ + ton premier scooter</div>${advDay()', '$ + ton premier scooter</div>${srTxt()}${advDay()'),
    ("|| rdfHold() /* LV3 */ ||", "|| rdfHold() /* LV3 */ || srHold() /* LV5 */ ||"),
], js="lv5.js", tics="try { srTick(dt); } catch (e) {}", cles={
    "La Constancy City est à toi pendant # minutes": ("The Constancy City is yours for # minutes", "Der Constancy City gehört dir für # Minuten", "El Constancy City es tuyo durante # minutos", "O Constancy City é seu por # minutos", "Constancy City твой на # минут"),
    "La Constancy City est à toi": ("The Constancy City is yours", "Der Constancy City gehört dir", "El Constancy City es tuyo", "O Constancy City é seu", "Constancy City твой"),
    "# minutes, parce que tu es revenu.": ("# minutes, because you came back.", "# Minuten, weil du wiedergekommen bist.", "# minutos, porque has vuelto.", "# minutos, porque você voltou.", "# минут, потому что ты вернулся."),
    "Prendre le volant": ("Take the wheel", "Ans Steuer", "Ponerme al volante", "Assumir o volante", "Сесть за руль"),
    "Les # minutes sont passées.": ("The # minutes are up.", "Die # Minuten sind um.", "Se acabaron los # minutos.", "Os # minutos acabaram.", "# минут истекли."),
    "Reviens chaque jour, elle finira par être à toi.": ("Come back every day and it will end up being yours.", "Komm jeden Tag wieder, dann gehört er irgendwann dir.", "Vuelve cada día y acabará siendo tuyo.", "Volte todos os dias e ele acabará sendo seu.", "Возвращайся каждый день, и он станет твоим."),
    "# jours d'affilée": ("# days in a row", "# Tage in Folge", "# días seguidos", "# dias seguidos", "Дней подряд: #"),
    "Néon rose sous ta voiture": ("Pink neon under your car", "Rosa Neon unter deinem Auto", "Neón rosa bajo tu coche", "Neon rosa embaixo do seu carro", "Розовый неон под машиной"),
    "Fumée de pneus rose": ("Pink tire smoke", "Rosa Reifenrauch", "Humo de neumáticos rosa", "Fumaça de pneu rosa", "Розовый дым из-под шин"),
    "Plaque cyan": ("Cyan plate", "Cyanfarbenes Kennzeichen", "Matrícula cian", "Placa ciano", "Бирюзовый номер"),
    "Plaque dorée": ("Golden plate", "Goldenes Kennzeichen", "Matrícula dorada", "Placa dourada", "Золотой номер"),
    "Fumée de pneus dorée": ("Golden tire smoke", "Goldener Reifenrauch", "Humo de neumáticos dorado", "Fumaça de pneu dourada", "Золотой дым из-под шин"),
    "Tout en or": ("All in gold", "Alles in Gold", "Todo en oro", "Tudo em ouro", "Всё в золоте"),
})
