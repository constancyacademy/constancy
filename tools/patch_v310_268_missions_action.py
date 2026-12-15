# V310.268 · MISSIONS D'ACTION façon GTA IV (Thomas 15/12 11h17 : « des trucs attractifs, pas aider un voisin à déménager », à moi de choisir et de les mettre en ligne)
# Trois missions qui démarrent toutes seules en ville (après 45 s sans rien faire, ou après une livraison), à tour de rôle :
#  1. LE FOURGON BLINDÉ : un fourgon de la banque s'enfuit · colle-le 5 s · il s'arrête, tu récupères la paie · 2 voitures du crew te prennent en chasse · ramène l'argent au Dépôt en 70 s sans te faire coincer · +2 500 $
#  2. CODE ROUGE : un blessé au bord de la route, chrono 90 s · arrête-toi à côté, il monte · fonce à l'hôpital · +1 500 $ (+500 $ s'il reste 25 s)
#  3. LE DÉFI DU CREW : une voiture du crew te défie · 3, 2, 1 · premier au point d'arrivée (≈ 500 m) · +2 000 $
# Personne n'est blessé (ton du jeu) · jamais au Jour 1 avant 2 livraisons payées (la 1re paie reste intacte) · ?mission=fourgon|rouge|crew pour filmer · stats act-<id>-vu / -etape / -reussi / -rate
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)

ACT = r'''/* ============ V310.268 · MISSIONS D'ACTION (fourgon blindé, code rouge, défi du crew) ============ */
const ACT = { on: false, k: null, st: 0, t: 0, el: null, objs: [], ags: [], rot: 0, cool: 0 };
function actOn() { return typeof ACT !== "undefined" && !!ACT.on; }
function actForce() { try { const m = (location.search.match(/[?&]mission=(fourgon|rouge|crew)/) || [])[1]; return m || null; } catch (e) { return null; } }
function actEligible() { if (!P || G.mode !== "play" || G.onFoot || G.inside || !carMesh || G.mission || G.race || ACT.on || CINE.on || G.map3d) return false; if (!actForce() && document.querySelector(".chestc, #lookCard:not(.cmp), #screen:not(.hidden)")) return false; /* jamais par-dessus une carte ouverte */ if (CREATOR && !G.crForce && !actForce()) return false; if ((typeof TX !== "undefined" && TX.on) || FIRE.on || REXE.on || CY.on || VOL.on || CT.on || QK.on || (MET.on && MET.st !== "fin")) return false; try { if (isPlane(G.ride && G.ride.kind)) return false; } catch (e) {} if (G.ride && /bateau|jetski|yacht|avion|airbus|chasse|liner/.test(G.ride.kind || "")) return false; const c = G.car; if (Math.max(Math.abs(c.x), Math.abs(c.z)) > HALF - 30) return false; if (!actForce() && (P.day || 1) < 2 && (P.deliveries || 0) < 2) return false; return true; }
function actBar(title, sub) { actBarOff(); const d = document.createElement("div"); d.id = "actBar"; d.style.cssText = "position:fixed;left:50%;top:31%;transform:translateX(-50%);z-index:39;width:min(74vw,300px);padding:8px 12px;border-radius:14px;background:rgba(14,10,24,.86);border:1px solid rgba(255,63,164,.6);color:#fff;font:600 12px Inter,sans-serif;text-align:center;pointer-events:none;box-shadow:0 0 18px rgba(255,63,164,.35)";
  d.innerHTML = `<div style="display:flex;justify-content:space-between;margin-bottom:5px;letter-spacing:.06em"><span id="actK">${title}</span><span id="actT"></span></div><div style="height:7px;border-radius:5px;background:rgba(255,255,255,.15);overflow:hidden"><i id="actF" style="display:block;height:100%;width:0;background:linear-gradient(90deg,#34e0ff,#ff3fa4)"></i></div><div id="actS" style="margin-top:5px;font-weight:500;opacity:.9">${sub || ""}</div>`; document.body.appendChild(d); ACT.el = d; }
function actBarOff() { const b = document.getElementById("actBar"); if (b) b.remove(); ACT.el = null; }
function actUI(f, t, sub, title) { const F = document.getElementById("actF"), T = document.getElementById("actT"), S = document.getElementById("actS"), K = document.getElementById("actK"); if (F && f != null) F.style.width = Math.round(clamp(f, 0, 1) * 100) + "%"; if (T && t != null) T.textContent = Math.max(0, Math.ceil(t)) + " s"; if (S && sub != null && S.textContent !== sub) S.textContent = sub; if (K && title && K.textContent !== title) K.textContent = title; }
function actFlash(txt) { try { ldCount(txt, false); setTimeout(() => { try { ldCount(null); } catch (e) {} }, 1300); } catch (e) {} }
function vanMesh() { const g = new THREE.Group(), L = (c, e) => new THREE.MeshPhongMaterial({ color: c, emissive: e || 0x000000, shininess: 60 });
  const body = new THREE.Mesh(new THREE.BoxGeometry(2.3, 2.1, 5.2), L(0x2a2d33)); body.position.set(0, 1.55, -0.45); g.add(body);
  const cab = new THREE.Mesh(new THREE.BoxGeometry(2.25, 1.55, 1.6), L(0x2f3238)); cab.position.set(0, 1.25, 2.75); g.add(cab);
  const ws = new THREE.Mesh(new THREE.BoxGeometry(2.0, 0.7, 0.05), L(0x10131a, 0x0b0f18)); ws.position.set(0, 1.62, 3.56); ws.rotation.x = -0.2; g.add(ws);
  [0.72, 2.25].forEach(y => { const st = new THREE.Mesh(new THREE.BoxGeometry(2.34, 0.12, 5.22), L(0xd4a93a, 0x3a2a08)); st.position.set(0, y, -0.45); g.add(st); });
  const wm = L(0x111111); [[-1.05, 2.4], [1.05, 2.4], [-1.05, -1.6], [1.05, -1.6]].forEach(([x, z]) => { const w = new THREE.Mesh(new THREE.CylinderGeometry(0.48, 0.48, 0.36, 14), wm); w.rotation.z = Math.PI / 2; w.position.set(x, 0.48, z); g.add(w); });
  const bl = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.22, 0.3), L(0xff8a00, 0xff6a00)); bl.position.set(0, 2.72, 1.2); g.add(bl); g.userData.blink = bl;
  [-0.75, 0.75].forEach(x => { const t = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.2, 0.05), L(0xff2020, 0xaa0000)); t.position.set(x, 0.95, -3.06); g.add(t); });
  g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; }
function actCar(model, col) { let m = null; try { m = makeCar({ id: "trafic", color: col || 0x111111 }, { model: MODELS[model] ? model : "car_sport", keepPaint: true }); } catch (e) {} if (!m) m = makeCar({ id: "trafic", color: col || 0x111111 }, {}); scene.add(m); ACT.objs.push(m); return m; }
function actNode(o, k) { const n = nearestNode(o.x, o.z); return [clamp(n[0] + (n[0] > NB / 2 ? -k : k), 0, NB), clamp(n[1] + (n[1] > NB / 2 ? -k : k), 0, NB)]; }
const chooseTo = (tx, tz) => a => nb(a.from).filter(p => !a.prev || p[0] !== a.prev[0] || p[1] !== a.prev[1]).sort((p, q) => Math.hypot(rc(p[0]) - tx, rc(p[1]) - tz) - Math.hypot(rc(q[0]) - tx, rc(q[1]) - tz))[0] || nb(a.from)[0];
function actGps(x, z) { ACT.gx = x; ACT.gz = z; G.gpsDest = { x, z }; G.gpsQuiet = false; destBeacon.position.set(x, 0, z); destBeacon.visible = true; }
function actStart(k) { if (!actEligible()) return false; k = k || actForce() || ["fourgon", "rouge", "crew"][ACT.rot % 3]; ACT.rot++; const c = G.car; ACT.on = true; ACT.k = k; ACT.st = 0; ACT.t = 0; ACT.objs = []; ACT.ags = []; ACT.near = 0; ACT.caught = 0; ACT.prevGps = G.gpsDest; ACT.prevQuiet = G.gpsQuiet; G.freeT = 0;
  try { sfx.ping(); } catch (e) {} stat("act-" + k + "-vu");
  if (k === "fourgon") { const mesh = vanMesh(); scene.add(mesh); ACT.objs.push(mesh); const a = agent(mesh, Math.min(30, carDef().max * 0.82), actNode(c, 2)); ACT.van = a; ACT.t = 75;
    actFlash("BRAQUAGE !"); actBar("LE FOURGON BLINDÉ", "Colle-le pour qu'il s'arrête."); help("<b>Braquage en direct.</b> Le fourgon de la banque file avec la paie de la ville. Colle-le !", 6); shakeAdd(0.5); }
  else if (k === "rouge") { const h = c.h || 0; let o = { x: clamp(c.x + Math.sin(h) * 190, -HALF + 40, HALF - 40), z: clamp(c.z + Math.cos(h) * 190, -HALF + 40, HALF - 40) }; let sp = null; try { const q = streetSpot(o); if (q && isFinite(q[0]) && isFinite(q[1])) sp = { x: q[0], z: q[1] }; } catch (e) {} if (!sp) sp = { x: rc(nearestNode(o.x, o.z)[0]) + ROAD / 2 + 3, z: rc(nearestNode(o.x, o.z)[1]) };
    const v = makeHuman({ shirt: 0x3a7bd5, pants: 0x222831, skin: 0xc48a5e, hair: 0x2a1a10 }); v.position.set(sp.x, 0.25, sp.z); v.rotation.x = -Math.PI / 2; scene.add(v); ACT.objs.push(v); ACT.vic = v; ACT.vx = sp.x; ACT.vz = sp.z;
    try { const b = lightBeam(60, 1.6, 2.6, 0xff1a35); b.position.set(sp.x, 0, sp.z); b.material.uniforms.k.value = 1; scene.add(b); ACT.objs.push(b); ACT.beam = b; } catch (e) {}
    ACT.t = 90; actGps(sp.x, sp.z); actFlash("CODE ROUGE"); actBar("CODE ROUGE", "Arrête-toi à côté du blessé."); help("<b>Code rouge.</b> Un blessé au bord de la route. L'hôpital t'attend. Chaque seconde compte.", 6); }
  else { const n0 = nearestNode(c.x, c.z); let best = null, bd = 0; for (let i = 0; i <= NB; i++) for (let j = 0; j <= NB; j++) { const d = Math.hypot(rc(i) - c.x, rc(j) - c.z); if (d > 420 && d < 620 && (!best || Math.abs(d - 500) < bd)) { best = [i, j]; bd = Math.abs(d - 500); } } if (!best) best = [n0[0] > NB / 2 ? 0 : NB, n0[1] > NB / 2 ? 0 : NB];
    const mesh = actCar("crewcar", 0x15151a); const a = agent(mesh, 0, n0, -3); a.x = c.x + Math.cos(c.h || 0) * 3.2; a.z = c.z - Math.sin(c.h || 0) * 3.2; a.h = c.h || 0; mesh.position.set(a.x, 0, a.z); mesh.rotation.y = a.h; ACT.riv = a; ACT.fx = rc(best[0]); ACT.fz = rc(best[1]); ACT.fin = best; ACT.t = 120; ACT.cd = 3.2; actGps(ACT.fx, ACT.fz);
    actBar("LE DÉFI DU CREW", "Premier à l'arrivée."); help("<b>Le crew te défie.</b> « T'as jamais gagné contre nous. » Premier au point d'arrivée.", 6); }
  return true; }
function actClean() { ACT.objs.forEach(o => { try { scene.remove(o); o.traverse(q => { if (q.geometry) q.geometry.dispose(); }); } catch (e) {} }); ACT.objs = []; ACT.ags = []; ACT.van = ACT.riv = ACT.vic = ACT.beam = null; actBarOff(); try { ldCount(null); } catch (e) {} destBeacon.visible = false; G.gpsDest = ACT.prevGps || null; G.gpsQuiet = !!ACT.prevQuiet && !ACT.prevGps; }
function actEnd(ok, why) { const k = ACT.k; ACT.on = false; ACT.cool = 50; actClean(); const j3 = (() => { try { return j1Prime() ? 3 : 1; } catch (e) { return 1; } })(), pay = n => { addCash(Math.round(n / j3)); try { cashFly(n); } catch (e) {} };
  if (ok) { try { sfx.win(); } catch (e) {} stat("act-" + k + "-reussi");
    if (k === "fourgon") { pay(2500); help("<b>Argent rendu à la banque.</b> Le crew repart les mains vides. +2 500 $", 6); try { feedPost("ville", "Le fourgon de la banque braqué en plein centre… et ramené au Dépôt par un livreur. Constancy City a un héros. 🚐💰", { toast: false }); } catch (e) {} }
    else if (k === "rouge") { const bonus = ACT.t >= 25 ? 500 : 0; pay(1500 + bonus); help(bonus ? "<b>Patient sauvé, en avance.</b> +2 000 $" : "<b>Patient sauvé.</b> +1 500 $", 6); try { feedPost("ville", "Un livreur a amené un blessé à l'hôpital plus vite que l'ambulance. 🚑", { toast: false }); } catch (e) {} }
    else { pay(2000); help("<b>Tu as battu le crew.</b> Ils te doivent le respect. +2 000 $", 6); try { feedPost("ville", "Le crew a perdu une course. Personne n'y croyait. 🏁", { toast: false }); } catch (e) {} } }
  else { try { sfx.fail(); } catch (e) {} stat("act-" + k + "-rate" + (why ? "-" + why : "")); pay(150); help(k === "fourgon" ? "<b>Le fourgon t'a échappé.</b> La prochaine fois, colle-le plus près. +150 $" : k === "rouge" ? "<b>Le SAMU a pris le relais.</b> Merci d'avoir essayé. +150 $" : "<b>Le crew a gagné cette fois.</b> Revanche bientôt. +150 $", 5); }
  try { saveNow(); } catch (e) {} }
function actAbort() { ACT.on = false; ACT.cool = 30; stat("act-" + ACT.k + "-coupe"); actClean(); }
function updateAct(dt) {
  if (!ACT.on) { if (ACT.cool > 0) ACT.cool -= dt; const f = actForce(); if (f && !ACT.forced && G.mode === "play" && P && !G.onFoot && carMesh) { ACT.forced = 1; G.crForce = true; try { actStart(f); } finally { G.crForce = false; } } return; }
  if (G.mission || G.race || G.mode !== "play" || G.inside) { actAbort(); return; }
  const me = G.onFoot ? G.me : G.car, spd = G.onFoot ? 0 : Math.abs(G.car.v || 0); ACT.t -= dt; const T = performance.now() / 1000;
  if (ACT.k === "fourgon") { const a = ACT.van; if (ACT.st === 0) { stepAgent(a, dt, chooseFlee); const d = Math.hypot(a.x - me.x, a.z - me.z); if (d < 14) ACT.near += dt; else ACT.near = Math.max(0, ACT.near - dt * 0.3); destBeacon.position.set(a.x, 0, a.z); destBeacon.visible = true; if ((ACT.gt = (ACT.gt || 0) + dt) > 0.5) { ACT.gt = 0; G.gpsDest = { x: a.x, z: a.z }; } if (a.mesh.userData.blink) a.mesh.userData.blink.visible = Math.sin(T * 9) > 0;
      actUI(ACT.near / 5, ACT.t, d < 14 ? "Reste collé…" : "À " + Math.round(d) + " m · colle-le !");
      if (ACT.near >= 5) { ACT.st = 1; ACT.t = 70; ACT.caught = 0; stat("act-fourgon-etape"); try { sfx.cash ? sfx.cash() : sfx.win(); } catch (e) {} shakeAdd(0.6); actFlash("LE CREW ARRIVE !");
        const dx = LM.depot.x, dz = LM.depot.z; actGps(dx, dz); for (let q = 0; q < 2; q++) { const m = actCar("crewcar", 0x111111), ag = agent(m, Math.min(33, carDef().max * 0.86), actNode(me, 3 + q)); ACT.ags.push(ag); }
        actBar("FUIS LE CREW", "Ramène l'argent au Dépôt."); help("<b>Tu as la paie.</b> Deux voitures du crew te prennent en chasse. Ramène l'argent au Dépôt !", 6); }
      else if (d > 300) actEnd(false, "loin"); else if (ACT.t <= 0) actEnd(false, "temps"); }
    else { let close = false; ACT.ags.forEach(ag => { stepAgent(ag, dt, chooseChase); const d = Math.hypot(ag.x - me.x, ag.z - me.z); if (d < 26 && d > 0.1) { const s = Math.min(1, dt * 1.8); ag.x += (me.x - ag.x) * s * 0.35; ag.z += (me.z - ag.z) * s * 0.35; ag.mesh.position.set(ag.x, 0, ag.z); } if (d < 7) close = true; }); if (close) { ACT.caught += dt; shakeAdd(0.15); } else ACT.caught = Math.max(0, ACT.caught - dt * 0.5);
      const dd = Math.hypot(LM.depot.x - me.x, LM.depot.z - me.z); actUI(1 - ACT.caught / 4, ACT.t, close ? "Ils te coincent ! Accélère !" : "Dépôt à " + Math.round(dd) + " m", ACT.caught > 0 ? "ILS TE COINCENT" : "FUIS LE CREW");
      if (dd < 16) actEnd(true); else if (ACT.caught >= 4) actEnd(false, "coince"); else if (ACT.t <= 0) actEnd(false, "temps"); } }
  else if (ACT.k === "rouge") { if (ACT.beam) ACT.beam.material.uniforms.k.value = 0.7 + 0.3 * Math.sin(T * 5);
    if (ACT.st === 0) { const d = Math.hypot(ACT.vx - me.x, ACT.vz - me.z); actUI(1 - ACT.t / 90, ACT.t, d < 9 ? "Arrête-toi…" : "Blessé à " + Math.round(d) + " m");
      if (d < 9 && spd < 4) { ACT.st = 1; stat("act-rouge-etape"); try { scene.remove(ACT.vic); scene.remove(ACT.beam); } catch (e) {} try { sfx.door(); } catch (e) {} const hx = GPS_DEST.hospital.x(), hz = GPS_DEST.hospital.z(); ACT.hx = hx; ACT.hz = hz; actGps(hx, hz); help("<b>Le blessé est à bord.</b> Fonce à l'hôpital !", 5); actFlash("À L'HÔPITAL !"); } }
    else { const d = Math.hypot(ACT.hx - me.x, ACT.hz - me.z); actUI(1 - ACT.t / 90, ACT.t, "Hôpital à " + Math.round(d) + " m", "PATIENT À BORD"); if (d < 18) actEnd(true); }
    if (ACT.on && ACT.t <= 0) actEnd(false, "temps"); }
  else { const a = ACT.riv; if (ACT.cd > 0) { const before = Math.ceil(ACT.cd); ACT.cd -= dt; const now = Math.ceil(ACT.cd); if (now !== before || !ACT.cdShown) { ACT.cdShown = 1; try { ldCount(now > 0 ? String(now) : "GO !", true); } catch (e) {} if (now <= 0) setTimeout(() => { try { ldCount(null); } catch (e) {} }, 700); } if (ACT.cd <= 0) { a.speed = a.base = Math.min(40, carDef().max * 0.93); stat("act-crew-depart"); } actUI(0, ACT.t, "Prêt…"); return; }
    if (!a.speed) a.speed = a.base = Math.min(40, carDef().max * 0.93); const rx = ACT.fx, rz = ACT.fz, choose = chooseTo(rx, rz); stepAgent(a, dt, choose); const dr = Math.hypot(rx - a.x, rz - a.z), dm = Math.hypot(rx - me.x, rz - me.z);
    actUI(1 - dm / Math.max(dm, dr, 1) * 0.999, ACT.t, dm <= dr ? "Tu mènes · arrivée à " + Math.round(dm) + " m" : "Le crew mène · arrivée à " + Math.round(dm) + " m");
    if (dm < 16) actEnd(true); else if (dr < 9) actEnd(false, "battu"); else if (ACT.t <= 0) actEnd(false, "temps"); }
}
'''
rep('const TX = { on: false, a: null, t: 0, near: 0, el: null };', ACT + 'const TX = { on: false, a: null, t: 0, near: 0, el: null };')
# boucle
rep('try { updateTaxiChase(dt); } catch (e) {}', 'try { updateTaxiChase(dt); } catch (e) {} try { updateAct(dt); } catch (e) { console.warn("action", e); }')
# exclusions
rep('function txEligible() { return P && (!CREATOR || G.crForce) && G.mode === "play" && !G.mission && !G.race && !TX.on &&', 'function txEligible() { return P && (!CREATOR || G.crForce) && G.mode === "play" && !G.mission && !G.race && !TX.on && !actOn() &&')
rep('&& !G.race && !FIRE.on && !REXE.on && !CY.on && !VOL.on && !TX.on && !CINE.on && carMesh', '&& !G.race && !FIRE.on && !REXE.on && !CY.on && !VOL.on && !TX.on && !actOn() && !CINE.on && carMesh')
rep('(typeof TX !== "undefined" && TX.on) || (FIRE.on && FIRE.st !== "done")', '(typeof TX !== "undefined" && TX.on) || actOn() || (FIRE.on && FIRE.st !== "done")')
rep('if (G.mode === "play" && !G.mission && !G.race && !G.inside && !(typeof TX !== "undefined" && TX.on) && !CINE.on) { G.freeT', 'if (G.mode === "play" && !G.mission && !G.race && !G.inside && !(typeof TX !== "undefined" && TX.on) && !actOn() && !CINE.on) { G.freeT')
# déclencheurs : 45 s sans rien faire (avant les événements du jour), et après une livraison si le taxi ne part pas
rep('function freeOffer() { if (MET.on && MET.st !== "fin") return null;', 'function freeOffer() { if (MET.on && MET.st !== "fin") return null; try { if (actEligible() && ACT.cool <= 0 && Math.random() < 0.7) { actStart(); if (ACT.on) return "action-" + ACT.k; } } catch (e) {} /* V310.268 */')
rep('if (ok && M.type === "livraison") setTimeout(() => { try { txArm(); } catch (e) {} }, 400);', 'if (ok && M.type === "livraison") setTimeout(() => { try { txArm(); } catch (e) {} setTimeout(() => { try { if (!TX.on && actEligible() && ACT.cool <= 0 && Math.random() < 0.45) actStart(); } catch (e) {} }, 4200); }, 400); /* V310.268 : parfois une mission d\'action après la paie */')
open(dst, "w", encoding="utf-8").write(s); print("ok")
