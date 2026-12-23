#!/usr/bin/env python3
# LV3 · Radio qu'on remarque (validée par Thomas le 22.12.2026) : 3e station de nuit, nom affiché 2 s en montant en voiture, flash info de 5 s suivi de sa mission.
#   Station chargée seulement quand on l'allume. Radio éteinte au départ, comme aujourd'hui. Son coupé = radio muette.
#   ?lv3=0 = coupé · ?flash=1 = flash info après 6 s d'écoute (essais).
#   Fichier : assets/radio_nuit.mp3 (300 Ko), création originale calculée par tools/missions/radio_nuit.py, aucune œuvre reprise.
#   À poser après PR11, LM2, LM9 et LV2.
# usage : python3 tools/patch_missions_lv3.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("LV3", "const RDF =", [
    ("RADIO.g.gain.setTargetAtTime(on ? (G.fpv ? 0.5 : 0.34) : 0,", "RADIO.g.gain.setTargetAtTime(on ? (G.fpv ? 0.5 : 0.34) * rdfDuck() /* LV3 */ : 0,"),
    ("function misHold() { return lcsHold() /* LM9 */ ||", "function misHold() { return lcsHold() /* LM9 */ || rdfHold() /* LV3 */ ||"),
], js=["dessins4.js", "lv3.js"], tics="try { rdfTick(dt); } catch (e) {}", cles={
    "Radio · # stations": ("Radio · # stations", "Radio · # Sender", "Radio · # emisoras", "Rádio · # estações", "Радио · # станции"),
    "Touche le bouton radio pour écouter.": ("Tap the radio button to listen.", "Tippe auf den Radio-Knopf, um zu hören.", "Toca el botón de radio para escuchar.", "Toque no botão do rádio para ouvir.", "Нажми кнопку радио, чтобы слушать."),
    "Néon FM": ("Neon FM", "Neon FM", "Neón FM", "Neon FM", "Неон FM"),
    "♪ Néon FM": ("♪ Neon FM", "♪ Neon FM", "♪ Neón FM", "♪ Neon FM", "♪ Неон FM"),
    "Flash info": ("Newsflash", "Eilmeldung", "Última hora", "Plantão de notícias", "Срочные новости"),
    "Un fourgon blindé vient d'être attaqué au centre.": ("An armored truck has just been robbed downtown.", "Ein Geldtransporter wurde gerade in der Innenstadt überfallen.", "Acaban de asaltar un furgón blindado en el centro.", "Um carro-forte acaba de ser assaltado no centro.", "В центре только что напали на инкассаторский фургон."),
    "Un blessé attend les secours en pleine rue.": ("An injured person is waiting for help in the street.", "Auf der Straße wartet ein Verletzter auf Hilfe.", "Un herido espera ayuda en plena calle.", "Um ferido espera socorro no meio da rua.", "Раненый ждёт помощи прямо на улице."),
    "Le crew cherche un pilote à défier.": ("The crew is looking for a driver to challenge.", "Die Crew sucht einen Fahrer für eine Challenge.", "El crew busca un piloto al que retar.", "O crew procura um piloto para desafiar.", "Команда ищет гонщика, чтобы бросить вызов."),
    "Une conductrice est en panne et attend de l'aide.": ("A driver has broken down and is waiting for help.", "Eine Fahrerin hat eine Panne und wartet auf Hilfe.", "Una conductora se ha quedado tirada y espera ayuda.", "O carro de uma motorista quebrou e ela espera ajuda.", "У женщины сломалась машина, она ждёт помощи."),
    "Des paparazzis traquent le livreur dont tout le monde parle.": ("Paparazzi are hunting the courier everyone is talking about.", "Paparazzi jagen den Kurier, über den alle reden.", "Unos paparazzi persiguen al repartidor del que todos hablan.", "Paparazzi caçam o entregador de quem todo mundo fala.", "Папарацци охотятся за курьером, о котором все говорят."),
})
