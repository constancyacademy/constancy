#!/usr/bin/env python3
# LV2 · Police à étoiles (validée par Thomas le 22.12.2026). Rouler n'importe comment en ville attire les patrouilles, 5 étoiles au plus, contravention et la partie continue.
#   Les 3 patrouilles de la circulation et l'hélicoptère de la ville servent : 0 modèle en plus. Au téléphone, une voiture lointaine s'efface pour chaque patrouille.
#   Jamais avant 5 minutes et 3 livraisons, ni pendant la suite du Jour 1, ni pendant une mission au chrono. La police de l'inertie ne change pas.
#   ?lv2=0 = coupé · ?etoiles=1 à 5 = départ avec ce nombre d'étoiles (essais).
#   À poser après LM2 (desSvg, page « Trophées ») et LM9.
# usage : python3 tools/patch_missions_lv2.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("LV2", "const PLX =", [
    ("const sirOn = playing && (G.police ||", "const sirOn = playing && (G.police || plxNear() /* LV2 */ ||"),
    ("  if (G.police) blip(G.police.x, G.police.z,", "  plxBlips(blip); /* LV2 */ if (G.police) blip(G.police.x, G.police.z,"),
    ("  if (life.heli) { const h = life.heli; h.a += 0.09 * dt;", "  if (life.heli && !PLX.w) { const h = life.heli; h.a += 0.09 * dt;"),
    ("traffic.forEach(a => { a.mesh.visible = Math.hypot(a.x - me.x, a.z - me.z) < 190 &&", "traffic.forEach(a => { a.mesh.visible = !a.plxH /* LV2 */ && Math.hypot(a.x - me.x, a.z - me.z) < 190 &&"),
    ('["volcan", "Reporter du volcan"]],', '["volcan", "Reporter du volcan"], ["insaisissable", "Insaisissable"]],'),
], js=["dessins3.js", "lv2.js"], tics="try { plxTick(dt); } catch (e) {}", cles={
    "La police t'a vu.": ("The police saw you.", "Die Polizei hat dich gesehen.", "La policía te ha visto.", "A polícia viu você.", "Полиция тебя заметила."),
    "Reste caché # secondes pour la semer.": ("Stay hidden for # seconds to lose them.", "Bleib # Sekunden versteckt, um sie abzuhängen.", "Quédate escondido # segundos para despistarla.", "Fique escondido por # segundos para despistar.", "Спрячься на # секунд, чтобы оторваться."),
    "# étoiles.": ("# stars.", "# Sterne.", "# estrellas.", "# estrelas.", "Звёзд: #."),
    "Barrage et hélicoptère : Cache-toi !": ("Roadblock and helicopter: hide!", "Straßensperre und Hubschrauber: Versteck dich!", "Control y helicóptero: ¡escóndete!", "Barreira e helicóptero: esconda-se!", "Заслон и вертолёт: прячься!"),
    "Ils te voient. Sors de leur vue.": ("They can see you. Get out of sight.", "Sie sehen dich. Verschwinde aus ihrem Blickfeld.", "Te ven. Sal de su vista.", "Eles estão vendo você. Saia da vista deles.", "Тебя видят. Скройся из виду."),
    "Ils ne te voient plus. Reste caché.": ("They lost sight of you. Stay hidden.", "Sie sehen dich nicht mehr. Bleib versteckt.", "Ya no te ven. Sigue escondido.", "Eles não veem mais você. Continue escondido.", "Тебя потеряли из виду. Не высовывайся."),
    "Semée": ("Lost them", "Abgehängt", "Despistada", "Despistada", "Оторвался"),
    "La police a perdu ta trace.": ("The police lost your trail.", "Die Polizei hat deine Spur verloren.", "La policía ha perdido tu rastro.", "A polícia perdeu seu rastro.", "Полиция потеряла твой след."),
    "Contravention : -# $": ("Fine: -# $", "Strafzettel: -# $", "Multa: -# $", "Multa: -# $", "Штраф: -# $"),
    "Contravention": ("Fine", "Strafzettel", "Multa", "Multa", "Штраф"),
    "Tu repars tout de suite. Roule plus doucement.": ("You can go right away. Drive more gently.", "Du darfst gleich weiter. Fahr vorsichtiger.", "Puedes seguir ya. Conduce con más calma.", "Pode seguir já. Dirija com mais calma.", "Можешь ехать дальше. Веди аккуратнее."),
    "Insaisissable": ("Uncatchable", "Nicht zu fassen", "Imposible de atrapar", "Impossível de pegar", "Неуловимый"),
})
