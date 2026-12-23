#!/usr/bin/env python3
# PR12 · Taxi et voleur de Mamie remplacés dans la suite du Jour 1 par la pluie de billets et le rodéo de Mamie (validé par Thomas le 23.12.2026 à 10h04).
#   Le taxi et le voleur restent dans le jeu. Les deux nouvelles missions tournent aussi avec celles de la ville, avec carte, médaille, revanche et trophée (LM2).
#   Pose aussi le socle des missions ajoutées (tools/missions/actes.js), réutilisé par LM4, LM7 et LM8.
#   ?pr12=0 = l'ancienne suite du Jour 1 · ?mission=billets ou ?mission=rodeo = la mission tout de suite (essais).
#   Modèle : assets/3d/dirigeable.glb (48 Ko, n° 124 du • Graphiste), chargé seulement quand la mission commence.
#   À poser après PR13, LM2, LM9 et LV3.
# usage : python3 tools/patch_missions_pr12.py index.html assets/i18n
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "missions"))
from commun import poser

poser("PR12", "const ACTX =", [
    # la suite du Jour 1
    ('const J1S_ROT = ["eclair", "course", "vtc", "citerne", "livraison", "voisin", "mamie", "taxi"];',
     'const J1S_ROT = ["eclair", "course", "vtc", "citerne", "livraison", "voisin"].concat(/[?&]pr12=0\\b/.test(location.search) ? ["mamie", "taxi"] : ["rodeo", "billets"]); /* PR12 */'),
    ('taxi: "Rattrape le taxi", rex:', 'taxi: "Rattrape le taxi", rodeo: "Le rodéo de Mamie", billets: "Pluie de billets", rex:'),
    ('  if (c === "taxi") return !J1S.uses.taxi &&', '  if (c === "rodeo" || c === "billets") return p12Can(c); /* PR12 */\n  if (c === "taxi") return !J1S.uses.taxi &&'),
    ('  if (c === "mamie") { startMamie();', '  if (c === "rodeo" || c === "billets") return p12Go(c); /* PR12 */\n  if (c === "mamie") { startMamie();'),
    # les missions de la ville
    ('return m || null; } catch (e) { return null; } }', 'return m || actxForce() /* PR12 */; } catch (e) { return null; } }'),
    ('(actXmas() || ["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5])', '(actXmas() || actRot() /* PR12 */)'),
    ('function rdfFlash() { const k = ["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5],', 'function rdfFlash() { const k = actRot() /* PR12 */,'),
    ('  if (k === "fourgon") { const mesh = vanMesh();', '  if (ACTX[k]) ACTX[k].go(c); /* PR12 */\n  else if (k === "fourgon") { const mesh = vanMesh();'),
    ('  if (ACT.k === "fourgon") { const a = ACT.van;', '  if (ACTX[ACT.k]) ACTX[ACT.k].tick(dt, me, spd); /* PR12 */\n  else if (ACT.k === "fourgon") { const a = ACT.van;'),
    ('    if (k === "fourgon") { pay(2500);', '    if (ACTX[k]) ACTX[k].end(true, pay); /* PR12 */\n    else if (k === "fourgon") { pay(2500);'),
    ('pay(150); help(k === "fourgon" ?', 'if (ACTX[k]) ACTX[k].end(false, pay); /* PR12 */ else pay(150), help(k === "fourgon" ?'),
    ('function actClean() { ACT.objs.forEach(', 'function actClean() { acxOff(); /* PR12 */ ACT.objs.forEach('),
    # la médaille
    ('let v = k === "fourgon" ? (MIS.left || 0) : ACT.t;', 'let v = ACTX[k] ? ACTX[k].v() /* PR12 */ : k === "fourgon" ? (MIS.left || 0) : ACT.t;'),
    ('const g = T.g2 && v >= T.or ? T.g2 : T.g;', 'const g = ACTX[k] && ACTX[k].gain ? fmtSp(ACTX[k].gain()) + " $" /* PR12 */ : T.g2 && v >= T.or ? T.g2 : T.g;'),
], js=["dessins5.js", "actes.js", "pr12.js"], cles={
    "Le rodéo de Mamie": ("Grandma's joyride", "Omas Spritztour", "El rodeo de la abuela", "O rolê da vovó", "Покатушки бабули"),
    "LE RODÉO DE MAMIE": ("GRANDMA'S JOYRIDE", "OMAS SPRITZTOUR", "EL RODEO DE LA ABUELA", "O ROLÊ DA VOVÓ", "ПОКАТУШКИ БАБУЛИ"),
    "Pluie de billets": ("Money rain", "Geldregen", "Lluvia de billetes", "Chuva de dinheiro", "Денежный дождь"),
    "PLUIE DE BILLETS": ("MONEY RAIN", "GELDREGEN", "LLUVIA DE BILLETES", "CHUVA DE DINHEIRO", "ДЕНЕЖНЫЙ ДОЖДЬ"),
    "PLUIE DE BILLETS !": ("MONEY RAIN!", "GELDREGEN!", "¡LLUVIA DE BILLETES!", "CHUVA DE DINHEIRO!", "ДЕНЕЖНЫЙ ДОЖДЬ!"),
    "RODÉO !": ("JOYRIDE!", "SPRITZTOUR!", "¡RODEO!", "ROLÊ!", "ПОКАТУШКИ!"),
    "Reste collé…": ("Stay on it…", "Bleib dran…", "Sigue pegado…", "Continue colado…", "Держись рядом…"),
    "Rodéo de Mamie": ("Grandma's joyride", "Omas Spritztour", "Rodeo de la abuela", "Rolê da vovó", "Покатушки бабули"),
    "Ramasse tout ce que tu peux": ("Grab all you can", "Sammle so viel du kannst", "Recoge todo lo que puedas", "Pegue tudo o que puder", "Собери сколько сможешь"),
    "Colle Mamie jusqu'à ce qu'elle s'arrête": ("Stay on Grandma until she stops", "Bleib an Oma dran, bis sie anhält", "Pégate a la abuela hasta que pare", "Cole na vovó até ela parar", "Держись за бабулей, пока она не остановится"),
    "Colle Mamie jusqu'à ce qu'elle s'arrête.": ("Stay on Grandma until she stops.", "Bleib an Oma dran, bis sie anhält.", "Pégate a la abuela hasta que pare.", "Cole na vovó até ela parar.", "Держись за бабулей, пока она не остановится."),
    "Un dirigeable rose perd ses billets au-dessus de la ville.": ("A pink airship is dropping cash over the city.", "Ein rosa Luftschiff verliert Geldscheine über der Stadt.", "Un dirigible rosa pierde billetes sobre la ciudad.", "Um dirigível rosa está perdendo dinheiro sobre a cidade.", "Розовый дирижабль теряет купюры над городом."),
    "Mamie Josette fait un rodéo au volant d'une coupé néon.": ("Grandma Josette is joyriding in a neon coupe.", "Oma Josette dreht mit einem Neon-Coupé durch.", "La abuela Josette hace un rodeo con un cupé neón.", "A vovó Josette está dando um rolê num cupê neon.", "Бабуля Жозетт гоняет на неоновом купе."),
    "Dirigeable à # m": ("Airship # m away", "Luftschiff in # m", "Dirigible a # m", "Dirigível a # m", "Дирижабль: # м"),
    "Rejoins le dirigeable rose.": ("Head to the pink airship.", "Fahr zum rosa Luftschiff.", "Ve hacia el dirigible rosa.", "Vá até o dirigível rosa.", "Езжай к розовому дирижаблю."),
    "REJOINS LE DIRIGEABLE": ("REACH THE AIRSHIP", "ZUM LUFTSCHIFF", "VE AL DIRIGIBLE", "VÁ ATÉ O DIRIGÍVEL", "К ДИРИЖАБЛЮ"),
    "Un dirigeable rose perd ses billets.": ("A pink airship is losing its cash.", "Ein rosa Luftschiff verliert sein Geld.", "Un dirigible rosa pierde sus billetes.", "Um dirigível rosa está perdendo dinheiro.", "Розовый дирижабль теряет деньги."),
    "Fonce dessous et ramasse tout !": ("Race under it and grab it all!", "Rase drunter und sammle alles ein!", "¡Corre debajo y recógelo todo!", "Corra para baixo dele e pegue tudo!", "Мчись под него и собери всё!"),
    "Les billets tombent derrière toi": ("The cash is falling behind you", "Das Geld fällt hinter dir", "Los billetes caen detrás de ti", "O dinheiro está caindo atrás de você", "Купюры падают позади тебя"),
    "Billets : # · # $": ("Bills: # · $#", "Scheine: # · # $", "Billetes: # · # $", "Notas: # · # $", "Купюры: # · # $"),
    "# billets ramassés.": ("# bills collected.", "# Scheine eingesammelt.", "# billetes recogidos.", "# notas recolhidas.", "Собрано купюр: #."),
    "Il a plu des billets sur Constancy City. Un livreur a tout ramassé. 💸": ("It rained cash over Constancy City. A courier grabbed it all. 💸", "Über Constancy City hat es Geld geregnet. Ein Kurier hat alles eingesammelt. 💸", "Llovieron billetes sobre Constancy City. Un repartidor lo recogió todo. 💸", "Choveu dinheiro em Constancy City. Um entregador pegou tudo. 💸", "Над Constancy City прошёл денежный дождь. Курьер собрал всё. 💸"),
    "Le dirigeable est reparti.": ("The airship is gone.", "Das Luftschiff ist weg.", "El dirigible se ha ido.", "O dirigível foi embora.", "Дирижабль улетел."),
    "Il reviendra. +# $": ("It will be back. +$#", "Es kommt wieder. +# $", "Volverá. +# $", "Ele vai voltar. +# $", "Он вернётся. +# $"),
    "Mamie Josette a pris une coupé néon !": ("Grandma Josette took a neon coupe!", "Oma Josette hat sich ein Neon-Coupé geschnappt!", "¡La abuela Josette ha cogido un cupé neón!", "A vovó Josette pegou um cupê neon!", "Бабуля Жозетт взяла неоновое купе!"),
    "Elle fait un rodéo en ville. Colle-la # secondes !": ("She's joyriding through town. Stay on her for # seconds!", "Sie rast durch die Stadt. Bleib # Sekunden an ihr dran!", "Está de rodeo por la ciudad. ¡Pégate a ella # segundos!", "Ela está dando um rolê pela cidade. Cole nela por # segundos!", "Она гоняет по городу. Держись за ней # секунд!"),
    "À # m · rattrape-la !": ("# m away · catch her!", "Noch # m · hol sie ein!", "A # m · ¡alcánzala!", "A # m · alcance-a!", "# м · догони её!"),
    "J'avais vingt ans, ce soir ! Tiens, les clés, mon petit.": ("I felt twenty again tonight! Here are the keys, dear.", "Heute Abend war ich wieder zwanzig! Hier, die Schlüssel, mein Kleiner.", "¡Esta noche tenía veinte años! Toma, las llaves, cielo.", "Hoje à noite eu tinha vinte anos! Toma, as chaves, meu bem.", "Сегодня мне снова было двадцать! Держи ключи, дружок."),
    "Mamie est rentrée, la coupé aussi.": ("Grandma is home, and so is the coupe.", "Oma ist zu Hause, das Coupé auch.", "La abuela está en casa, y el cupé también.", "A vovó voltou para casa, e o cupê também.", "Бабуля дома, и купе тоже."),
    "Moi ? Un rodéo ? Jamais de la vie. Demandez au petit. 😇": ("Me? A joyride? Never in my life. Ask the kid. 😇", "Ich? Eine Spritztour? Nie im Leben. Fragt den Kleinen. 😇", "¿Yo? ¿Un rodeo? En la vida. Preguntadle al chico. 😇", "Eu? Dar um rolê? Nunca na vida. Pergunte ao garoto. 😇", "Я? Гонять? Да никогда в жизни. Спросите малого. 😇"),
    "Mamie t'a semé.": ("Grandma lost you.", "Oma hat dich abgehängt.", "La abuela te ha dado esquinazo.", "A vovó despistou você.", "Бабуля от тебя ушла."),
    "Elle klaxonne en passant devant le Dépôt. +# $": ("She honks as she drives past the Depot. +$#", "Sie hupt, als sie am Depot vorbeifährt. +# $", "Toca el claxon al pasar por el Depósito. +# $", "Ela buzina ao passar pelo Depósito. +# $", "Она сигналит, проезжая мимо Депо. +# $"),
})
