#!/usr/bin/env python3
"""V310.324 · Textes restés en français dans les autres langues : deux phrases des extraterrestres dans la soucoupe, étapes de « Installer Constancy » sur ordinateur (vus le 24.12.2026)
Seulement des traductions ajoutées, aucun texte français changé.
Usage : python3 tools/patch_v310_324_textes.py index.html assets/i18n"""
import json, os, re, sys
I = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "assets", "i18n")
# français : anglais, allemand, espagnol, portugais, russe
T = {
    "Chez nous, plus personne ne tient ses promesses.": ["Back home, nobody keeps their promises anymore.", "Bei uns hält niemand mehr seine Versprechen.", "En nuestro planeta ya nadie cumple sus promesas.", "No nosso planeta, ninguém mais cumpre suas promessas.", "У нас больше никто не держит обещаний."],
    "Kliiik ! Reste constant, Terrien. On te regarde.": ["Kliiik! Stay consistent, Earthling. We're watching you.", "Kliiik! Bleib beständig, Erdling. Wir beobachten dich.", "¡Kliiik! Sé constante, terrícola. Te estamos mirando.", "Kliiik! Seja constante, terráqueo. Estamos de olho em você.", "Клииик! Будь постоянен, землянин. Мы наблюдаем за тобой."],
    "à droite de la barre d'adresse (ou menu": ["on the right of the address bar (or menu", "rechts in der Adressleiste (oder Menü", "a la derecha de la barra de direcciones (o menú", "à direita da barra de endereço (ou menu", "справа от адресной строки (или меню"],
    "› Applications › Installer).": ["› Apps › Install).", "› Apps › Installieren).", "› Aplicaciones › Instalar).", "› Aplicativos › Instalar).", "› Приложения › Установить)."],
    "› Caster, enregistrer et partager › Installer la page en tant qu'application).": ["› Cast, save and share › Install page as app).", "› Streamen, speichern und teilen › Seite als App installieren).", "› Enviar, guardar y compartir › Instalar página como aplicación).", "› Transmitir, salvar e compartilhar › Instalar página como app).", "› Трансляция, сохранение и отправка › Установить страницу как приложение)."],
    "Clique sur": ["Click", "Klicke auf", "Haz clic en", "Clique em", "Нажми"],
    "Fichier": ["File", "Datei", "Archivo", "Arquivo", "Файл"],
    "Ajouter": ["Add", "Hinzufügen", "Añadir", "Adicionar", "Добавить"],
    "Installer": ["Install", "Installieren", "Instalar", "Instalar", "Установить"],
    "Installer Constancy · gratuit": ["Install Constancy · free", "Constancy installieren · kostenlos", "Instalar Constancy · gratis", "Instalar Constancy · grátis", "Установить Constancy · бесплатно"],
    "Sur ton ordinateur,": ["On your computer,", "Auf deinem Computer,", "En tu ordenador,", "No seu computador,", "На твоём компьютере,"],
    "Ouvre ce lien dans": ["Open this link in", "Öffne diesen Link in", "Abre este enlace en", "Abra este link no", "Открой эту ссылку в"],
    ", puis clique sur": [", then click", ", dann klicke auf", ", luego haz clic en", ", depois clique em", ", затем нажми"],
    "Tu es dans": ["You are in", "Du bist in", "Estás en", "Você está no", "Ты в"],
    "Choisis": ["Choose", "Wähle", "Elige", "Escolha", "Выбери"],
    "Dans": ["In", "In", "En", "No", "В"],
    ", touche": [", tap", ", tippe auf", ", toca", ", toque em", ", нажми"],
    ", puis": [", then", ", dann", ", luego", ", depois", ", затем"],
    ") et touche": [") and tap", ") und tippe auf", ") y toca", ") e toque em", ") и нажми"],
    "Touche": ["Tap", "Tippe auf", "Toca", "Toque em", "Нажми"],
    ", sur Android dans": [", on Android in", ", auf Android in", ", en Android en", ", no Android no", ", на Android в"],
    "L'icône Constancy apparaît sur ton téléphone. Le jeu s'ouvre en plein écran, sans barre, et ta progression est gardée.": ["The Constancy icon appears on your phone. The game opens in full screen, with no bar, and your progress is kept.", "Das Constancy-Symbol erscheint auf deinem Handy. Das Spiel öffnet sich im Vollbild, ohne Leiste, und dein Fortschritt bleibt erhalten.", "El icono de Constancy aparece en tu teléfono. El juego se abre en pantalla completa, sin barra, y tu progreso se guarda.", "O ícone do Constancy aparece no seu celular. O jogo abre em tela cheia, sem barra, e seu progresso fica salvo.", "Значок Constancy появится на твоём телефоне. Игра откроется на весь экран, без панели, а прогресс сохранится."],
    "Constancy s'ouvre dans sa propre fenêtre et reste dans tes applications.": ["Constancy opens in its own window and stays in your apps.", "Constancy öffnet sich in einem eigenen Fenster und bleibt in deinen Apps.", "Constancy se abre en su propia ventana y se queda en tus aplicaciones.", "Constancy abre em sua própria janela e fica nos seus aplicativos.", "Constancy открывается в отдельном окне и остаётся среди твоих приложений."],
}
T["Constancy se joue"] = ["Play Constancy", "Spiel Constancy", "Juega a Constancy", "Jogue Constancy", "Играй в Constancy"]
T.update({
    "Avant de jouer": ["Before you play", "Bevor du spielst", "Antes de jugar", "Antes de jogar", "Перед игрой"],
    "(ou": ["(or", "(oder", "(o", "(ou", "(или"],
    "ou": ["or", "oder", "o", "ou", "или"],
    "Ouvrir directement dans Chrome": ["Open directly in Chrome", "Direkt in Chrome öffnen", "Abrir directamente en Chrome", "Abrir direto no Chrome", "Открыть сразу в Chrome"],
    "Jouer ici quand même": ["Play here anyway", "Trotzdem hier spielen", "Jugar aquí de todos modos", "Jogar aqui mesmo assim", "Всё равно играть здесь"],
})
for nav in ("Safari", "Chrome"):
    T["Ouvre le jeu dans %s." % nav] = ["Open the game in %s." % nav, "Öffne das Spiel in %s." % nav, "Abre el juego en %s." % nav, "Abra o jogo no %s." % nav, "Открой игру в %s." % nav]
    T["Dans %s, touche" % nav] = ["In %s, tap" % nav, "Tippe in %s auf" % nav, "En %s, toca" % nav, "No %s, toque em" % nav, "В %s нажми" % nav]
    T["Tu ne trouves pas ? Copie le lien, ouvre %s et colle-le dans la barre d'adresse." % nav] = ["Can't find it? Copy the link, open %s and paste it in the address bar." % nav, "Nicht gefunden? Kopiere den Link, öffne %s und füge ihn in die Adressleiste ein." % nav, "¿No lo encuentras? Copia el enlace, abre %s y pégalo en la barra de direcciones." % nav, "Não encontrou? Copie o link, abra o %s e cole na barra de endereço." % nav, "Не нашёл? Скопируй ссылку, открой %s и вставь её в адресную строку." % nav]
    T["« Ouvrir dans %s »" % nav] = ["“Open in %s”" % nav, "„In %s öffnen“" % nav, "«Abrir en %s»" % nav, "“Abrir no %s”" % nav, "«Открыть в %s»" % nav]
    for app in ("Instagram", "TikTok", "Facebook", "Snapchat", "YouTube", "LinkedIn", "X", "cette appli"):
        w = ["this app", "dieser App", "esta aplicación", "neste app", "этом приложении"] if app == "cette appli" else [app] * 5
        dans = ["in %s", "in %s", "en %s", "%s" if app == "cette appli" else "no %s", "в %s"]
        T["Pourquoi ? Dans %s, ta progression peut s'effacer et l'écran n'est pas en entier. Dans %s, le jeu s'installe comme une vraie appli." % (app, nav)] = [
            "Why? Your progress can be erased %s and the screen isn't full. In %s, the game installs like a real app." % (dans[0] % w[0], nav),
            "Warum? Dein Fortschritt kann %s verloren gehen und das Bild ist nicht im Vollbild. In %s wird das Spiel wie eine echte App installiert." % (dans[1] % w[1], nav),
            "¿Por qué? Tu progreso puede borrarse %s y la pantalla no está completa. En %s, el juego se instala como una app de verdad." % (dans[2] % w[2], nav),
            "Por quê? Seu progresso pode ser apagado %s e a tela não fica inteira. No %s, o jogo é instalado como um app de verdade." % (dans[3] % w[3], nav),
            "Почему? %s прогресс может стереться, а экран не полный. В %s игра устанавливается как настоящее приложение." % ((dans[4] % w[4]).capitalize() if app == "cette appli" else "В " + app, nav)]
        T["Tu es dans %s." % app] = ["You are %s." % (dans[0] % w[0]), "Du bist %s." % (dans[1] % w[1]), "Estás %s." % (dans[2] % w[2]), "Você está %s." % (dans[3] % w[3]), "Ты %s." % (dans[4] % w[4])]
for n, lg in enumerate(["en", "de", "es", "pt", "ru"]):
    f = os.path.join(I, lg + ".json"); raw = open(f, encoding="utf-8").read(); d = json.loads(raw); k = 0
    for fr, tr in T.items():
        key = fr if lg == "en" else tr[0]
        if key not in d:
            d[key] = tr[n]; k += 1
            if lg == "en": print("  +", fr[:60])
    m = re.match(r"\{\n( +)", raw)
    if k:
        open(f, "w", encoding="utf-8").write((json.dumps(d, ensure_ascii=False, indent=len(m.group(1))) if m else json.dumps(d, ensure_ascii=False, separators=(",", ":"))) + ("\n" if raw.endswith("\n") else ""))
    print(lg, k)
