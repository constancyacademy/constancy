# V310.282 · lot missions : nouvelle mission d'action « La panne » (le joueur RÉPARE, règle de Thomas : sauve, fuit, répare ou poursuit, jamais d'arme)
# Une voiture en panne, warnings allumés, au bord d'une rue devant le joueur · 75 s pour la rejoindre, s'arrêter à côté et rester 3 s · +1 500 $ (+600 $ si en avance)
# Elle tourne avec le fourgon, le code rouge et le crew (une sur quatre) · ?mission=panne pour la forcer
# Usage : python3 tools/patch_v310_282_panne.py entree.html sortie.html en.json [dc/en.json]
import sys, json
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

rep('/[?&]mission=(fourgon|rouge|crew|cascade|escadrille|traineau)/', '/[?&]mission=(fourgon|rouge|crew|cascade|escadrille|traineau|panne)/')
rep('["fourgon", "rouge", "crew"][ACT.rot % 3]', '["fourgon", "rouge", "crew", "panne"][ACT.rot % 4]')

START = '''else if (k === "panne") { const h = c.h || 0; let o = { x: clamp(c.x + Math.sin(h) * 200, -HALF + 40, HALF - 40), z: clamp(c.z + Math.cos(h) * 200, -HALF + 40, HALF - 40) }; let sp = null; try { const q = streetSpot(o); if (q && isFinite(q[0]) && isFinite(q[1])) sp = { x: q[0], z: q[1] }; } catch (e) {} if (!sp) sp = { x: rc(nearestNode(o.x, o.z)[0]) + ROAD / 2 + 3, z: rc(nearestNode(o.x, o.z)[1]) };
    let m = null; try { const def = Object.assign({}, CARS.find(q => q.id === "suv") || CARS[0], { color: 0xc23a2e }); m = makeCar(def); } catch (e) {} if (m) { m.position.set(sp.x, Math.max(0, GH(sp.x, sp.z)), sp.z); m.rotation.y = h + Math.PI / 2; scene.add(m); ACT.objs.push(m); ACT.pc = m;
      try { const tx = glowTexture(); ACT.haz = []; [[0.85, 2.1], [-0.85, 2.1], [0.85, -2.1], [-0.85, -2.1]].forEach(([x, z]) => { const sp2 = new THREE.Sprite(new THREE.SpriteMaterial({ map: tx, color: 0xffa21a, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); sp2.scale.set(1.3, 1.3, 1); sp2.position.set(x, 0.85, z); m.add(sp2); ACT.haz.push(sp2); }); } catch (e) {} }
    try { const b = lightBeam(60, 1.6, 2.6, 0xffa21a); b.position.set(sp.x, 0, sp.z); b.material.uniforms.k.value = 1; scene.add(b); ACT.objs.push(b); ACT.beam = b; } catch (e) {}
    ACT.vx = sp.x; ACT.vz = sp.z; ACT.rep = 0; ACT.t = 75; actGps(sp.x, sp.z); actFlash("PANNE !"); actBar("LA PANNE", "Arrête-toi à côté de la voiture."); help("<b>Panne en pleine rue.</b> Une conductrice est bloquée, warnings allumés. Va l'aider !", 6); }
  '''
rep('else if (k === "escadrille") { const h = c.h || 0; let x = c.x', START + 'else if (k === "escadrille") { const h = c.h || 0; let x = c.x')

UPD = '''else if (ACT.k === "panne") { const blink = Math.floor(T * 2.4) % 2 === 0; (ACT.haz || []).forEach(q => q.visible = blink); if (ACT.beam) ACT.beam.material.uniforms.k.value = 0.7 + 0.3 * Math.sin(T * 5);
    const d = Math.hypot(ACT.vx - me.x, ACT.vz - me.z); if (d < 10 && spd < 3) { ACT.rep += dt; actUI(Math.min(1, ACT.rep / 3), ACT.t, "Réparation…", "RÉPARATION"); if (ACT.rep >= 3) { if (ACT.pc) (ACT.haz || []).forEach(q => q.visible = false); actEnd(true); } } else { ACT.rep = Math.max(0, ACT.rep - dt * 2); actUI(1 - ACT.t / 75, ACT.t, d < 10 ? "Arrête-toi…" : "Voiture en panne à " + Math.round(d) + " m", "LA PANNE"); }
    if (ACT.on && ACT.t <= 0) actEnd(false, "temps"); }
  '''
rep('else if (ACT.k === "escadrille") {', UPD + 'else if (ACT.k === "escadrille") {')

END = '''else if (k === "panne") { const bonus = ACT.t >= 30 ? 600 : 0; pay(1500 + bonus); help(bonus ? "<b>Moteur reparti, en un éclair.</b> « Vous m'avez sauvé la soirée ! » +2 100 $" : "<b>Moteur reparti.</b> « Vous m'avez sauvé la soirée ! » +1 500 $", 6); try { feedPost("ville", "Une voiture en panne en pleine rue… un livreur s'arrête et la fait repartir. Constancy City, ville de gens bien. 🔧", { toast: false }); } catch (e) {} }
    '''
rep('else if (k === "rouge") { const bonus', END + 'else if (k === "rouge") { const bonus')
rep(': k === "escadrille" ? "<b>Aucun anneau cette fois.</b> Vise le centre du prochain. +150 $" :', ': k === "escadrille" ? "<b>Aucun anneau cette fois.</b> Vise le centre du prochain. +150 $" : k === "panne" ? "<b>La dépanneuse est arrivée avant toi.</b> Arrête-toi plus vite la prochaine fois. +150 $" :')
open(dst, "w", encoding="utf-8").write(s)

EN = {
  "PANNE !": "BREAKDOWN!",
  "LA PANNE": "THE BREAKDOWN",
  "Arrête-toi à côté de la voiture.": "Stop next to the car.",
  "Panne en pleine rue.": "Breakdown in the middle of the street.",
  "Une conductrice est bloquée, warnings allumés. Va l'aider !": "A driver is stuck with her hazard lights on. Go help her!",
  "Voiture en panne à # m": "Broken-down car # m away",
  "Réparation…": "Repairing…",
  "RÉPARATION": "REPAIR",
  "La dépanneuse est arrivée avant toi.": "The tow truck got there first.",
  "Arrête-toi plus vite la prochaine fois. +# $": "Stop sooner next time. +$#",
  "Moteur reparti.": "Engine's running again.",
  "Moteur reparti, en un éclair.": "Engine running again, in a flash.",
  "« Vous m'avez sauvé la soirée ! » +# $": "“You saved my evening!” +$#",
  "Une voiture en panne en pleine rue… un livreur s'arrête et la fait repartir. Constancy City, ville de gens bien. 🔧": "A car broke down in the middle of the street… a delivery driver stopped and got it running again. Constancy City, a city of good people. 🔧",
}
for p in sys.argv[3:]:
    d = json.load(open(p, encoding="utf-8"))
    for k, v in EN.items(): d.setdefault(k, v)
    open(p, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, separators=(",", ":")))
print("ok panne")
