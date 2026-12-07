# Expert jeu (6/12 19h50) · LOT A tâche 4 · « Avancer : » et 36 autres morceaux en gras (<b>…</b>) restaient en français sur les plateformes.
# Cause : <b> coupe la phrase en plusieurs nœuds de texte, chaque morceau est cherché seul dans assets/i18n/en.json, et ces clés manquaient.
# Ce script ajoute seulement des clés absentes (rien n'est remplacé) : en.json (français → anglais), puis de/es/pt (anglais → langue).
# Usage : python3 tools/patch_v310_aide_b_en.py  (depuis la racine du dépôt) · contrôle : python3 tests/b_fr.py
import json, os, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = [  # français, anglais, allemand, espagnol, portugais
 ("Avancer :", "Move:", "Fahren:", "Avanzar:", "Avançar:"),
 ("Accueil :", "Home:", "Start:", "Inicio:", "Início:"),
 ("Agent :", "Agent:", "Agent:", "Agente:", "Agente:"),
 ("Attention, crevasse !", "Watch out, crevasse!", "Achtung, Gletscherspalte!", "¡Cuidado, grieta!", "Cuidado, fenda!"),
 ("Avance jusqu'au point.", "Move to the marker.", "Fahr zur Markierung.", "Avanza hasta el punto.", "Avance até o ponto."),
 ("Badge · Chasseur de météore", "Badge · Meteor Hunter", "Abzeichen · Meteorjäger", "Insignia · Cazador de meteoros", "Insígnia · Caçador de meteoros"),
 ("Bateau.", "Boat.", "Boot.", "Barco.", "Barco."),
 ("Bouge !", "Move!", "Beweg dich!", "¡Muévete!", "Mexa-se!"),
 ("Chasse aux soldes", "Sales Hunt", "Schnäppchenjagd", "Caza de rebajas", "Caça às promoções"),
 ("Descends", "Get out", "Steig aus", "Bájate", "Desça"),
 ("Enregistrer l'image", "Save image", "Bild speichern", "Guardar imagen", "Salvar imagem"),
 ("Glow-up final !", "Final glow-up!", "Finales Glow-up!", "¡Glow-up final!", "Glow-up final!"),
 ("Impact !", "Impact!", "Einschlag!", "¡Impacto!", "Impacto!"),
 ("Jumelles.", "Binoculars.", "Fernglas.", "Prismáticos.", "Binóculos."),
 ("Le cratère du météore.", "The meteor crater.", "Der Meteorkrater.", "El cráter del meteoro.", "A cratera do meteoro."),
 ("Maintiens", "Hold", "Halte", "Mantén", "Segure"),
 ("Merci !", "Thank you!", "Danke!", "¡Gracias!", "Obrigado!"),
 ("Mot de passe enregistré ✓", "Password saved ✓", "Passwort gespeichert ✓", "Contraseña guardada ✓", "Senha salva ✓"),
 ("Partager", "Share", "Teilen", "Compartir", "Compartilhar"),
 ("Pousse", "Push", "Drücken", "Empuja", "Empurre"),
 ("Regarde le ciel !", "Look at the sky!", "Schau in den Himmel!", "¡Mira el cielo!", "Olhe para o céu!"),
 ("Remise du Jour # :", "Day # discount:", "Rabatt Tag #:", "Descuento del día #:", "Desconto do dia #:"),
 ("Saut en parachute !", "Skydive!", "Fallschirmsprung!", "¡Salto en paracaídas!", "Salto de paraquedas!"),
 ("Séisme !", "Earthquake!", "Erdbeben!", "¡Terremoto!", "Terremoto!"),
 ("Tire", "Pull", "Ziehen", "Tira", "Puxe"),
 ("Freiner et planer.", "Brake and glide.", "Bremsen und gleiten.", "Frenar y planear.", "Frear e planar."),
 ("Zone sûre atteinte.", "Safe zone reached.", "Sichere Zone erreicht.", "Zona segura alcanzada.", "Zona segura alcançada."),
 ("bateau", "boat", "Boot", "barco", "barco"),
 ("bateaux", "boats", "Boote", "barcos", "barcos"),
 ("double-tape", "double-tap", "doppelt tippen", "doble toque", "toque duplo"),
 ("nouveau record !", "new record!", "neuer Rekord!", "¡nuevo récord!", "novo recorde!"),
 ("« Ajouter la page à »", "“Add page to”", "„Seite hinzufügen zu“", "«Añadir página a»", "“Adicionar página a”"),
 ("« Ajouter à l'écran d'accueil »", "“Add to Home Screen”", "„Zum Home-Bildschirm“", "«Añadir a pantalla de inicio»", "“Adicionar à Tela de Início”"),
 ("« Installer l'appli sur mon ordinateur »", "“Install app on my computer”", "„App auf meinem Computer installieren“", "«Instalar la app en mi ordenador»", "“Instalar o app no meu computador”"),
 ("« Ouvrir dans le navigateur »", "“Open in browser”", "„Im Browser öffnen“", "«Abrir en el navegador»", "“Abrir no navegador”"),
 ("« Sur l'écran d'accueil »", "“On Home Screen”", "„Zum Home-Bildschirm“", "«En la pantalla de inicio»", "“Na Tela de Início”"),
 ("« Écran d'accueil »", "“Home Screen”", "„Home-Bildschirm“", "«Pantalla de inicio»", "“Tela de Início”"),
 ("⚠️ Attention, fauves !", "⚠️ Watch out, big cats!", "⚠️ Achtung, Raubkatzen!", "⚠️ ¡Cuidado, fieras!", "⚠️ Cuidado, felinos!"),
 ("« Ajouter au Dock… »", "“Add to Dock…”", "„Zum Dock hinzufügen…“", "«Añadir al Dock…»", "“Adicionar ao Dock…”"),
 ("« En voir plus »", "“See more”", "„Mehr anzeigen“", "«Ver más»", "“Ver mais”"),
 ("« Installer l'appli »", "“Install app”", "„App installieren“", "«Instalar app»", "“Instalar app”"),
 ("« Installer l'application »", "“Install application”", "„Anwendung installieren“", "«Instalar aplicación»", "“Instalar aplicativo”"),
]
def add(lang, pairs):
    p = os.path.join(R, "assets", "i18n", lang + ".json"); d = json.load(open(p, encoding="utf-8")); n = 0
    for k, v in pairs:
        if k not in d: d[k] = v; n += 1
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":"))); print(lang, "+%d" % n)
add("en", [(f, e) for f, e, *_ in T])
for i, l in ((2, "de"), (3, "es"), (4, "pt")): add(l, [(t[1], t[i]) for t in T if t[1] != t[i]])
# Le 2e dictionnaire (de/es/pt) ne retire pas le « : » de tête d'un morceau : Clé avec « : » pour la phrase du parachute.
for i, l in ((2, "de"), (3, "es"), (4, "pt")): add(l, [(": " + t[1], ": " + t[i]) for t in T if t[0] == "Freiner et planer."])
