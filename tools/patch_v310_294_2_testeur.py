#!/usr/bin/env python3
# V310.294.2 · correctifs du Testeur (refus 294.1 du 17/12 21h55)
#  1) garage : le message de réparation passe par la bulle d'aide (jamais mise en attente le jour 1) et remplace « Your car is damaged »
#  2) fumée : les bouffées finissent toujours de monter et de s'effacer, même quand la voiture vient d'être réparée
#  3) i/s téléphone : pas de reflets sur téléphone et tablette (ordinateur seulement)
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(P, encoding="utf-8").read()

def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        raise SystemExit("compte %d au lieu de %d pour : %s" % (c, n, a[:90]))
    s = s.replace(a, b)

# 1) message de réparation immédiat, dans la bulle d'aide
rep("""  notify("gold", shT(`<b>Garage : voiture réparée.</b> Carrosserie redressée, moteur réglé${cost ? ` · −$${fmt(cost)}` : ""}.`, `<b>Garage: car repaired.</b> Body straightened, engine tuned${cost ? ` · −$${fmt(cost)}` : ""}.`), 5); return true; }""",
    """  help(shT(`<b>Garage : voiture réparée.</b> Carrosserie redressée, moteur réglé${cost ? ` · −$${fmt(cost)}` : " · offert"}.`, `<b>Garage: car repaired.</b> Body straightened, engine tuned${cost ? ` · −$${fmt(cost)}` : " · free"}.`), 5); return true; }""")
# 2) fumée : mise à jour des bouffées même sans dégâts, seule la naissance demande la voiture abîmée
rep("""function dmgSmoke(m, lv, dt) { const bb = m.userData.dmgBB; if (!bb) return; if (!DMG.tex)""",
    """function dmgSmoke(m, lv, dt) { const bb = m.userData.dmgBB; if (!DMG.tex)""")
rep("""DMG.smT -= dt; if (lv >= 0.5 && DMG.smT <= 0 && !G.inside) {""",
    """DMG.smT -= dt; if (bb && lv >= 0.5 && DMG.smT <= 0 && !G.inside) {""")
rep("""const lv = L.length ? dmgLevel() : 0; if (lv >= 0.5 || DMG.smk.length) dmgSmoke(m, lv, Math.min(dt, 0.1)); }""",
    """const lv = L.length ? dmgLevel() : 0; if (lv >= 0.5 || DMG.smk.some(p => p.t < p.life)) dmgSmoke(m, lv, Math.min(dt, 0.1)); }""")
# 3) reflets sur ordinateur seulement
rep("""function cenvScan() { if (!CENV.on || !scene || typeof carMesh === "undefined") return;""",
    """function cenvScan() { if (!CENV.on || PHONE || !scene || typeof carMesh === "undefined") return;""")
rep("p.s.material.opacity = p.a * Math.min(1, u * 6) * (1 - u); }", "p.s.material.opacity = Math.max(0, p.a * Math.min(1, u * 6) * (1 - u)); if (p.t >= p.life) p.s.visible = false; }")
open(P, "w", encoding="utf-8").write(s)
print("ok 294.2")
