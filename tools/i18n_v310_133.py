# V310.133 · textes encore en français vus sur pg par la BUSINESS (28/11 9h50) : fenêtre « Give up the mission? », « Bouge », 1re mission (+ es, pt, de)
import json
EN = {"Je continue": "Keep going", "Abandonner · -$#": "Give up · -$#", "Bouge": "Move"}
X = {"es": {"Keep going": "Sigo", "Give up · -$#": "Abandonar · -$#", "Move": "Muévete", "Deliver your first kebab. The GPS is set, follow the line on the map.": "Entrega tu primer kebab. El GPS está listo, sigue la línea en el mapa."},
     "pt": {"Keep going": "Vou continuar", "Give up · -$#": "Desistir · -$#", "Move": "Mexa-se", "Deliver your first kebab. The GPS is set, follow the line on the map.": "Entregue seu primeiro kebab. O GPS está pronto, siga a linha no mapa."},
     "de": {"Keep going": "Weitermachen", "Give up · -$#": "Aufgeben · -$#", "Move": "Beweg dich", "Deliver your first kebab. The GPS is set, follow the line on the map.": "Liefere deinen ersten Kebab. Das GPS ist eingestellt, folge der Linie auf der Karte."}}
def upd(f, D):
    d = json.load(open(f, encoding="utf-8")); n = 0
    for k, v in D.items():
        if d.get(k) != v: d[k] = v; n += 1
    json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":")); return n
print("en", upd("assets/i18n/en.json", EN))
for L, D in X.items(): print(L, upd("assets/i18n/%s.json" % L, D))
# 133d : première livraison évidente
EN2 = {"Livre ta première commande · suis la flèche violette": "Deliver your first order · Follow the purple arrow", "Glisse le pouce vers le haut pour rouler. Suis la flèche violette.": "Slide your thumb up to drive. Follow the purple arrow.", "Reste appuyé sur ↑ ou W pour rouler. Suis la flèche violette.": "Hold ↑ or W to drive. Follow the purple arrow."}
X2 = {"es": {"Deliver your first order · Follow the purple arrow": "Entrega tu primer pedido · Sigue la flecha morada", "Slide your thumb up to drive. Follow the purple arrow.": "Desliza el pulgar hacia arriba para conducir. Sigue la flecha morada.", "Hold ↑ or W to drive. Follow the purple arrow.": "Mantén ↑ o W para conducir. Sigue la flecha morada."},
      "pt": {"Deliver your first order · Follow the purple arrow": "Entregue seu primeiro pedido · Siga a seta roxa", "Slide your thumb up to drive. Follow the purple arrow.": "Deslize o polegar para cima para dirigir. Siga a seta roxa.", "Hold ↑ or W to drive. Follow the purple arrow.": "Segure ↑ ou W para dirigir. Siga a seta roxa."},
      "de": {"Deliver your first order · Follow the purple arrow": "Liefere deine erste Bestellung · Folge dem lila Pfeil", "Slide your thumb up to drive. Follow the purple arrow.": "Schieb den Daumen nach oben, um zu fahren. Folge dem lila Pfeil.", "Hold ↑ or W to drive. Follow the purple arrow.": "Halte ↑ oder W gedrückt, um zu fahren. Folge dem lila Pfeil."}}
print("en", upd("assets/i18n/en.json", EN2))
for L, D in X2.items(): print(L, upd("assets/i18n/%s.json" % L, D))
# V310.135 : « Suis le point violet » (mot coloré)
EN3 = {"Suis le": "Follow the", "point violet": "purple dot", "Colis chargé. Suis le": "Package loaded. Follow the"}
X3 = {"es": {"Follow the": "Sigue el", "purple dot": "punto morado", "Package loaded. Follow the": "Paquete cargado. Sigue el"}, "pt": {"Follow the": "Siga o", "purple dot": "ponto roxo", "Package loaded. Follow the": "Pacote carregado. Siga o"}, "de": {"Follow the": "Folge dem", "purple dot": "lila Punkt", "Package loaded. Follow the": "Paket geladen. Folge dem"}}
print("en", upd("assets/i18n/en.json", EN3))
for L, D in X3.items(): print(L, upd("assets/i18n/%s.json" % L, D))
# V310.136 : Rejoins-moi (CrazyGames)
EN4 = {"Mon équipe": "My crew", "Invite tes amis. Gagnez tous les deux.": "Invite your friends. You both win.", "+$# pour ton ami à sa #re livraison.": "+$# for your friend on their first delivery.", "+$# pour toi et le badge Crew quand il l'a faite.": "+$# for you and the Crew badge once they've done it.", "Copier mon lien": "Copy my link", "Amis arrivés :": "Friends joined:", "Le lien d'invitation n'est pas disponible pour le moment.": "The invite link isn't available right now.", "Lien copié.": "Link copied.", "Envoie-le à tes amis.": "Send it to your friends.", "Joue avec tes amis.": "Play with your friends.", "Invite un ami : +$# pour vous deux.": "Invite a friend: +$# for both of you.", "Menu › Inviter un ami": "Menu › Invite a friend", "Inviter un ami": "Invite a friend", "Chargement…": "Loading…", "Plus tard": "Later", "Retour": "Back", "Un ami a": "A friend", "fait sa 1re livraison grâce à toi.": "made their first delivery thanks to you.", "· badge Crew.": "· Crew badge."}
X4 = {"es": {"My crew": "Mi equipo", "Invite your friends. You both win.": "Invita a tus amigos. Ganáis los dos.", "+$# for your friend on their first delivery.": "+$# para tu amigo en su primera entrega.", "+$# for you and the Crew badge once they've done it.": "+$# para ti y la insignia Crew cuando la haga.", "Copy my link": "Copiar mi enlace", "Friends joined:": "Amigos que llegaron:", "Play with your friends.": "Juega con tus amigos.", "Invite a friend: +$# for both of you.": "Invita a un amigo: +$# para los dos.", "Menu › Invite a friend": "Menú › Invitar a un amigo", "Invite a friend": "Invitar a un amigo", "Link copied.": "Enlace copiado.", "Send it to your friends.": "Envíalo a tus amigos."},
      "pt": {"My crew": "Minha equipe", "Invite your friends. You both win.": "Convide seus amigos. Os dois ganham.", "+$# for your friend on their first delivery.": "+$# para seu amigo na primeira entrega dele.", "+$# for you and the Crew badge once they've done it.": "+$# para você e o selo Crew quando ele fizer.", "Copy my link": "Copiar meu link", "Friends joined:": "Amigos que chegaram:", "Play with your friends.": "Jogue com seus amigos.", "Invite a friend: +$# for both of you.": "Convide um amigo: +$# para os dois.", "Menu › Invite a friend": "Menu › Convidar um amigo", "Invite a friend": "Convidar um amigo", "Link copied.": "Link copiado.", "Send it to your friends.": "Envie para seus amigos."},
      "de": {"My crew": "Meine Crew", "Invite your friends. You both win.": "Lade deine Freunde ein. Ihr gewinnt beide.", "+$# for your friend on their first delivery.": "+$# für deinen Freund bei seiner ersten Lieferung.", "+$# for you and the Crew badge once they've done it.": "+$# für dich und das Crew-Abzeichen, sobald er es geschafft hat.", "Copy my link": "Meinen Link kopieren", "Friends joined:": "Gekommene Freunde:", "Play with your friends.": "Spiel mit deinen Freunden.", "Invite a friend: +$# for both of you.": "Lade einen Freund ein: +$# für euch beide.", "Menu › Invite a friend": "Menü › Freund einladen", "Invite a friend": "Freund einladen", "Link copied.": "Link kopiert.", "Send it to your friends.": "Schick ihn deinen Freunden."}}
print("en", upd("assets/i18n/en.json", {k: v for k, v in EN4.items() if k not in json.load(open("assets/i18n/en.json", encoding="utf-8"))}))
for L, D in X4.items(): print(L, upd("assets/i18n/%s.json" % L, D))
print("en", upd("assets/i18n/en.json", {"Un ami a fait sa #re livraison grâce à toi.": "A friend made their first delivery thanks to you.", "# amis ont fait sa #re livraison grâce à toi.": "# friends made their first delivery thanks to you."}))
for L, v in {"es": "Un amigo hizo su primera entrega gracias a ti.", "pt": "Um amigo fez a primeira entrega graças a você.", "de": "Ein Freund hat dank dir seine erste Lieferung gemacht."}.items(): upd("assets/i18n/%s.json" % L, {"A friend made their first delivery thanks to you.": v})
print("en", upd("assets/i18n/en.json", {"Cadeau de ta #re livraison :": "Gift for your first delivery:", "· badge Crew.": "· Crew badge."}))
for L, (a, b) in {"es": ("Regalo de tu primera entrega:", "· insignia Crew."), "pt": ("Presente da sua primeira entrega:", "· selo Crew."), "de": ("Geschenk für deine erste Lieferung:", "· Crew-Abzeichen.")}.items(): upd("assets/i18n/%s.json" % L, {"Gift for your first delivery:": a, "· Crew badge.": b})
# V310.139 : remise du Jour 1 (coupé néon)
EN4 = {"Remise du Jour 1 :": "Day 1 discount:"}
X4 = {"es": {"Day 1 discount:": "Descuento del Día 1:"}, "pt": {"Day 1 discount:": "Desconto do Dia 1:"}, "de": {"Day 1 discount:": "Rabatt an Tag 1:"}}
print("en", upd("assets/i18n/en.json", EN4))
for L, D in X4.items(): print(L, upd("assets/i18n/%s.json" % L, D))
# V310.142 : rappel à pied pendant la 1re livraison
EN5 = {"Touche « Monter » pour prendre ta voiture.": "Tap “Get in” to take your car.", "Appuie sur F pour monter dans ta voiture.": "Press F to get in your car."}
X5 = {"es": {"Tap “Get in” to take your car.": "Toca «Subir» para tomar tu coche.", "Press F to get in your car.": "Pulsa F para subir a tu coche."},
      "pt": {"Tap “Get in” to take your car.": "Toque em «Entrar» para pegar seu carro.", "Press F to get in your car.": "Aperte F para entrar no seu carro."},
      "de": {"Tap “Get in” to take your car.": "Tippe auf „Einsteigen“, um dein Auto zu nehmen.", "Press F to get in your car.": "Drück F, um in dein Auto zu steigen."}}
print("en", upd("assets/i18n/en.json", EN5))
for L, D in X5.items(): print(L, upd("assets/i18n/%s.json" % L, D))
# V310.143 : mot sur le corps après la 1re livraison
EN6 = {"T'inquiète, ton corps va changer si tu restes constant.": "Don't worry, your body will change as you stay consistent."}
X6 = {"es": {"Don't worry, your body will change as you stay consistent.": "Tranquilo, tu cuerpo cambiará si eres constante."}, "pt": {"Don't worry, your body will change as you stay consistent.": "Relaxa, seu corpo vai mudar se você for constante."}, "de": {"Don't worry, your body will change as you stay consistent.": "Keine Sorge, dein Körper verändert sich, wenn du dranbleibst."}}
print("en", upd("assets/i18n/en.json", EN6))
for L, D in X6.items(): print(L, upd("assets/i18n/%s.json" % L, D))
