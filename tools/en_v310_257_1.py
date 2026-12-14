# en.json · phrases entières de livraison de véhicule (V310.257.1)
import json,sys
p=sys.argv[1]; d=json.load(open(p))
add={"livré sur l'eau, juste devant toi.":"delivered on the water, right in front of you.","livrée sur l'eau, juste devant toi.":"delivered on the water, right in front of you.","livré juste à côté de toi.":"delivered right next to you.","livrée juste à côté de toi.":"delivered right next to you.","livrée juste à côté de toi. Bonne route.":"delivered right next to you. Enjoy the ride.","livrée sous tes roues. Bonne route.":"delivered under your wheels. Enjoy the ride.","Bonne route.":"Enjoy the ride.","On amène ton":"Bringing your","… quelques secondes.":"… a few seconds.","Motocross":"Motocross","Jet-ski":"Jet ski","Vedette":"Speedboat","Yacht":"Yacht","Yacht Constancy":"Constancy Yacht"}
d.update(add); open(p,'w').write(json.dumps(d,ensure_ascii=False,separators=(',',':'))); print(len(d))
