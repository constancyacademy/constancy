# V310.283 · lot missions : nouvelle mission d'action « Les paparazzis » (le joueur FUIT, règle de Thomas : sauve, fuit, répare ou poursuit, jamais d'arme)
# Deux voitures de paparazzis, flashs qui crépitent, te prennent en chasse · 50 s pour les semer (à plus de 110 m pendant 3 s) ou tenir jusqu'au bout
# Collés à moins de 8 m pendant 4 s = photo volée (échec) · +1 800 $ (+600 $ si semés avec 20 s restantes) · une mission sur cinq · ?mission=paparazzi
# Usage : python3 tools/patch_v310_283_paparazzi.py entree.html sortie.html en.json [dc/en.json]
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('|traineau|panne)/', '|traineau|panne|paparazzi)/')
rep('["fourgon", "rouge", "crew", "panne"][ACT.rot % 4]', '["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5]')

START = '''else if (k === "paparazzi") { const sp = Math.min(31, carDef().max * 0.84); let tx = null; try { tx = glowTexture(); } catch (e) {}
    for (let q = 0; q < 2; q++) { const m = actCar("car_sport", q ? 0x1c1c22 : 0x2a2a30), ag = agent(m, sp, actNode(c, 1 + q)); ag.fl = []; if (tx) for (let f = 0; f < 2; f++) { const s2 = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, color: 0xffffff, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); s2.scale.set(2.4, 2.4, 1); s2.position.set(f ? -0.6 : 0.6, 1.7, 1.2); s2.visible = false; m.add(s2); ag.fl.push(s2); } ACT.ags.push(ag); }
    ACT.t = 50; ACT.lost = 0; ACT.seen = false; actFlash("PAPARAZZIS !"); actBar("LES PAPARAZZIS", "Sème-les."); help("<b>Tu es devenu célèbre.</b> Deux voitures de paparazzis veulent la photo du livreur héros. Sème-les !", 6); shakeAdd(0.4); }
  '''
rep('else if (k === "panne") { const h = c.h || 0;', START + 'else if (k === "panne") { const h = c.h || 0;')

UPD = '''else if (ACT.k === "paparazzi") { let close = false, dmin = 1e9;
    ACT.ags.forEach(ag => { const d0 = Math.hypot(ag.x - me.x, ag.z - me.z); ag.speed = ag.base * (d0 > 70 ? 1.12 : 1); stepAgent(ag, dt, chooseChase); const d = Math.hypot(ag.x - me.x, ag.z - me.z); dmin = Math.min(dmin, d); if (d < 22 && d > 0.1) { const s = Math.min(1, dt * 1.8); ag.x += (me.x - ag.x) * s * 0.3; ag.z += (me.z - ag.z) * s * 0.3; ag.mesh.position.set(ag.x, 0, ag.z); } if (d < 9) close = true; (ag.fl || []).forEach((f, i) => f.visible = d < 60 && Math.sin(T * (17 + i * 5) + i * 2) > 0.82); });
    if (close) { ACT.caught += dt; shakeAdd(0.1); } else ACT.caught = Math.max(0, ACT.caught - dt * 0.3);
    if (dmin < 45) ACT.seen = true; if (dmin > 110 && (ACT.seen || ACT.t < 38)) ACT.lost += dt; else ACT.lost = Math.max(0, ACT.lost - dt);
    actUI(Math.max(ACT.lost / 3, 1 - ACT.t / 50), ACT.t, close ? "Ils te mitraillent ! Accélère !" : dmin > 110 && (ACT.seen || ACT.t < 38) ? "Presque semés…" : "Paparazzis à " + Math.round(dmin) + " m · sème-les !", ACT.caught > 0 ? "PHOTOGRAPHIÉ" : "LES PAPARAZZIS");
    if (ACT.lost >= 3 || (ACT.t <= 0 && dmin > 40)) actEnd(true); else if (ACT.caught >= 4 || ACT.t <= 0) actEnd(false, "photo"); }
  '''
rep('else if (ACT.k === "panne") {', UPD + 'else if (ACT.k === "panne") {')

END = '''else if (k === "paparazzi") { const bonus = ACT.t >= 20 ? 600 : 0; pay(1800 + bonus); help(bonus ? "<b>Semés en un éclair.</b> Pas de photo aujourd'hui. +2 400 $" : "<b>Paparazzis semés.</b> Pas de photo aujourd'hui. +1 800 $", 6); try { feedPost("ville", "Des paparazzis ont pris en chasse le livreur dont tout le monde parle… et l'ont perdu en ville. 📸", { toast: false }); } catch (e) {} }
    '''
rep('else if (k === "panne") { const bonus', END + 'else if (k === "panne") { const bonus')
rep(': k === "panne" ? "<b>La dépanneuse est arrivée avant toi.</b>', ': k === "paparazzi" ? "<b>Photo volée.</b> Ta tête fait la une demain. +150 $" : k === "panne" ? "<b>La dépanneuse est arrivée avant toi.</b>')
open(dst, "w", encoding="utf-8").write(s)

EN = {
  "PAPARAZZIS !": "PAPARAZZI!",
  "LES PAPARAZZIS": "THE PAPARAZZI",
  "Sème-les.": "Lose them.",
  "Tu es devenu célèbre.": "You're famous now.",
  "Deux voitures de paparazzis veulent la photo du livreur héros. Sème-les !": "Two paparazzi cars want a shot of the hero courier. Lose them!",
  "Ils te mitraillent ! Accélère !": "They're snapping away! Speed up!",
  "Presque semés…": "Almost lost them…",
  "Paparazzis à # m · sème-les !": "Paparazzi # m away · lose them!",
  "PHOTOGRAPHIÉ": "PHOTOGRAPHED",
  "Semés en un éclair.": "Lost them in a flash.",
  "Paparazzis semés.": "Paparazzi lost.",
  "Pas de photo aujourd'hui. +# $": "No photos today. +$#",
  "Photo volée.": "Photo snapped.",
  "Ta tête fait la une demain. +# $": "Your face makes the front page tomorrow. +$#",
  "Des paparazzis ont pris en chasse le livreur dont tout le monde parle… et l'ont perdu en ville. 📸": "Paparazzi chased the courier everyone's talking about… and lost them in the city. 📸",
}
for p in sys.argv[3:]:
    d = json.load(open(p, encoding="utf-8"))
    for k, v in EN.items(): d.setdefault(k, v)
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("ok paparazzi")
