# V310.305 : lot B Noël (3e partie) · B3 missions de Noël : le renne échappé sur l'autoroute (à ramener au sapin avant minuit) et le voleur de cadeaux en scooter (poursuite)
import sys, json, os
p = sys.argv[1]; s = open(p, encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:80])
    s = s.replace(a, b)

HELP = r'''
/* V310.305 (Thomas, idées de Noël n° 15 et 17) : missions de Noël · « renne » (renne échappé sur l'autoroute, ramené au sapin avant minuit) · « hotte » (voleur de cadeaux en scooter) · une action sur trois en décembre, ?mission=renne|hotte pour les tester */
function actXmas() { try { const d = xmasDay(); if (!(d >= 1 && d <= 31) || ACT.rot % 3 !== 1) return null; ACT.xr = (ACT.xr || 0) + 1; return ACT.xr % 2 ? "renne" : "hotte"; } catch (e) { return null; } }
function giftBox(c1, c2, sz) { const g = new THREE.Group(), m1 = new THREE.MeshLambertMaterial({ color: c1, emissive: c1, emissiveIntensity: 0.22 }), m2 = new THREE.MeshLambertMaterial({ color: c2, emissive: c2, emissiveIntensity: 0.3 }); m1.userData.noSnow = m2.userData.noSnow = true;
  g.add(new THREE.Mesh(new THREE.BoxGeometry(1, 0.84, 1), m1)); g.add(new THREE.Mesh(new THREE.BoxGeometry(1.04, 0.88, 0.2), m2)); g.add(new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.88, 1.04), m2));
  const bw = new THREE.TorusGeometry(0.18, 0.06, 8, 14); [0.8, -0.8].forEach(r => { const b = new THREE.Mesh(bw, m2); b.position.y = 0.52; b.rotation.y = r; g.add(b); }); g.scale.setScalar(sz); return g; }
function renneMesh() { const g = new THREE.Group(), L = c => new THREE.MeshLambertMaterial({ color: c }), fur = L(0x7a5234), dk = L(0x4a3020), cr = L(0xe9dcc4), hn = L(0xd8c49c), blk = L(0x141416);
  const S = (r, m, x, y, z, sx, sy, sz, par) => { const o = new THREE.Mesh(new THREE.SphereGeometry(r, 18, 12), m); o.position.set(x, y, z); o.scale.set(sx, sy, sz); (par || g).add(o); return o; };
  S(0.5, fur, 0, 1.12, 0, 0.8, 0.74, 1.45); S(0.37, cr, 0, 0.99, 0.38, 0.84, 0.72, 0.9); S(0.35, fur, 0, 1.16, -0.52, 0.94, 0.88, 0.82);
  const nk = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.25, 0.82, 14), fur); nk.position.set(0, 1.54, 0.62); nk.rotation.x = 0.62; g.add(nk); S(0.2, cr, 0, 1.4, 0.7, 0.85, 1.05, 0.9);
  const hd = new THREE.Group(); hd.position.set(0, 1.91, 0.88); g.add(hd); S(0.19, fur, 0, 0, 0, 0.85, 0.82, 1.15, hd); S(0.12, dk, 0, -0.05, 0.2, 0.85, 0.75, 1.25, hd);
  const ns = new THREE.Mesh(new THREE.SphereGeometry(0.065, 14, 10), new THREE.MeshBasicMaterial({ color: 0xff2a2a })); ns.position.set(0, -0.03, 0.35); hd.add(ns);
  try { const gl = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTexture(), color: 0xff3030, transparent: true, opacity: 0.9, depthWrite: false, blending: THREE.AdditiveBlending })); gl.scale.set(0.75, 0.75, 1); gl.position.copy(ns.position); hd.add(gl); g.userData.glow = gl; } catch (e) {}
  [-1, 1].forEach(sd => { S(0.03, blk, sd * 0.11, 0.06, 0.1, 1, 1, 1, hd); const ear = new THREE.Mesh(new THREE.ConeGeometry(0.05, 0.19, 10), fur); ear.position.set(sd * 0.17, 0.09, -0.06); ear.rotation.z = -sd * 1.15; hd.add(ear);
    const V = (x, y, z) => new THREE.Vector3(sd * x, y, z), tube = (pts, r) => hd.add(new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 16, r, 6, false), hn));
    tube([V(0.07, 0.13, -0.04), V(0.2, 0.32, -0.12), V(0.3, 0.55, -0.1), V(0.34, 0.78, 0.02)], 0.028); tube([V(0.2, 0.32, -0.12), V(0.17, 0.45, 0.06), V(0.18, 0.55, 0.15)], 0.018);
    tube([V(0.29, 0.52, -0.1), V(0.42, 0.62, -0.02), V(0.47, 0.72, 0.06)], 0.016); tube([V(0.32, 0.7, -0.03), V(0.26, 0.85, 0.08)], 0.014); });
  const legs = []; [[0.2, 0.48], [-0.2, 0.48], [0.2, -0.5], [-0.2, -0.5]].forEach(([x, z]) => { const hip = new THREE.Group(); hip.position.set(x, 1.0, z); g.add(hip); const up = new THREE.Mesh(new THREE.CylinderGeometry(0.125, 0.08, 0.6, 12), fur); up.position.y = -0.22; hip.add(up);
    const kn = new THREE.Group(); kn.position.y = -0.5; hip.add(kn); const lo = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.055, 0.46, 10), fur); lo.position.y = -0.23; kn.add(lo); const hf = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.085, 0.08, 10), blk); hf.position.y = -0.47; kn.add(hf); legs.push({ hip, kn, fr: z > 0 }); });
  S(0.1, cr, 0, 1.32, -0.84, 1, 0.8, 1); const har = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.045, 8, 28), L(0xc8102e)); har.position.set(0, 1.12, 0.3); har.scale.set(0.98, 0.9, 1); g.add(har);
  const bell = new THREE.Mesh(new THREE.SphereGeometry(0.075, 12, 10), new THREE.MeshPhongMaterial({ color: 0xffd24a, emissive: 0x5a4000, shininess: 120 })); bell.position.set(0, 0.74, 0.38); g.add(bell);
  g.userData.legs = legs; g.userData.ph = 0; g.traverse(o => { if (o.isMesh) o.castShadow = true; }); return g; }
function renneAnim(m, v, dt) { const u = m.userData; if (!u.legs) return 0; const k = clamp(v / 7, 0, 1); u.ph += dt * (2.5 + Math.min(v, 22) * 0.5);
  u.legs.forEach((L, i) => { const p = u.ph + (L.fr ? 0 : Math.PI * 0.6) + (i % 2) * 0.4; L.hip.rotation.x = Math.sin(p) * 0.7 * k; L.kn.rotation.x = (L.fr ? 1 : -1) * Math.max(0, Math.sin(p - 1.1)) * 0.95 * k; }); return Math.abs(Math.sin(u.ph)) * 0.14 * k; }
function deckPt(D, s) { const S = D.S, n = S.length; s = clamp(s, 0, S[n - 1][3]); let lo = 0, hi = n - 1; while (hi - lo > 1) { const m = (lo + hi) >> 1; if (S[m][3] < s) lo = m; else hi = m; } const a = S[lo], b = S[hi], f = (s - a[3]) / Math.max(1e-6, b[3] - a[3]); return [a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f, a[2] + (b[2] - a[2]) * f, Math.atan2(b[0] - a[0], b[1] - a[1])]; }
function actCar(model, col) {'''
rep('function actCar(model, col) {', HELP.lstrip('\n'))

rep('(fourgon|rouge|crew|cascade|escadrille|traineau|panne|paparazzi)', '(fourgon|rouge|crew|cascade|escadrille|traineau|panne|paparazzi|renne|hotte)')
rep('["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5]', '(actXmas() || ["fourgon", "rouge", "crew", "panne", "paparazzi"][ACT.rot % 5])')

START = r'''else if (k === "renne") { const m = renneMesh(); scene.add(m); ACT.objs.push(m); const R = ACT.rd = { m, mode: "city", s: 0, dir: 1, trail: [], ft: 0 }; let best = null, bd = 900;
    try { (DK.decks || []).forEach(D => { const n = D.S.length; if (D.S[n - 1][3] < 500) return; D.S.forEach(q => { const d = Math.hypot(q[0] - c.x, q[1] - c.z); if (q[2] > 6 && d < bd) { bd = d; best = [D, q[3]]; } }); }); } catch (e) { best = null; }
    if (best) { R.mode = "deck"; R.D = best[0]; const Lt = R.D.S[R.D.S.length - 1][3]; R.dir = best[1] < Lt / 2 ? 1 : -1; R.s = clamp(best[1] + R.dir * 120, 60, Lt - 60); } else { R.ag = agent(m, 13, actNode(c, 2)); }
    ACT.t = 150; ACT.near = 0; try { sfx.ping(); } catch (e) {} actFlash("RENNE ÉCHAPPÉ !"); actBar("LE RENNE ÉCHAPPÉ", R.mode === "deck" ? "Rattrape-le sur l'autoroute." : "Rattrape-le."); help(R.mode === "deck" ? "<b>Renne échappé sur l'autoroute.</b> Rattrape-le et ramène-le au sapin avant minuit !" : "<b>Renne échappé en ville.</b> Rattrape-le et ramène-le au sapin avant minuit !", 6); shakeAdd(0.3); }
  else if (k === "hotte") { const g = new THREE.Group(); let bk = null; try { if (MODELS.moto) bk = modelInstance("moto"); } catch (e) { bk = null; } if (!bk) bk = makeRide("scooter"); g.add(bk);
    try { if (HQ.clips && HQ.clips.m) { const h = makeHuman({ shirt: 0x2f7a3a, pants: 0x1b1b20, skin: pick(SKINS), hair: pick(HAIRS), lite: true, sleeve: 0.97, hat: 3, hatC: 0x17171c }); h.position.set(0, ACT.hk.y, ACT.hk.z); h.userData.manual = true; g.add(h); setClip(h, "Driving_Loop", 1); } } catch (e) {}
    const sack = new THREE.Mesh(new THREE.SphereGeometry(0.3, 18, 14), new THREE.MeshLambertMaterial({ color: 0xb3122a })); sack.scale.set(1, 1.2, 0.85); sack.position.set(0, ACT.hk.sy, ACT.hk.sz); g.add(sack); const tie = new THREE.Mesh(new THREE.TorusGeometry(0.12, 0.035, 8, 16), new THREE.MeshLambertMaterial({ color: 0xf6c945 })); tie.rotation.x = Math.PI / 2; tie.position.set(0, ACT.hk.sy + 0.34, ACT.hk.sz); g.add(tie);
    [[0.1, 0.42, -0.02, 0xf6c945, 0xd7263d]].forEach(([x, y, z, c1, c2]) => { const b = giftBox(c1, c2, 0.17); b.position.set(x, ACT.hk.sy + y, ACT.hk.sz + z); b.rotation.set(0.3, 0.5, 0.2); g.add(b); });
    g.traverse(o => { if (o.isMesh) o.frustumCulled = false; }); scene.add(g); ACT.objs.push(g); ACT.van = agent(g, Math.min(27, carDef().max * 0.8), actNode(c, 2)); ACT.t = 80; ACT.near = 0; ACT.drops = []; ACT.dropT = 5; ACT.got = 0;
    try { sfx.ping(); } catch (e) {} actFlash("VOLEUR DE CADEAUX !"); actBar("LE VOLEUR DE CADEAUX", "Colle-le pour qu'il s'arrête."); help("<b>Un voleur a pillé le pied du sapin.</b> Il file en scooter avec la hotte : colle-le et ramasse les cadeaux qu'il perd !", 6); shakeAdd(0.4); }
  else if (k === "escadrille") { const h = c.h || 0;'''
rep('else if (k === "escadrille") { const h = c.h || 0;', START)

UPD = r'''else if (ACT.k === "renne") { const R = ACT.rd, m = R.m, cy = carMesh ? carMesh.position.y : 0; if (m.userData.glow) m.userData.glow.material.opacity = 0.6 + 0.4 * Math.sin(T * 6);
    if (ACT.st === 0) { let x, y, z, h, v;
      if (R.mode === "deck") { const S = R.D.S, Lt = S[S.length - 1][3], P0 = deckPt(R.D, R.s), d3 = Math.hypot(P0[0] - me.x, P0[1] - me.z, P0[2] - cy); v = d3 < 70 ? 15 : 4;
        if ((R.ft -= dt) <= 0 && d3 < 70) { R.ft = 1; const Pa = deckPt(R.D, R.s + R.dir * 6); if (Math.hypot(Pa[0] - me.x, Pa[1] - me.z) < Math.hypot(P0[0] - me.x, P0[1] - me.z)) R.dir *= -1; }
        R.s += R.dir * v * dt; if (R.s > Lt - 40 || R.s < 40) { R.dir *= -1; R.s = clamp(R.s, 40, Lt - 40); } const P1 = deckPt(R.D, R.s), w = Math.sin(T * 0.6) * 2.2; h = P1[3] + (R.dir < 0 ? Math.PI : 0); x = P1[0] + Math.cos(P1[3]) * w; z = P1[1] - Math.sin(P1[3]) * w; y = P1[2] + 0.12; }
      else { stepAgent(R.ag, dt, chooseFlee); x = R.ag.x; z = R.ag.z; h = R.ag.h; y = Math.max(0, GH(x, z)); v = R.ag.vEff || 13; }
      const bob = renneAnim(m, v, dt); m.position.set(x, y + bob, z); m.rotation.y = h; const d = Math.hypot(x - me.x, z - me.z), close = d < 9 && Math.abs(y - cy) < 3; if (close) ACT.near += dt; else ACT.near = Math.max(0, ACT.near - dt * 0.4);
      let sub = close ? "Reste à côté…" : "À " + Math.round(d) + " m · rattrape-le !"; const up = R.mode === "deck" && Math.abs(y - cy) > 3 && !DK.onDeck;
      if ((ACT.gt = (ACT.gt || 0) + dt) > 0.5) { ACT.gt = 0; if (up) { const S = R.D.S, a = S[0], b = S[S.length - 1], e = Math.hypot(a[0] - me.x, a[1] - me.z) < Math.hypot(b[0] - me.x, b[1] - me.z) ? a : b; G.gpsDest = { x: e[0], z: e[1] }; } else G.gpsDest = { x, z }; }
      if (up) sub = "Monte sur l'autoroute par la bretelle"; destBeacon.position.set(x, 0, z); destBeacon.visible = true; actUI(ACT.near / 3, ACT.t, sub);
      if (ACT.near >= 3) { ACT.st = 1; stat("act-renne-etape"); R.trail = []; actGps(XM.X, XM.Z); actFlash("IL TE SUIT !"); help("<b>Le renne s'est calmé.</b> Il te suit : ramène-le au sapin avant minuit !", 5); try { sfx.cash ? sfx.cash() : sfx.ping(); } catch (e) {} }
      else if (ACT.t <= 0) actEnd(false, "minuit"); else if (d > 1500) actEnd(false, "loin"); }
    else { R.trail.push([me.x, cy, me.z]); if (R.trail.length > 900) R.trail.shift(); let acc = 0, tg = R.trail[0]; for (let i = R.trail.length - 1; i > 0; i--) { const A = R.trail[i], B = R.trail[i - 1]; acc += Math.hypot(A[0] - B[0], A[2] - B[2]); if (acc >= 8) { tg = B; break; } }
      const px = m.position.x, pz = m.position.z, s2 = 1 - Math.exp(-dt * 5), nx = px + (tg[0] - px) * s2, nz = pz + (tg[2] - pz) * s2, mv = Math.hypot(nx - px, nz - pz), v = dt > 0 ? mv / dt : 0; if (mv > 0.02) { let dh = Math.atan2(nx - px, nz - pz) - m.rotation.y; while (dh > Math.PI) dh -= Math.PI * 2; while (dh < -Math.PI) dh += Math.PI * 2; m.rotation.y += dh * Math.min(1, dt * 8); }
      const gy = Math.max(Math.max(0, GH(nx, nz)), tg[1] > 2 ? tg[1] + 0.12 : 0), bob = renneAnim(m, v, dt); m.position.set(nx, gy + bob, nz);
      const dd = Math.hypot(XM.X - me.x, XM.Z - me.z); R.d0 = R.d0 || dd + 1; actUI(1 - dd / R.d0, ACT.t, "Sapin à " + Math.round(dd) + " m", "LE RENNE TE SUIT");
      if (dd < 18) actEnd(true); else if (ACT.t <= 0) actEnd(false, "minuit"); } }
  else if (ACT.k === "hotte") { const a = ACT.van; stepAgent(a, dt, chooseFlee); a.mesh.position.y = Math.max(0, GH(a.x, a.z)); a.mesh.rotation.z = clamp(-(a.dh || 0) * 0.9, -0.4, 0.4); const d = Math.hypot(a.x - me.x, a.z - me.z); if (d < 12) ACT.near += dt; else ACT.near = Math.max(0, ACT.near - dt * 0.3);
    destBeacon.position.set(a.x, 0, a.z); destBeacon.visible = true; if ((ACT.gt = (ACT.gt || 0) + dt) > 0.5) { ACT.gt = 0; G.gpsDest = { x: a.x, z: a.z }; }
    if ((ACT.dropT -= dt) <= 0 && ACT.drops.length < 4) { ACT.dropT = 7; const cl = [[0xd7263d, 0xf6c945], [0x1f8a4c, 0xf4f2ee], [0x2f6bff, 0xf6c945], [0xff3fa4, 0xffffff]][ACT.drops.length], b = giftBox(cl[0], cl[1], 0.85), x = a.x - Math.sin(a.h || 0) * 2.2, z = a.z - Math.cos(a.h || 0) * 2.2, gy = Math.max(0, GH(x, z)); b.position.set(x, gy + 1.5, z); scene.add(b); ACT.objs.push(b); ACT.drops.push({ b, x, z, y: gy + 1.5, gy: gy + 0.36, vy: 1.5, got: false }); }
    ACT.drops.forEach(q => { if (q.got) return; if (q.y > q.gy) { q.vy -= 12 * dt; q.y = Math.max(q.gy, q.y + q.vy * dt); } q.b.position.y = q.y; q.b.rotation.y += dt * 1.6; if (Math.hypot(q.x - me.x, q.z - me.z) < 4.2) { q.got = true; q.b.visible = false; ACT.got++; try { sfx.coin ? sfx.coin() : sfx.ping(); } catch (e) {} try { cashFly(200); } catch (e) {} stat("act-hotte-cadeau-" + ACT.got); } });
    actUI(ACT.near / 4, ACT.t, d < 12 ? "Reste collé…" : "À " + Math.round(d) + " m · colle-le !");
    if (ACT.near >= 4) actEnd(true); else if (d > 320) actEnd(false, "loin"); else if (ACT.t <= 0) actEnd(false, "temps"); }
  else if (ACT.k === "traineau") {'''
rep('else if (ACT.k === "traineau") {', UPD)

END = r'''else if (k === "renne") { pay(2600); help("<b>Renne rentré au sapin avant minuit.</b> Le Père Noël peut partir en tournée. +2 600 $", 6); try { feedPost("ville", "Un renne en liberté sur l'autoroute… ramené au sapin par un livreur juste avant minuit. 🦌🎄", { toast: false }); } catch (e) {} }
    else if (k === "hotte") { const n = ACT.got || 0; pay(2200 + n * 200); help("<b>Hotte récupérée.</b> Les cadeaux retournent sous le sapin. +" + fmtSp(2200 + n * 200) + " $", 6); try { feedPost("ville", "Un voleur de cadeaux en scooter arrêté en pleine ville par un livreur. Noël est sauvé. 🎁🛵", { toast: false }); } catch (e) {} }
    else if (k === "traineau") { const n = ACT.got || 0'''
rep('else if (k === "traineau") { const n = ACT.got || 0', END)
rep('k === "panne" ? "<b>La dépanneuse est arrivée avant toi.</b> Arrête-toi plus vite la prochaine fois. +150 $" : ',
    'k === "panne" ? "<b>La dépanneuse est arrivée avant toi.</b> Arrête-toi plus vite la prochaine fois. +150 $" : k === "renne" ? "<b>Minuit a sonné.</b> Les lutins ont rattrapé le renne. +150 $" : k === "hotte" ? "<b>Le voleur t\'a semé.</b> Les cadeaux sont perdus pour ce soir. +150 $" : ')
# réglage du voleur sur la moto (assise, hotte dans le dos)
rep('const XM = { built: false,', 'ACT.hk = { y: 0.4, z: -0.12, sy: 1.25, sz: -0.5 }; /* V310.305 : voleur et hotte sur la moto */\nconst XM = { built: false,')
open(p, "w", encoding="utf-8").write(s)

# traductions (en : clés françaises · de/es/pt/ru : clés anglaises)
T = [
 ("RENNE ÉCHAPPÉ !", "RUNAWAY REINDEER!", "ENTLAUFENES RENTIER!", "¡RENO FUGADO!", "RENA FUGITIVA!", "СБЕЖАВШИЙ ОЛЕНЬ!"),
 ("LE RENNE ÉCHAPPÉ", "THE RUNAWAY REINDEER", "DAS ENTLAUFENE RENTIER", "EL RENO FUGADO", "A RENA FUGITIVA", "СБЕЖАВШИЙ ОЛЕНЬ"),
 ("Rattrape-le sur l'autoroute.", "Catch it on the freeway.", "Hol es auf der Autobahn ein.", "Atrápalo en la autopista.", "Apanha-a na autoestrada.", "Догони его на шоссе."),
 ("Rattrape-le.", "Catch it.", "Hol es ein.", "Atrápalo.", "Apanha-a.", "Догони его."),
 ("Renne échappé sur l'autoroute.", "A reindeer is loose on the freeway.", "Ein Rentier läuft frei auf der Autobahn herum.", "Un reno anda suelto por la autopista.", "Uma rena anda à solta na autoestrada.", "Олень сбежал на шоссе."),
 ("Renne échappé en ville.", "A reindeer is loose in the city.", "Ein Rentier läuft frei in der Stadt herum.", "Un reno anda suelto por la ciudad.", "Uma rena anda à solta pela cidade.", "Олень сбежал в город."),
 ("Rattrape-le et ramène-le au sapin avant minuit !", "Catch it and bring it back to the Christmas tree before midnight!", "Fang es und bring es vor Mitternacht zum Weihnachtsbaum zurück!", "¡Atrápalo y llévalo al árbol de Navidad antes de medianoche!", "Apanha-a e leva-a até à árvore de Natal antes da meia-noite!", "Догони его и верни к ёлке до полуночи!"),
 ("Renne échappé sur l'autoroute. Rattrape-le et ramène-le au sapin avant minuit !", "A reindeer is loose on the freeway. Catch it and bring it back to the Christmas tree before midnight!", "Ein Rentier läuft frei auf der Autobahn herum. Fang es und bring es vor Mitternacht zum Weihnachtsbaum zurück!", "Un reno anda suelto por la autopista. ¡Atrápalo y llévalo al árbol de Navidad antes de medianoche!", "Uma rena anda à solta na autoestrada. Apanha-a e leva-a até à árvore de Natal antes da meia-noite!", "Олень сбежал на шоссе. Догони его и верни к ёлке до полуночи!"),
 ("Renne échappé en ville. Rattrape-le et ramène-le au sapin avant minuit !", "A reindeer is loose in the city. Catch it and bring it back to the Christmas tree before midnight!", "Ein Rentier läuft frei in der Stadt herum. Fang es und bring es vor Mitternacht zum Weihnachtsbaum zurück!", "Un reno anda suelto por la ciudad. ¡Atrápalo y llévalo al árbol de Navidad antes de medianoche!", "Uma rena anda à solta pela cidade. Apanha-a e leva-a até à árvore de Natal antes da meia-noite!", "Олень сбежал в город. Догони его и верни к ёлке до полуночи!"),
 ("Reste à côté…", "Stay next to it…", "Bleib dran…", "Quédate a su lado…", "Fica ao lado dela…", "Держись рядом…"),
 ("À # m · rattrape-le !", "# m away · catch it!", "# m entfernt · hol es ein!", "A # m · ¡atrápalo!", "A # m · apanha-a!", "# м · догоняй!"),
 ("Monte sur l'autoroute par la bretelle", "Take the ramp up onto the freeway", "Fahr über die Auffahrt auf die Autobahn", "Sube a la autopista por la rampa", "Sobe para a autoestrada pela rampa", "Заезжай на шоссе по съезду"),
 ("IL TE SUIT !", "IT'S FOLLOWING YOU!", "ES FOLGT DIR!", "¡TE SIGUE!", "ESTÁ A SEGUIR-TE!", "ОН ИДЁТ ЗА ТОБОЙ!"),
 ("LE RENNE TE SUIT", "THE REINDEER IS FOLLOWING YOU", "DAS RENTIER FOLGT DIR", "EL RENO TE SIGUE", "A RENA ESTÁ A SEGUIR-TE", "ОЛЕНЬ ИДЁТ ЗА ТОБОЙ"),
 ("Le renne s'est calmé.", "The reindeer has calmed down.", "Das Rentier hat sich beruhigt.", "El reno se ha calmado.", "A rena acalmou-se.", "Олень успокоился."),
 ("Il te suit : ramène-le au sapin avant minuit !", "It's following you: bring it back to the Christmas tree before midnight!", "Es folgt dir: Bring es vor Mitternacht zum Weihnachtsbaum zurück!", "Te sigue: ¡llévalo al árbol de Navidad antes de medianoche!", "Está a seguir-te: leva-a até à árvore de Natal antes da meia-noite!", "Он идёт за тобой: верни его к ёлке до полуночи!"),
 ("Sapin à # m", "Christmas tree # m away", "Weihnachtsbaum in # m", "Árbol de Navidad a # m", "Árvore de Natal a # m", "Ёлка в # м"),
 ("Renne rentré au sapin avant minuit.", "Reindeer back at the tree before midnight.", "Das Rentier ist vor Mitternacht zurück am Baum.", "El reno vuelve al árbol antes de medianoche.", "A rena voltou à árvore antes da meia-noite.", "Олень вернулся к ёлке до полуночи."),
 ("Le Père Noël peut partir en tournée.", "Santa can head out on his rounds.", "Der Weihnachtsmann kann seine Runde starten.", "Papá Noel ya puede salir de reparto.", "O Pai Natal já pode partir para a sua volta.", "Дед Мороз может отправляться в путь."),
 ("Le Père Noël peut partir en tournée. +# $", "Santa can head out on his rounds. +$#", "Der Weihnachtsmann kann seine Runde starten. +$#", "Papá Noel ya puede salir de reparto. +$#", "O Pai Natal já pode partir para a sua volta. +$#", "Дед Мороз может отправляться в путь. +$#"),
 ("Un renne en liberté sur l'autoroute… ramené au sapin par un livreur juste avant minuit.", "A reindeer loose on the freeway… brought back to the tree by a delivery driver just before midnight.", "Ein Rentier frei auf der Autobahn… kurz vor Mitternacht von einem Kurier zum Baum zurückgebracht.", "Un reno suelto en la autopista… devuelto al árbol por un repartidor justo antes de medianoche.", "Uma rena à solta na autoestrada… levada de volta à árvore por um estafeta mesmo antes da meia-noite.", "Олень на шоссе… курьер вернул его к ёлке прямо перед полуночью."),
 ("Un renne en liberté sur l'autoroute… ramené au sapin par un livreur juste avant minuit. 🦌🎄", "A reindeer loose on the freeway… brought back to the tree by a delivery driver just before midnight. 🦌🎄", "Ein Rentier frei auf der Autobahn… kurz vor Mitternacht von einem Kurier zum Baum zurückgebracht. 🦌🎄", "Un reno suelto en la autopista… devuelto al árbol por un repartidor justo antes de medianoche. 🦌🎄", "Uma rena à solta na autoestrada… levada de volta à árvore por um estafeta mesmo antes da meia-noite. 🦌🎄", "Олень на шоссе… курьер вернул его к ёлке прямо перед полуночью. 🦌🎄"),
 ("Minuit a sonné.", "Midnight has struck.", "Es hat Mitternacht geschlagen.", "Han dado las doce.", "Bateu a meia-noite.", "Пробила полночь."),
 ("Les lutins ont rattrapé le renne.", "The elves caught the reindeer.", "Die Wichtel haben das Rentier eingefangen.", "Los duendes atraparon al reno.", "Os duendes apanharam a rena.", "Эльфы поймали оленя."),
 ("Les lutins ont rattrapé le renne. +# $", "The elves caught the reindeer. +$#", "Die Wichtel haben das Rentier eingefangen. +$#", "Los duendes atraparon al reno. +$#", "Os duendes apanharam a rena. +$#", "Эльфы поймали оленя. +$#"),
 ("VOLEUR DE CADEAUX !", "GIFT THIEF!", "GESCHENKEDIEB!", "¡LADRÓN DE REGALOS!", "LADRÃO DE PRENDAS!", "ВОР ПОДАРКОВ!"),
 ("LE VOLEUR DE CADEAUX", "THE GIFT THIEF", "DER GESCHENKEDIEB", "EL LADRÓN DE REGALOS", "O LADRÃO DE PRENDAS", "ВОР ПОДАРКОВ"),
 ("Un voleur a pillé le pied du sapin.", "A thief has raided the gifts under the tree.", "Ein Dieb hat die Geschenke unter dem Baum geplündert.", "Un ladrón ha saqueado los regalos del árbol.", "Um ladrão pilhou as prendas debaixo da árvore.", "Вор украл подарки из-под ёлки."),
 ("Il file en scooter avec la hotte : colle-le et ramasse les cadeaux qu'il perd !", "He's getting away on a scooter with Santa's sack: stay on his tail and grab the gifts he drops!", "Er flieht mit dem Sack auf einem Roller: Bleib an ihm dran und sammle die Geschenke ein, die er verliert!", "Huye en scooter con el saco: ¡pégate a él y recoge los regalos que pierde!", "Foge de scooter com o saco: cola-te a ele e apanha as prendas que deixa cair!", "Он удирает на скутере с мешком: держись за ним и собирай подарки, которые он роняет!"),
 ("Un voleur a pillé le pied du sapin. Il file en scooter avec la hotte : colle-le et ramasse les cadeaux qu'il perd !", "A thief has raided the gifts under the tree. He's getting away on a scooter with Santa's sack: stay on his tail and grab the gifts he drops!", "Ein Dieb hat die Geschenke unter dem Baum geplündert. Er flieht mit dem Sack auf einem Roller: Bleib an ihm dran und sammle die Geschenke ein, die er verliert!", "Un ladrón ha saqueado los regalos del árbol. Huye en scooter con el saco: ¡pégate a él y recoge los regalos que pierde!", "Um ladrão pilhou as prendas debaixo da árvore. Foge de scooter com o saco: cola-te a ele e apanha as prendas que deixa cair!", "Вор украл подарки из-под ёлки. Он удирает на скутере с мешком: держись за ним и собирай подарки, которые он роняет!"),
 ("Hotte récupérée.", "Sack recovered.", "Sack zurückgeholt.", "Saco recuperado.", "Saco recuperado.", "Мешок возвращён."),
 ("Les cadeaux retournent sous le sapin.", "The gifts go back under the tree.", "Die Geschenke kommen zurück unter den Baum.", "Los regalos vuelven bajo el árbol.", "As prendas voltam para debaixo da árvore.", "Подарки возвращаются под ёлку."),
 ("Les cadeaux retournent sous le sapin. +# $", "The gifts go back under the tree. +$#", "Die Geschenke kommen zurück unter den Baum. +$#", "Los regalos vuelven bajo el árbol. +$#", "As prendas voltam para debaixo da árvore. +$#", "Подарки возвращаются под ёлку. +$#"),
 ("Un voleur de cadeaux en scooter arrêté en pleine ville par un livreur.", "A gift thief on a scooter stopped downtown by a delivery driver.", "Ein Geschenkedieb auf einem Roller, mitten in der Stadt von einem Kurier gestoppt.", "Un ladrón de regalos en scooter detenido en pleno centro por un repartidor.", "Um ladrão de prendas de scooter travado em plena cidade por um estafeta.", "Вора подарков на скутере остановил курьер в центре города."),
 ("Noël est sauvé.", "Christmas is saved.", "Weihnachten ist gerettet.", "La Navidad está salvada.", "O Natal está salvo.", "Рождество спасено."),
 ("Noël est sauvé. 🎁🛵", "Christmas is saved. 🎁🛵", "Weihnachten ist gerettet. 🎁🛵", "La Navidad está salvada. 🎁🛵", "O Natal está salvo. 🎁🛵", "Рождество спасено. 🎁🛵"),
 ("Un voleur de cadeaux en scooter arrêté en pleine ville par un livreur. Noël est sauvé. 🎁🛵", "A gift thief on a scooter stopped downtown by a delivery driver. Christmas is saved. 🎁🛵", "Ein Geschenkedieb auf einem Roller, mitten in der Stadt von einem Kurier gestoppt. Weihnachten ist gerettet. 🎁🛵", "Un ladrón de regalos en scooter detenido en pleno centro por un repartidor. La Navidad está salvada. 🎁🛵", "Um ladrão de prendas de scooter travado em plena cidade por um estafeta. O Natal está salvo. 🎁🛵", "Вора подарков на скутере остановил курьер в центре города. Рождество спасено. 🎁🛵"),
 ("Le voleur t'a semé.", "The thief lost you.", "Der Dieb hat dich abgehängt.", "El ladrón te ha despistado.", "O ladrão despistou-te.", "Вор оторвался от тебя."),
 ("Les cadeaux sont perdus pour ce soir.", "The gifts are gone for tonight.", "Die Geschenke sind für heute Abend verloren.", "Los regalos se han perdido por esta noche.", "As prendas perderam-se por esta noite.", "Подарки пропали на этот вечер."),
 ("Les cadeaux sont perdus pour ce soir. +# $", "The gifts are gone for tonight. +$#", "Die Geschenke sind für heute Abend verloren. +$#", "Los regalos se han perdido por esta noche. +$#", "As prendas perderam-se por esta noite. +$#", "Подарки пропали на этот вечер. +$#"),
]
if len(sys.argv) > 2:
    for d in sys.argv[2:]:
        for li, lg in enumerate(["en", "de", "es", "pt", "ru"]):
            f = os.path.join(d, lg + ".json")
            if not os.path.exists(f): continue
            J = json.load(open(f, encoding="utf-8")); n = 0
            for row in T:
                k, v = (row[0], row[1]) if lg == "en" else (row[1], row[1 + li])
                if J.get(k) != v: J[k] = v; n += 1
            raw = open(f, encoding="utf-8").read(); out = json.dumps(J, ensure_ascii=False, separators=(",", ":")) if raw.count("\n") < 3 else json.dumps(J, ensure_ascii=False, indent=1, separators=(",", ": "))
            open(f, "w", encoding="utf-8").write(out)
            print(f, n)
print("ok")
