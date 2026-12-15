# V310.270 · 5e mission d'action : ESCADRILLE · dès qu'un avion décolle (location à l'aéroport, achat, chasse) : 8 anneaux de lumière en l'air, l'un après l'autre · chrono 70 s + 9 s par anneau · +250 $ par anneau, +500 $ si les 8 (2 500 $ max) · boom à chaque anneau · une fois par vol, 6 min de pause · stats act-escadrille-*
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a); assert c == n, (c, a[:90]); s = s.replace(a, b)
rep('/[?&]mission=(fourgon|rouge|crew|cascade)/', '/[?&]mission=(fourgon|rouge|crew|cascade|escadrille)/')
rep('function actNearStunt() {', '''function actFlying() { try { return !G.onFoot && G.ride && isPlane(G.ride.kind) && G.car.alt != null && G.car.alt > planeGround(G.car.x, G.car.z) + 12; } catch (e) { return false; } }
function escEligible() { return !!(P && G.mode === "play" && !G.mission && !G.race && !ACT.on && !CINE.on && !G.map3d && actFlying() && !(typeof TX !== "undefined" && TX.on) && (!CREATOR || actForce()) && (actForce() || !document.querySelector(".chestc, #lookCard:not(.cmp), #screen:not(.hidden)"))); }
function actNearStunt() {''')
rep('function actStart(k) { if (!actEligible()) return false;', 'function actStart(k) { if (k === "escadrille" ? !escEligible() : !actEligible()) return false;')
rep('  else if (k === "cascade") { ACT.t = 60;', '''  else if (k === "escadrille") { const h = c.h || 0; let x = c.x, z = c.z, a = h, y0 = c.alt; ACT.rings = []; for (let i = 0; i < 8; i++) { a += (i % 2 ? -1 : 1) * (0.25 + Math.random() * 0.2); x += Math.sin(a) * 210; z += Math.cos(a) * 210; const gy = planeGround(x, z), y = Math.max(gy + 45, Math.min(gy + 160, y0 + Math.sin(i * 1.3) * 25)); const m = new THREE.Mesh(new THREE.TorusGeometry(13, 1.1, 10, 44), new THREE.MeshBasicMaterial({ color: 0xff2d95, transparent: true, opacity: 0.9, blending: THREE.AdditiveBlending, depthWrite: false })); m.position.set(x, y, z); m.rotation.y = a; m.frustumCulled = false; scene.add(m); ACT.objs.push(m); const g2 = new THREE.Mesh(new THREE.TorusGeometry(15, 2.6, 8, 44), new THREE.MeshBasicMaterial({ color: 0xff2d95, transparent: true, opacity: 0.22, blending: THREE.AdditiveBlending, depthWrite: false })); m.add(g2); ACT.rings.push({ m, x, y, z, a, ok: false }); }
    ACT.ri = 0; ACT.got = 0; ACT.t = 70; actFlash("ESCADRILLE"); actBar("ESCADRILLE", "Passe dans les anneaux."); help("<b>Escadrille.</b> 8 anneaux de lumière t'attendent dans le ciel. Passe dedans avant la fin du chrono.", 6); }
  else if (k === "cascade") { ACT.t = 60;''')
rep('    else if (k === "cascade") { const p = Math.round(ACT.pts || 0),', '''    else if (k === "escadrille") { const n = ACT.got || 0, all = n >= 8; stat("act-escadrille-" + n); pay(n * 250 + (all ? 500 : 0)); help(all ? "<b>8 anneaux sur 8.</b> Pilote d'élite. +2 500 $" : "<b>" + n + " anneaux sur 8.</b> Bien joué, pilote. +" + (n * 250) + " $", 6); }
    else if (k === "cascade") { const p = Math.round(ACT.pts || 0),''')
rep('k === "cascade" ? "<b>Pas de médaille cette fois.</b> Prends les tremplins à fond. +150 $" :', 'k === "cascade" ? "<b>Pas de médaille cette fois.</b> Prends les tremplins à fond. +150 $" : k === "escadrille" ? "<b>Aucun anneau cette fois.</b> Vise le centre du prochain. +150 $" :')
rep('  else if (ACT.k === "cascade") { const c = G.car;', '''  else if (ACT.k === "escadrille") { const c = G.car, R = ACT.rings; if (G.onFoot || !G.ride || !isPlane(G.ride.kind)) { if (ACT.got > 0) actEnd(true); else actEnd(false, "pose"); return; }
    R.forEach((r, i) => { r.m.visible = !r.ok; const cur = i === ACT.ri; r.m.material.color.setHex(cur ? 0x34e0ff : 0xff2d95); r.m.material.opacity = cur ? 0.6 + 0.35 * Math.sin(T * 6) : 0.5; r.m.scale.setScalar(cur ? 1 + 0.05 * Math.sin(T * 6) : 1); });
    const r = R[ACT.ri]; if (r) { const dx = c.x - r.x, dz = c.z - r.z, dy = (c.alt || 0) - r.y, d3 = Math.hypot(dx, dy, dz); destBeacon.visible = false; if ((ACT.gt = (ACT.gt || 0) + dt) > 0.5) { ACT.gt = 0; G.gpsDest = { x: r.x, z: r.z }; }
      const along = dx * Math.sin(r.a) + dz * Math.cos(r.a); if (d3 < 15) { r.ok = true; ACT.got++; ACT.ri++; ACT.t += 9; try { boomSnd ? boomSnd() : sfx.ping(); } catch (e) { try { sfx.ping(); } catch (e2) {} } shakeAdd(0.35); actFlash(ACT.got + " / 8"); stat("act-escadrille-anneau-" + ACT.got); }
      else if (along > 30 && Math.hypot(dx, dz) < 200) { ACT.ri++; } /* raté : on passe au suivant */
      actUI(ACT.got / 8, ACT.t, "Anneau " + Math.min(8, ACT.ri + 1) + " sur 8 · à " + Math.round(Math.hypot(dx, dz)) + " m", "ESCADRILLE · " + ACT.got + " / 8"); }
    if (ACT.ri >= 8 || ACT.t <= 0) { if (ACT.got > 0) actEnd(true); else actEnd(false, "zero"); } }
  else if (ACT.k === "cascade") { const c = G.car;''')
# déclencheur : en vol
rep('if (!ACT.on) { if (ACT.cool > 0) ACT.cool -= dt; else if (', 'if (!ACT.on) { if (ACT.cool <= 0 && P && actFlying() && !(P.escD && Date.now() - P.escD < 6 * 60000)) { try { if (actStart("escadrille")) P.escD = Date.now(); } catch (e) {} } if (ACT.cool > 0) ACT.cool -= dt; else if (')
open(dst, "w", encoding="utf-8").write(s); print("ok")
