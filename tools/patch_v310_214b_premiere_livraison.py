# V310.214b · Expert jeu (7/12 23h46, tâche 1 « 1re livraison sans échec ») · 33 % des joueurs CrazyGames roulent sans finir la 1re livraison
# En voiture, une livraison se valide à 10 m du client (6,5 m avant, à pied inchangé) · 1re livraison seulement :
# passé à moins de 30 m puis à plus de 45 m sans livrer → stat r3-depasse + « Demi-tour : ton client est derrière toi. » (une fois)
# 20 s cumulées à moins de 30 m sans livrer → stat r3-pres-20s, le client 3D marche jusqu'à la voiture (1,5 s) et la livraison se valide
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
a = """    const o = target();
    if (Math.hypot(o.x - M.dx, o.z - M.dz) < 6.5) endMission(true);"""
assert s.count(a) == 1
s = s.replace(a, """    const o = target(), dd = Math.hypot(o.x - M.dx, o.z - M.dz);
    if (dd < (G.onFoot ? 6.5 : 10)) { endMission(true); return; } /* V310.214b : 10 m en voiture */
    if (P && (P.deliveries || 0) === 0 && !CINE.on) { try { /* V310.214b : 1re livraison sans échec */
      const nw = performance.now(); if (dd < 30) { M.wasNear = 1; M.nearT = (M.nearT || 0) + (M.nearL ? Math.min(1, (nw - M.nearL) / 1000) : 0); M.nearL = nw; } else M.nearL = 0; if (M.wasNear && dd > 45 && !M.uTurn) { M.uTurn = 1; stat("r3-depasse"); help("<b>Demi-tour :</b> ton client est derrière toi.", 6); }
      if ((M.nearT || 0) >= 20 && !M.walk) { M.walk = performance.now(); stat("r3-pres-20s"); M.w0 = CLW.obj ? CLW.obj.position.clone() : null; }
      if (M.walk) { const k = Math.min(1, (performance.now() - M.walk) / 1500); if (CLW.obj && M.w0) { CLW.obj.position.x = M.w0.x + (o.x - M.w0.x) * k * 0.85; CLW.obj.position.z = M.w0.z + (o.z - M.w0.z) * k * 0.85; CLW.obj.rotation.y = Math.atan2(o.x - M.w0.x, o.z - M.w0.z); } if (k >= 1) { endMission(true); return; } }
    } catch (e) {} }""")
open(p, "w", encoding="utf-8").write(s)
d = os.path.join(os.path.dirname(os.path.abspath(p)), "assets", "i18n")
EN = {"Demi-tour :": "U-turn:", "ton client est derrière toi.": "your customer is behind you."}
TR = {"es": {"U-turn:": "Media vuelta:", "your customer is behind you.": "tu cliente está detrás de ti."}, "pt": {"U-turn:": "Meia-volta:", "your customer is behind you.": "seu cliente está atrás de você."},
      "de": {"U-turn:": "Wenden:", "your customer is behind you.": "dein Kunde ist hinter dir."}, "ru": {"U-turn:": "Разворот:", "your customer is behind you.": "клиент у тебя за спиной."}}
def upd(f, m):
    raw = open(f, encoding="utf-8").read(); j = json.loads(raw); n = 0; ind = 1 if raw.startswith("{\n") else None
    for k, v in m.items():
        if k not in j: j[k] = v; n += 1
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=ind) if ind else json.dumps(j, ensure_ascii=False, separators=(",", ":"))); return n
print("214b ok", upd(os.path.join(d, "en.json"), EN), *[(L, upd(os.path.join(d, L + ".json"), m)) for L, m in TR.items()])
