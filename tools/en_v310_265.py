# V310.265 : textes anglais des messages de l'OVNI refusé
import json, sys
p = sys.argv[1]; d = json.load(open(p, encoding="utf-8"))
d.update({"Sors de ton véhicule": "Get out of your vehicle", "pour appeler l'OVNI.": "to call the UFO.", "Sors de ton véhicule pour appeler l'OVNI.": "Get out of your vehicle to call the UFO.", "L'OVNI arrive dès que tu reprends la partie.": "The UFO comes as soon as you resume the game."})
json.dump(d, open(p, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
