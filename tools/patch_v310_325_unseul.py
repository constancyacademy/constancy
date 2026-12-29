#!/usr/bin/env python3
"""• Développeur, 29.12.2026 · DEPART1, fin, et textes manquants (refus du • Testeur sur e7f032b, points 10 et liste fixe).
· La carte « Rattrape la voiture » est seule à l'écran : Le titre du lieu, « Radio · 3 stations » et le défi du jour attendent leur tour, au lieu de s'écrire dessus. Ils arrivent ensuite, rien n'est retiré.
· Traductions ajoutées dans les 5 dictionnaires : Étape « Ta première vraie voiture », carte de réparation, bouton de vue.
?propose=0 redonne l'ancien ordre. Usage : python3 tools/patch_v310_325_unseul.py index.html assets/i18n · rejouable, après propose."""
MARQUE = "function propSeule("
import json, sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
d18 = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"
s = open(f, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

if MARQUE in s: print("déjà posé")
else:
    rep("function propHistoire() {", "/* la carte est à l'écran, ou va y venir (elle suit de près la fin d'une mission d'histoire) : titre du lieu, radio et défi du jour attendent */\nfunction propSeule() { return PROP.on && (!!PROP.el || performance.now() - PROP.fin < 8000); }\nfunction propHistoire() {")
    rep("const ztBusy = !!G.stars ||", "const ztBusy = !!G.stars || propSeule() /* V310.325 */ ||")
    rep("if (G.dailyT > 14 && !G.mission) { G.dailyShown = true;", "if (G.dailyT > 14 && !G.mission && !propSeule()) { G.dailyShown = true;")
    rep("else if (son && !P.radio && (P.radVu || 0) < 2 && (P.deliveries || 0) >= 1) {", "else if (son && !P.radio && (P.radVu || 0) < 2 && (P.deliveries || 0) >= 1 && !propSeule()) {")
    open(f, "w", encoding="utf-8").write(s)
    print("unseul posé")

# français → anglais (en.json), puis anglais → langue
FR = {"Ta première vraie voiture": "Your first real car", "Vue et boutique": "View and shop"}
X = {
    "Your first real car": ("Dein erstes richtiges Auto", "Tu primer coche de verdad", "Seu primeiro carro de verdade", "Твоя первая настоящая машина"),
    "View and shop": ("Ansicht und Shop", "Vista y tienda", "Visão e loja", "Вид и магазин"),
    "Your car is damaged": ("Dein Auto ist beschädigt", "Tu coche está dañado", "Seu carro está danificado", "Твоя машина повреждена"),
    "Your car is damaged.": ("Dein Auto ist beschädigt.", "Tu coche está dañado.", "Seu carro está danificado.", "Твоя машина повреждена."),
    "Body straightened, no more smoke: good as new.": ("Karosserie gerichtet, kein Rauch mehr: wie neu.", "Carrocería enderezada, sin humo: como nuevo.", "Lataria desamassada, sem fumaça: como novo.", "Кузов выправлен, дыма больше нет: как новая."),
    "Repair": ("Reparieren", "Reparar", "Consertar", "Починить"),
    "You need $# more": ("Dir fehlen $#", "Te faltan $#", "Faltam $#", "Не хватает $#"),
    "Car repaired.": ("Auto repariert.", "Coche reparado.", "Carro consertado.", "Машина починена."),
    "The garage fixes it for $#: GPS, Garage.": ("Die Werkstatt repariert es für $#: GPS, Garage.", "El taller lo repara por $#: GPS, Garaje.", "A oficina conserta por $#: GPS, Garagem.", "В гараже починят за $#: GPS, Гараж."),
    "cash": ("Kontostand", "dinero", "dinheiro", "баланс"),
}
n = 0
for k, l in enumerate(["en", "de", "es", "pt", "ru"]):
    p = f"{d18}/{l}.json"; brut = open(p, encoding="utf-8").read(); d = json.loads(brut)
    for a, b in (FR.items() if l == "en" else ((a, v[k - 1]) for a, v in X.items())):
        if a not in d: d[a] = b; n += 1
    ind = 1 if brut.startswith("{\n \"") else 0 if brut.startswith("{\n\"") else None
    sep = (",", ":") if '":"' in brut[:400] else None
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if brut.endswith("\n") else ""))
print("textes ajoutés", n)
