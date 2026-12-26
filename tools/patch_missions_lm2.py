#!/usr/bin/env python3
# LM2 · Habillage commun des 5 missions d'action de la ville (oui de Thomas du 23.12.2026 à 10h04) : Fourgon, Code rouge, Défi du crew, Panne, Paparazzis.
#   Carte d'accroche de 2 s, médaille et record gardés, bouton « Revanche » 6 s après un échec, fin en grand, page « Trophées » du téléphone.
#   Chronos, gains, textes et déroulé inchangés. Rien à l'écran pendant la suite du Jour 1. 0 modèle, 0 dessin 3D. ?lm2=0 = coupé.
#   À poser après PR6 (page « Records »). Dessins : • Graphiste, tools/missions/dessins.js.
# usage : python3 tools/patch_missions_lm2.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("LM2", "const MIS =", [
    ("  return true; }\n/* V310.313 : au départ du défi du crew", "  misCard(k); /* LM2 */ return true; }\n/* V310.313 : au départ du défi du crew"),
    ("function actEnd(ok, why) { const k = ACT.k;", "function actEnd(ok, why) { try { misEnd(ok); } catch (e) {} /* LM2 */ const k = ACT.k;"),
    ("if (ACT.near >= 5) { ACT.st = 1; ACT.t = 70;", "if (ACT.near >= 5) { MIS.left = ACT.t; /* LM2 : l'avance au moment de l'arrêt */ ACT.st = 1; ACT.t = 70;"),
    ("function j1Tick() { if (actOn()) return;", "function j1Tick() { if (actOn() || misHold()) return; /* LM2 */"),
    ("function sbBusy() { return actOn() || pgHold()", "function sbBusy() { return actOn() || misHold() || pgHold()"),
    ("if (G.offerT > 5) { G.offerT = 0;", "if (G.offerT > 5 && !misHold()) { G.offerT = 0;"),
    ('["records", "🏅", "Records", "linear-gradient(135deg,#ff3ea5,#3de0ff)", 0],', '["records", "🏅", "Records", "linear-gradient(135deg,#ff3ea5,#3de0ff)", 0], MIS.off ? null : ["trophies", "🎖️", "Trophées", "linear-gradient(135deg,#9b5cff,#ffc83d)", 0],'),
    ('else if (k === "records") openRecords();', 'else if (k === "records") openRecords(); else if (k === "trophies") openTrophies();'),
], js=["dessins.js", "lm2.js"], tics="try { misTick(dt); } catch (e) {}", cles={
    # noms des 5 missions : déjà en anglais, il manquait les 4 autres langues
    "LE FOURGON BLINDÉ": ("THE ARMORED TRUCK", "DER GELDTRANSPORTER", "EL FURGÓN BLINDADO", "O CARRO-FORTE", "ИНКАССАТОРСКИЙ ФУРГОН"),
    "CODE ROUGE": ("CODE RED", "CODE ROT", "CÓDIGO ROJO", "CÓDIGO VERMELHO", "КРАСНЫЙ КОД"),
    "LE DÉFI DU CREW": ("THE CREW CHALLENGE", "DIE CREW-CHALLENGE", "EL RETO DEL CREW", "O DESAFIO DO CREW", "ВЫЗОВ КОМАНДЫ"),
    "LA PANNE": ("THE BREAKDOWN", "DIE PANNE", "LA AVERÍA", "A PANE", "ПОЛОМКА"),
    "LES PAPARAZZIS": ("THE PAPARAZZI", "DIE PAPARAZZI", "LOS PAPARAZZI", "OS PAPARAZZI", "ПАПАРАЦЦИ"),
    "Colle le fourgon jusqu'à l'arrêt": ("Stick to the truck until it stops", "Bleib am Transporter, bis er hält", "Pégate al furgón hasta que pare", "Cole no carro-forte até ele parar", "Держись за фургоном, пока он не остановится"),
    "Le blessé, puis l'hôpital": ("The injured person, then the hospital", "Erst der Verletzte, dann ins Krankenhaus", "El herido y luego el hospital", "O ferido, depois o hospital", "Забери раненого и вези в больницу"),
    "Premier à l'arrivée": ("First to the finish", "Als Erster ins Ziel", "Primero en la meta", "Primeiro na chegada", "Приди к финишу первым"),
    "Rejoins-la, relance son moteur": ("Reach her, restart her engine", "Fahr zu ihr und starte ihren Motor", "Llega hasta ella y arranca su motor", "Chegue até ela e religue o motor", "Доберись до неё и заведи мотор"),
    "Sème les deux voitures": ("Lose both cars", "Häng beide Autos ab", "Despista a los dos coches", "Despiste os dois carros", "Оторвись от двух машин"),
    "Ton record : Bronze": ("Your best: Bronze", "Dein Rekord: Bronze", "Tu récord: Bronce", "Seu recorde: Bronze", "Твой рекорд: бронза"),
    "Ton record : Argent": ("Your best: Silver", "Dein Rekord: Silber", "Tu récord: Plata", "Seu recorde: Prata", "Твой рекорд: серебро"),
    "Ton record : Or": ("Your best: Gold", "Dein Rekord: Gold", "Tu récord: Oro", "Seu recorde: Ouro", "Твой рекорд: золото"),
    "Médaille de bronze": ("Bronze medal", "Bronzemedaille", "Medalla de bronce", "Medalha de bronze", "Бронзовая медаль"),
    "Médaille d'argent": ("Silver medal", "Silbermedaille", "Medalla de plata", "Medalha de prata", "Серебряная медаль"),
    "Médaille d'or": ("Gold medal", "Goldmedaille", "Medalla de oro", "Medalha de ouro", "Золотая медаль"),
    "Nouveau record": ("New record", "Neuer Rekord", "Nuevo récord", "Novo recorde", "Новый рекорд"),
    "Revanche": ("Rematch", "Revanche", "Revancha", "Revanche", "Реванш"),
    "Trophée": ("Trophy", "Trophäe", "Trofeo", "Troféu", "Трофей"),
    "Trophées": ("Trophies", "Trophäen", "Trofeos", "Troféus", "Трофеи"),
    "Héros de la banque": ("Bank hero", "Bankheld", "Héroe del banco", "Herói do banco", "Герой банка"),
    "Croix verte": ("Green cross", "Grünes Kreuz", "Cruz verde", "Cruz verde", "Зелёный крест"),
    "Néon du crew": ("Crew neon", "Crew-Neon", "Neón del crew", "Neon do crew", "Неон команды"),
    "Éclair": ("Lightning", "Blitz", "Rayo", "Raio", "Молния"),
    "Plaque STAR": ("STAR plate", "STAR-Schild", "Placa STAR", "Placa STAR", "Номер STAR"),
    "Le quartier compte sur toi": ("The neighborhood counts on you", "Das Viertel zählt auf dich", "El barrio cuenta contigo", "O bairro conta com você", "Район на тебя рассчитывает"),
    "Dompteur": ("Rex Tamer", "Rex-Bändiger", "Domador del Rex", "Domador do Rex", "Укротитель Рекса"),
    "Chasseur de tempête": ("Storm Chaser", "Sturmjäger", "Cazador de tormentas", "Caçador de tempestades", "Охотник за бурями"),
    "Sang-froid": ("Cool Head", "Kühler Kopf", "Sangre fría", "Sangue-frio", "Хладнокровие"),
    "Chasseur de météore": ("Meteor Hunter", "Meteorjäger", "Cazador de meteoros", "Caçador de meteoros", "Охотник за метеоритами"),
    "Reporter du volcan": ("Volcano Reporter", "Vulkanreporter", "Reportero del volcán", "Repórter do vulcão", "Репортёр вулкана"),
})
