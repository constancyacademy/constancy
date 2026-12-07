# V310.211d · séance de sport : la jauge descend en bas (à gauche sur ordinateur) pour laisser voir le perso · textes de la séance traduits
# (POUSSE, ALLEZ !, ENCORE !, TIENS !, POUSSE !, VALIDÉ, la consigne, Ressortir : ils sortaient en français sur les plateformes)
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = "#screen.gym3d .gym-art{display:none}"
assert s.count(a) == 1
s = s.replace(a, a + "#screen.gym3d .panel{margin:auto 0 0;max-width:420px;background:rgba(10,8,16,.55);border-radius:14px;padding:12px 14px}#screen.gym3d .panel h2{font-size:22px}@media (min-width:900px) and (orientation:landscape){#screen.gym3d{justify-content:flex-start!important}#screen.gym3d .panel{margin:auto 0 24px 24px}}", 1)
open(p, "w", encoding="utf-8").write(s)
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"POUSSE": "PUSH", "ALLEZ !": "COME ON!", "ENCORE !": "AGAIN!", "TIENS !": "HOLD IT!", "POUSSE !": "PUSH!", "VALIDÉ": "DONE",
      "Tape vite, sans t'arrêter. Jauge pleine = # rep. Clavier : Espace.": "Tap fast, don't stop. Full bar = # rep. Keyboard: Space.", "Ressortir": "Head out"}
TR = {"es": {"PUSH": "EMPUJA", "COME ON!": "¡VAMOS!", "AGAIN!": "¡OTRA!", "HOLD IT!": "¡AGUANTA!", "PUSH!": "¡EMPUJA!", "DONE": "HECHO", "Tap fast, don't stop. Full bar = # rep. Keyboard: Space.": "Toca rápido, sin parar. Barra llena = # rep. Teclado: Espacio.", "Head out": "Salir"},
      "pt": {"PUSH": "EMPURRA", "COME ON!": "VAI!", "AGAIN!": "MAIS UMA!", "HOLD IT!": "SEGURA!", "PUSH!": "EMPURRA!", "DONE": "FEITO", "Tap fast, don't stop. Full bar = # rep. Keyboard: Space.": "Toque rápido, sem parar. Barra cheia = # rep. Teclado: Espaço.", "Head out": "Sair"},
      "de": {"PUSH": "DRÜCK", "COME ON!": "LOS!", "AGAIN!": "NOCHMAL!", "HOLD IT!": "HALTEN!", "PUSH!": "DRÜCK!", "DONE": "GESCHAFFT", "Tap fast, don't stop. Full bar = # rep. Keyboard: Space.": "Tippe schnell, ohne Pause. Volle Leiste = # Wdh. Tastatur: Leertaste.", "Head out": "Raus"},
      "ru": {"PUSH": "ЖМИ", "COME ON!": "ДАВАЙ!", "AGAIN!": "ЕЩЁ!", "HOLD IT!": "ДЕРЖИ!", "PUSH!": "ЖМИ!", "DONE": "ГОТОВО", "Tap fast, don't stop. Full bar = # rep. Keyboard: Space.": "Жми быстро, без остановки. Полная шкала = # повтор. Клавиатура: пробел.", "Head out": "Выйти"}}
def upd(f, m):
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0; ind = 1 if raw.startswith("{\n") else None
    for k, v in m.items():
        if k not in j: j[k] = v; n += 1
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=ind) if ind else json.dumps(j, ensure_ascii=False, separators=(",", ":"))); return n
print("en", upd(os.path.join(d, "en.json"), EN), *[(L, upd(os.path.join(d, L + ".json"), m)) for L, m in TR.items()]); print("211d ok")
