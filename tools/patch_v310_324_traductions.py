#!/usr/bin/env python3
"""• Développeur, 24.12.2026 · TRAD1 : textes trouvés par le • Testeur, jamais traduits (déjà en ligne). Aucun mot français ne change.
Écran e-mail hors de l'Avent, accueil du Constancy Club, « Livraison suivante … ×2 » en allemand, espagnol, portugais, russe.
Usage : python3 tools/patch_v310_324_traductions.py index.html assets/i18n (index.html n'est pas touché)"""
import json, os, sys
d = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
N = "\u202f"
T = [  # français (None : le texte part déjà en anglais), anglais, allemand, espagnol, portugais, russe
 ("+$# offerts tout de suite.", "+$# free right away.", "+$# sofort geschenkt.", "+$# de regalo ahora mismo.", "+$# de presente agora mesmo.", "+$# в подарок прямо сейчас."),
 ("#" + N + "$ offerts pour commencer.", "#" + N + "$ to get you started.", "#" + N + "$ Startgeschenk.", "#" + N + "$ de regalo para empezar.", "#" + N + "$ de presente para começar.", "#" + N + "$ в подарок на старт."),
 ("Ta progression est gardée.", "Your progress is saved.", "Dein Fortschritt bleibt gespeichert.", "Tu progreso queda guardado.", "Seu progresso fica salvo.", "Твой прогресс сохранится."),
 ("Crée ta", "Make your", "Erstelle deinen", "Crea tu", "Crie seu", "Создай своё"),
 ("sauvegarde", "save", "Speicherstand", "partida guardada", "jogo salvo", "сохранение"),
 ("Sauvegarde", "Save", "Speichern", "Guardar", "Salvar", "Сохранение"),
 ("Garde ton", "Keep your", "Behalte deinen", "Conserva tu", "Guarde seu", "Сохрани свой"),
 ("· facultatif, modifiable plus tard", "· optional, you can change it later", "· optional, später änderbar", "· opcional, puedes cambiarlo después", "· opcional, dá para mudar depois", "· необязательно, можно изменить позже"),
 ("Entre. » · Bienvenue au", "Come in.” · Welcome to the", "Komm rein.“ · Willkommen im", "Entra.» · Bienvenido al", "Entre.” · Bem-vindo ao", "Входи.» · Добро пожаловать в"),
 ("Livraison suivante · # m · +# $ · ×#.", "Next order · # m · +# $ · ×#.", "Nächste Bestellung · # m · +# $ · ×#.", "Siguiente pedido · # m · +# $ · ×#.", "Próximo pedido · # m · +# $ · ×#.", "Следующий заказ · # м · +# $ · ×#."),
 (None, "game", "Spielstand", "partida", "jogo", "прогресс"),
 (None, "Christmas smoke", "Weihnachtsrauch", "humo navideño", "efeito de fumaça natalino", "рождественский дым"),
 (None, "and your +$#", "und deine +$#", "y tus +$#", "e seus +$#", "и свои +$#"),
 (None, "Password", "Passwort", "Contraseña", "Senha", "Пароль"),
 (None, "Show", "Anzeigen", "Mostrar", "Mostrar", "Показать"),
 (None, "Choose my password", "Mein Passwort wählen", "Elegir mi contraseña", "Escolher minha senha", "Выбрать пароль"),
 (None, "Keep playing right away. Confirm the e-mail you get: a pink tyre smoke is waiting for you.", "Du spielst sofort weiter. Bestätige die E-Mail, die du bekommst: Ein rosa Reifenrauch wartet auf dich.", "Sigue jugando ahora mismo. Confirma el correo que recibes: te espera un humo de neumáticos rosa.", "Continue jogando agora mesmo. Confirme o e-mail que você receber: uma fumaça de pneu rosa espera por você.", "Продолжай играть прямо сейчас. Подтверди письмо, которое придёт: тебя ждёт розовый дым из-под шин."),
]
n = 0
for c, l in enumerate(("en", "de", "es", "pt", "ru"), 1):
    p = os.path.join(d, l + ".json"); raw = open(p, encoding="utf-8").read(); j = json.loads(raw); a = 0
    for t in T:
        k, v = (t[0], t[1]) if l == "en" else (t[1], t[c])
        if k and k not in j: j[k] = v; a += 1
    if not a: continue
    ind = 1 if raw.startswith("{\n \"") else 2 if raw.startswith("{\n  \"") else None
    out = json.dumps(j, ensure_ascii=False, indent=ind, separators=(",", ": ") if ind else ((",", ":") if '":"' in raw[:200] else (", ", ": ")))
    assert 0 < len(out) - len(raw) < 2500, (l, len(out), len(raw))
    open(p, "w", encoding="utf-8").write(out + ("\n" if raw.endswith("\n") else "")); n += a
print("posé :", n, "textes" if n else "(déjà posé)")
