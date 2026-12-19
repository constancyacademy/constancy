# V310.302 : lot A « correctifs express » du Planificateur (retours de Thomas du 19.12 10h26)
import sys
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)
# A3 · Rex du parc : le Rex Tripo chargé à l'approche n'était posé que s'il remplaçait un ancien Rex · sans les dinosaures du pack (téléphone, chargement différé), l'enclos restait vide
rep('if (REX.d && rexKey() && REX.d.key !== rexKey() && REX.swap !== rexKey()) { REX.swap = rexKey(); try { spawnRex(); } catch (e) { console.warn("rex", e); } }',
    'if (rexKey() && (!REX.d || REX.d.key !== rexKey()) && REX.swap !== rexKey()) { REX.swap = rexKey(); try { spawnRex(); } catch (e) { console.warn("rex", e); } } /* V310.302 (Thomas 19.12 : « le Rex dans le parc bugue encore ») : posé aussi quand l\'enclos est vide */')
# A2 · givre : le voile restait 1,5 s (minuterie) après le passage en vue lointaine, 2 à 3 s sur téléphone · il disparaît dès l'image où la vue intérieure n'est plus dessinée
rep('function xmasCock(dt) { try { if (XM.off || !XM.day || XM.day < 1 || !cockpit) return; ',
    'function xmasCock(dt) { try { if (XM.off || !XM.day || XM.day < 1 || !cockpit) return; XWS.hit = true; /* V310.302 */ ')
rep('function updateCamera(dt, follow) { if (vpTick(dt)) return; updateCamera0(dt, follow); ',
    'function xwsOff() { if (!XWS.hit && XWS.fr && XWS.fo) { XWS.fr.style.opacity = 0; XWS.fo = 0; XWS.on = false; clearTimeout(XWS.to); } } /* V310.302 (Thomas 19.12 : « le givre reste 2-3 s en vue lointaine ») */\nfunction updateCamera(dt, follow) { XWS.hit = false; if (vpTick(dt)) { xwsOff(); return; } updateCamera0(dt, follow); xwsOff(); ')
# A1 · conducteur : dans la citadine il était assis à la place arrière, trop bas · dans les voitures basses ses jambes passaient sous la caisse
rep("pr.seatY = low ? -1.04 : clamp(hgt - 1.97, -0.55, 0.1); pr.seatChk = 4; pr.seatDz = 0; }",
    "pr.seatY = low ? -1.04 : clamp(hgt - 1.97, -0.55, 0.1); pr.seatChk = 12; pr.seatDz = 0; if (P.car === \"citadine\" && (!G.ride || G.ride.kind === \"own\")) { pr.seatY += 0.06; pr.seatFw = 0.62; } /* V310.302 (Thomas 19.12 : « le perso de la citadine est assis trop bas ») : place avant, plus haut */ }")
rep("const sz2 = sz + (pr.seatDz || 0);\n      meMesh.position.set(",
    "const sz2 = sz + (pr.seatDz || 0) + (pr.seatFw || 0);\n      meMesh.position.set(")
rep('pr.seatDz = best[0]; const over = top - (best[1] - 0.08); if (over > 0) { pr.seatY -= Math.min(over, 0.75); stat("siege-ajuste"); } }',
    'pr.seatDz = best[0]; const over = top - (best[1] - 0.08); if (over > 0) { pr.seatY -= Math.min(over, 0.75); stat("siege-ajuste"); }'
    ' /* V310.302 (Thomas 19.12 : « le perso dépasse sous la voiture ») : les jambes restent au-dessus du plancher, dans la limite de la place sous le toit */'
    ' try { const top2 = top - (over > 0 ? Math.min(over, 0.75) : 0), room = best[1] - 0.06 - top2, sy = meMesh.scale.y || 1, W2 = new THREE.Vector3(); let need = -1e9; const base = car.position.y;'
    ' meMesh.traverse(o => { if (!o.isBone || !/(pelvis|hips|foot_[lr]|calf_[lr]|leftfoot|rightfoot|leftleg|rightleg)$/i.test(o.name)) return; o.getWorldPosition(W2); rc.set(new THREE.Vector3(W2.x, W2.y - 3, W2.z), new THREE.Vector3(0, 1, 0)); const H = rc.intersectObjects(parts, false).filter(q => q.point.y < W2.y + 0.3); const under = H.length ? H[0].point.y : base + 0.1; need = Math.max(need, under + 0.03 - (W2.y - 0.12 * sy)); });'
    ' if (need > 0.01 && room > 0.01) { pr.seatY += Math.min(need, room); stat("siege-releve"); } } catch (e) {} }')
# A5 · plateaux de la Concession : 7 voitures sur 7 plateaux (vérifié) · une voiture dont le modèle arrivait après la construction gardait sa forme simple pour toujours si elle n'était pas « tardive » (voitures déjà achetées, Coupé, SUV, City) · on attend désormais tout modèle manquant
rep('{ const mk = CAR_MODEL[c.id]; if (mk && !MODELS[mk] && lateCar(mk)) whenModel(mk, () => {',
    '{ const mk = CAR_MODEL[c.id]; if (mk && !MODELS[mk]) srWait(mk, () => {')
rep('function buildShowroom(cx, cz, F, h) {',
    'function srWait(k, f) { const t = setInterval(() => { if (!MODELS[k]) return; clearInterval(t); try { f(); } catch (e) { console.warn("plateau", k, e); } }, 1500); } /* V310.302 (Thomas 19.12 : « vérifier les voitures sur les plateaux de la concession ») */\nfunction buildShowroom(cx, cz, F, h) {')
# A6 · vertical (téléphone tenu droit) : mini-carte et boutons de gauche plus petits et plus espacés · paysage inchangé
rep('vertical-align:1px}\n</style>\n\n<canvas id',
    'vertical-align:1px}\n/* V310.302 (Thomas 19.12 : « en vertical, la minicarte et les icônes de gauche sont trop serrées ») : plus petites et plus aérées, seulement en vertical */\n'
    '@media (orientation:portrait) and (pointer:coarse){.bl .menu-btn,.tl .menu-btn{width:38px!important;height:38px!important;min-width:38px!important}.bl .menu-btn svg,.tl .menu-btn svg{width:19px!important;height:19px!important}.blrow{gap:14px!important;margin-bottom:12px!important}.tl .row{gap:12px!important}#minimap{width:100px!important;height:100px!important}}\n'
    '</style>\n\n<canvas id')
# A4 · deux-roues achetés : livrés à 2,4 m sur le côté, sans repère ni GPS, et introuvables après un rechargement · désormais rangés devant la Concession (un emplacement chacun), repère rose + GPS à l'achat
rep('  else { x = o.x + Math.cos(h0) * 2.4; z = o.z - Math.sin(h0) * 2.4; }\n',
    '  else { const sl = veh2rSlot(id), dS = sl ? Math.hypot(o.x - sl[0], o.z - sl[1]) : 1e9; if (dS < 70) { [x, z] = sl; h = 0; far = "shop"; } else { x = o.x + Math.sin(h0) * 4.5; z = o.z + Math.cos(h0) * 4.5; } } /* V310.302 (Thomas 19.12 : « les deux-roues achetés ne sont jamais visibles ») : devant la Concession, ou juste devant toi */\n')
rep('if (v.cat !== "2r") { G.mineDeliv = id; G.gpsDest = "mine"; G.gpsUser = 1; G.gpsQuiet = false; try { mineMarkSet(v); } catch (e) {} }',
    '{ G.mineDeliv = id; G.gpsDest = "mine"; G.gpsUser = 1; G.gpsQuiet = false; try { mineMarkSet(v); } catch (e) {} } /* V310.302 : repère et GPS pour les deux-roues aussi */')
rep(': `<b>${v.name}</b> livré${v.cat === "2r" && /^(Moto|Trott)/.test(v.name) ? "e" : ""} ${v.cat === "mer" ? "sur l\'eau, juste devant toi" : "juste à côté de toi"}.`, 5); return true; }',
    ': `<b>${v.name}</b> livré${v.cat === "2r" && /^(Moto|Trott)/.test(v.name) ? "e" : ""} ${v.cat === "mer" ? "sur l\'eau, juste devant toi" : "juste à côté de toi"}.`, 5); return true; }\n'
    '/* V310.302 : chaque deux-roues acheté a sa place sur le trottoir de la Concession · il y revient à chaque partie tant que tu ne l\'as pas laissé ailleurs */\n'
    'function veh2rSlot(id) { const sh = LM && LM.shop; if (!sh) return null; const L = VEH.filter(v => v.cat === "2r"), i = L.findIndex(v => v.id === id); if (i < 0) return null; return [sh.x + 5 + i * 1.9, sh.z - 10.3]; }\n'
    'function veh2rShow() { const t = performance.now(); if (t - (veh2rShow.t || 0) < 1000) return; veh2rShow.t = t; if (G.mode !== "play" || !P || !(P.veh || []).length || !LM || !LM.shop) return; const o = G.onFoot ? G.me : G.car; if (!o || Math.hypot(o.x - LM.shop.x, o.z - LM.shop.z) > 220) return;\n'
    '  VEH.forEach(v => { if (v.cat !== "2r" || !P.veh.includes(v.id) || (G.ride && G.ride.mine === v.id) || rentals.some(a => a.mine === v.id)) return; const sl = veh2rSlot(v.id); if (!sl) return; const m = vehMesh(v), [x, z] = sl; m.position.set(x, Math.max(0, GH(x, z)) + 0.25, z); m.rotation.y = 0; scene.add(m); rentals.push({ kind: v.kind, mesh: m, x, z, h: 0, mine: v.id, big: false }); }); }\n')
rep('help(far && v.cat === "mer" ? `', 'help(far === "shop" ? `<b>${v.name}</b> est à toi. ${/^(Moto|Trott)/.test(v.name) ? "Elle" : "Il"} t\'attend devant la concession.` : far && v.cat === "mer" ? `')
rep('try { mineMarkTick(dt); } catch (e) {}', 'try { mineMarkTick(dt); } catch (e) {} try { veh2rShow(); } catch (e) {} /* V310.302 */')
open(p, "w", encoding="utf-8").write(s)
if len(sys.argv) > 2:
    import json
    for d in sys.argv[2:]:
        for lg, k, v in [("en", "est à toi. Il t'attend devant la concession.", "is yours. It's waiting in front of the dealership.")]:
            f = d + "/" + lg + ".json"
            try: T = open(f, encoding="utf-8").read()
            except FileNotFoundError: continue
            if k in json.loads(T): continue
            i = T.rstrip().rindex("}")
            T = T[:i].rstrip() + (',\n ' + json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v, ensure_ascii=False) + '\n' if T.startswith("{\n") else ',' + json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False)) + T[i:]
            json.loads(T); open(f, "w", encoding="utf-8").write(T)
print("ok")
