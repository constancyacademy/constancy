# V310.323 · • Développeur · Lieux · VILLAS ET MAISONS DE CAMPAGNE, PAYÉES EN 4 ÉTAPES (LB3 et PR24)
#   Dessins : 0 au loin, 2 par maison à moins de 700 m (420 sur téléphone), 4 à 6 sur place · Coupure : ?villas=0
# usage : python3 tools/patch_lieux_villas.py index.html assets/i18n   (après patch_lieux_hameau.py et patch_lieux_garage.py) · fichiers lus : tools/lieux_villas.js, tools/lieux_villas_textes.json
# modèles : assets/3d/lieux_pilotis.glb, lieux_pavillon.glb, lieux_bambou.glb, lieux_falaise.glb, lieux_domaine.glb, lieux_portail.glb
import sys, os, json
p = sys.argv[1]; i18n = sys.argv[2] if len(sys.argv) > 2 else "assets/i18n"; s = open(p, encoding="utf-8").read(); here = os.path.dirname(os.path.abspath(__file__))
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:110]); s = s.replace(a, b)
if "const VL = {" in s: print("villas : déjà posé")
else:
    assert "const HB = {" in s and "const GAR = {" in s, "poser d'abord patch_lieux_hameau.py et patch_lieux_garage.py"
    js = open(os.path.join(here, "lieux_villas.js"), encoding="utf-8").read().rstrip("\n")
    rep("function buildAptExteriors() { if (APTX.built", js + "\nfunction buildAptExteriors() { if (APTX.built")
    rep("  AGENCE.forEach(a => { if (!a.price || !APT_SPEC[a.id]) return; let sp = null;", "  AGENCE.forEach(a => { if (!a.price || a.ch || !APT_SPEC[a.id]) return; let sp = null;")
    rep("function updateEggs(dt) { ", "function updateEggs(dt) { try { vlUpdate(dt); } catch (e) { if (!VL.err) { VL.err = 1; console.warn(\"villas\", e); } } ")
    # aucun arbre dans la maison ni sur son allée, le reste de la forêt ne bouge pas
    rep("const hbx = hbNear(x, z);", "const hbx = hbNear(x, z) || vlNear(x, z);")
    rep("function lilasHide(x, z) { if (hbNear(x, z, -1)) return true;", "function lilasHide(x, z) { if (hbNear(x, z, -1) || vlNear(x, z, -1)) return true;")
    rep("|| RTE.rizOff(x, z)) continue;", "|| RTE.rizOff(x, z) || vlNear(x, z, 3)) continue;")
    # l'intérieur, la visite et la porte
    rep("function buildApt(a) {\n", "function buildApt(a) {\n  if (a.ch) return vlIn(a);\n")
    rep("function aptSpot(a) { const S = APT_SPEC[a.id], p = a.at() || { x: 0, z: 0 };\n", "function aptSpot(a) { const S = APT_SPEC[a.id], p = a.at() || { x: 0, z: 0 };\n  if (a.ch) return a.ch.E ? a.ch.E.sp : { x: a.ch.x, z: a.ch.z, y: Math.max(1, landH(a.ch.x, a.ch.z)) + a.ch.fy, ry: a.ch.ry };\n")
    rep("obst: O, ext, gap:", "obst: g.userData.ob || O, ext, gap:")
    rep('for (const E of APTX.list) { const d = Math.hypot(me.x - E.door.x, me.z - E.door.z);', 'for (const E of APTX.list) { if (E.a.ch && !vlOpen(E)) continue; const d = Math.hypot(me.x - E.door.x, me.z - E.door.z);')
    rep("if (GAR.L.some(q => q.id === id)) return;", "if (GAR.L.some(q => q.id === id) || E.a.ch && !garOwn(id)) return;")
    rep("  if (G.inside || Math.abs(o.x) > HALF + 20 || Math.abs(o.z) > HALF + 20) return mursCam(", "  if (G.inside === \"apt\" && APTW.on && APTW.a && APTW.a.ch) return vlCam(o, tx, tz);\n  if (G.inside || Math.abs(o.x) > HALF + 20 || Math.abs(o.z) > HALF + 20) return mursCam(")
    rep("    aptUI(); stat(\"appart-entree-\" + a.id);", "    if (a.ch) vlEnter(); aptUI(); stat(\"appart-entree-\" + a.id);")
    # téléphone, visite et barre du logement : le prix affiché est celui de l'étape à payer
    rep("k = own ? 1 : clamp(P.cash / a.price, 0, 1), EX = APTX", "k = own ? 1 : clamp(P.cash / vlCost(a), 0, 1), EX = APTX")
    rep('''${own ? "✓ À toi" : "$" + fmt(a.price) + (k >= 1 ? " · tu peux l'acheter" : " · il te manque $" + fmt(a.price - P.cash))}</div><div class="bar">''', '''${own ? "✓ À toi" : vlStep(a) + "$" + fmt(vlCost(a)) + (k >= 1 ? " · tu peux l'acheter" : " · il te manque $" + fmt(vlCost(a) - P.cash))}</div><div class="bar">''')
    rep("const a = AGENCE.find(x => x.id === b.dataset.buy); if (!a || P.homes.includes(a.id) || P.cash < a.price) return;", "const a = AGENCE.find(x => x.id === b.dataset.buy); if (a && a.ch) { resume(); vlPay(a); return; } if (!a || P.homes.includes(a.id) || P.cash < a.price) return;")
    rep('''${a.name} · ${own ? "✓ À toi" : "$" + fmt(a.price)}</span>${!own && P.cash >= a.price ?''', '''${a.name} · ${own ? "✓ À toi" : vlStep(a) + "$" + fmt(vlCost(a))}</span>${vlWakeBtn(a)}${!own && P.cash >= vlCost(a) ?''')
    rep('u.querySelector("#aptOut").onclick = () => leaveApt(); const sg = u.querySelector("#aptSign"); if (sg) sg.onclick = () => { if (', 'u.querySelector("#aptOut").onclick = () => leaveApt(); vlWakeOn(a); const sg = u.querySelector("#aptSign"); if (sg) sg.onclick = () => { if (a.ch) { if (vlPay(a)) aptUI(); return; } if (')
    rep('''"$" + fmt(a.price) + (P.cash >= a.price ? " · tu peux signer" : " · il te manque $" + fmt(a.price - P.cash))}''', '''vlStep(a) + "$" + fmt(vlCost(a)) + (P.cash >= vlCost(a) ? " · tu peux signer" : " · il te manque $" + fmt(vlCost(a) - P.cash))}''')
    rep('''${!own && P.cash >= a.price ? `<button class="btn" id="vSign" type="button">✍️ Signer · $${fmt(a.price)}</button>`''', '''${!own && P.cash >= vlCost(a) ? `<button class="btn" id="vSign" type="button">✍️ Signer · $${fmt(vlCost(a))}</button>`''')
    rep('if (sg) sg.addEventListener("click", () => { if (P.homes.includes(a.id)', 'if (sg) sg.addEventListener("click", () => { if (a.ch) { if (vlPay(a)) visitUI(); return; } if (P.homes.includes(a.id)')
    # le réveil dans la maison choisie
    rep("else if (home) { startInHome(P.day === 1);", "else if (home) { startInHome(P.day === 1); vlWake();")
    open(p, "w", encoding="utf-8").write(s); print("villas posées")
f0 = os.path.join(here, "lieux_villas_textes.json")
T = json.load(open(f0, encoding="utf-8")) if os.path.exists(f0) else {}
for lg in ("en", "de", "es", "pt", "ru"):
    f = os.path.join(i18n, lg + ".json"); raw = open(f, encoding="utf-8").read(); d = json.loads(raw); n = 0
    for k, v in T.items():
        if k not in d: d[k] = v[lg]; n += 1
    if n:
        ind = None if raw.count("\n") < 5 else 1 if '\n "' in raw else 2
        sep = (",", ":") if ind is None and '": "' not in raw[:400] else None
        open(f, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind, separators=sep) + ("\n" if raw.endswith("\n") else "")); print(lg, "+", n)
