/* ============ V310.322 · GESTES (demande de Thomas, 23.12 à 09h56 et 15h58) ============
   1. ?roulade=0 : quand on fonce sur un passant, il plonge de côté en roulade juste avant la voiture, se relève, la main sur la tête, puis reprend son chemin. Jamais de contact, plus d'arrêt net de la voiture. Enfants, parents avec enfant ou bébé : écartés plus tôt, en courant, jamais de roulade.
   2. ?saut=0 : entre 14 et 45 km/h, le joueur saute de la voiture, roule au sol (1 à 3 tours), se relève et se frotte la tête. La voiture finit sa course seule et freine devant tout ce qui bouge.
   Gestes : Universal Animation Library de Quaternius (CC0), reportés sur le squelette du jeu, assets/anims_gestes.json, chargé une fois en jeu. Aucun dessin en plus. */
const GST = { ped: !/[?&]roulade=0/.test(location.search), saut: !/[?&]saut=0/.test(location.search), L: [], C: [], ok: 0, max: PHONE ? 3 : 5, n: 0, ct: 0, o: { x: 0, z: 0, _lx: 0, _lz: 0 } };
const GST_T = { bas: 0.42, tour: 0.92, sol: 0.98 }; // repères du geste Roll : mains au sol, un tour fait, debout
function gstLoad() { if (GST.ok || !HQ.ready || !HQ.clips || !(GST.ped || GST.saut || GST.porte)) return; GST.ok = 1;
  fetch("assets/anims_gestes.json").then(r => r.ok ? r.json() : null).then(J => { if (!J) return;
    Object.entries(J).forEach(([n, cj]) => ["m", "f"].forEach(k => { const c = THREE.AnimationClip.parse(cj), r = (k === "m" ? 0.9491 : 0.9318) / 0.9167; c.tracks.forEach(t => { if (/pelvis\.position$/.test(t.name)) for (let i = 0; i < t.values.length; i++) t.values[i] *= r; }); HQ.clips[k][n] = c; if (HQ.clipsL && HQ.clipsL[k]) HQ.clipsL[k][n] = c; }));
    GST.ok = 2; }).catch(() => {}); }
function gstCan(g) { const u = g && g.userData; return GST.ok === 2 && !!(u && u.mixer && u.clipSet && u.clipSet.Roll); }
function gstF(h) { return !!(h && h.userData.gstR); } // ce passant est en plein geste : son trajet attend
function gstNoStop(h) { return GST.ped && GST.ok === 2 && Math.abs(G.car.v) > 3; } // la voiture ne s'arrête plus net, c'est le passant qui s'écarte
function gstClip(g, name, ts, fade) { const u = g.userData; u.gst = null; const r = setClip(g, name, ts, fade); u.gst = name; return r; }
function gstOne(g, ts, fade, nm) { nm = nm || "Roll"; const u = g.userData; u.gst = null; if (u.clip === nm) { u.clip = null; } setClip(g, nm, ts, fade); u.gst = nm; const a = u.act; if (a) { a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; a.time = 0; a.paused = false; } return a; }
function gstFree(g) { const u = g.userData; u.gst = null; u.gstH = 0; }
/* la main droite frotte la tête : épaule, coude et poignet posés après l'animation */
const GSV = { a: new THREE.Vector3(), b: new THREE.Vector3(), t: new THREE.Vector3(), e: new THREE.Vector3(), d: new THREE.Vector3(), n: new THREE.Vector3(), p: new THREE.Vector3(), f: new THREE.Vector3(), q: new THREE.Quaternion(), r: new THREE.Quaternion() };
function gstHead(g) { const u = g.userData, w = clamp(u.gstH, 0, 1); if (w < 0.01) return; const B = u.gstB || (u.gstB = ["upperarm_r", "lowerarm_r", "hand_r", "Head"].map(n => g.getObjectByName(n))), [up, lo, ha, he] = B; if (!up || !lo || !ha || !he) return;
  g.updateMatrixWorld(true); const V = GSV, S = up.getWorldPosition(V.a), H = he.getWorldPosition(V.b), k = g.matrixWorld.getMaxScaleOnAxis(), la = lo.getWorldPosition(V.t).distanceTo(S), lb = ha.getWorldPosition(V.e).distanceTo(V.t), ph = performance.now() / 1000 * 7, h = g.rotation.y, fx = Math.sin(h), fz = Math.cos(h);
  const sd = -1; // main droite : côté -x du personnage
  const T = V.t.set(H.x + (fz * sd * 0.15 - fx * (0.05 + Math.sin(ph) * 0.03)) * k, H.y + (0.2 + Math.cos(ph) * 0.015) * k, H.z + (-fx * sd * 0.15 - fz * (0.05 + Math.sin(ph) * 0.03)) * k);
  const D = V.d.copy(T).sub(S); let L = D.length(); const mx = (la + lb) * 0.985; if (L > mx) { D.multiplyScalar(mx / L); L = mx; } T.copy(S).add(D); D.normalize();
  const ca = clamp((la * la + L * L - lb * lb) / (2 * la * L), -1, 1), sa = Math.sqrt(1 - ca * ca), P0 = V.p.set(fz * sd * 1 + fx * 0.25, -0.15, -fx * sd * 1 + fz * 0.25); P0.addScaledVector(D, -P0.dot(D)).normalize();
  const E = V.e.copy(S).addScaledVector(D, la * ca).addScaledVector(P0, la * sa);
  const aim = (b, ch, from, to) => { const q = b.parent.getWorldQuaternion(V.q).invert(), dir = V.n.copy(to).sub(from).normalize().applyQuaternion(q), ax = V.f.copy(ch.position).normalize(); ax.applyQuaternion(b.quaternion); V.r.setFromUnitVectors(ax, dir).multiply(b.quaternion); b.quaternion.slerp(V.r, w); b.updateMatrixWorld(true); };
  aim(up, lo, S, E); aim(lo, ha, lo.getWorldPosition(V.a), T); }
/* ---- 1. Les passants ---- */
function gstCands() { const L = GST.C; L.length = 0; const add = (h, soft, mate) => { if (h && h.visible) L.push(h, soft, mate); };
  for (const p of peds) add(p.mesh, !!(p.kid || p.baby || p.lead || p.mesh.userData.hold), p.lead ? p.lead.mesh : p.mesh.userData.hold ? p.mesh.userData.hold.other : null);
  for (const c of CROSS.list) add(c.h, false, null); for (const s of STREET.list) for (const h of s.pair) add(h, false, null); for (const j of joggers) add(j.mesh, false, null); if (DISP.pair) for (const h of DISP.pair) add(h, false, null); return L; }
function gstStart(h, soft, sg, need, fx, fz, dist) { const u = h.userData, roll = !soft && gstCan(h) && GST.L.reduce((n, r) => n + (r.st === "plonge" ? 1 : 0), 0) < GST.max; let R = u.gstR;
  if (!R) { R = u.gstR = { h, bx: h.position.x, bz: h.position.z, bh: h.rotation.y, wx: h.position.x, wz: h.position.z, wh: h.rotation.y, x: h.position.x, z: h.position.z, y: h.position.y, a: h.rotation.y }; GST.L.push(R); }
  const lx = fz * sg, lz = -fx * sg, k = roll ? 0.3 : 0.15, n = Math.hypot(1, k); R.dx = (lx + fx * k) / n; R.dz = (lz + fz * k) / n; R.D = roll ? clamp(need + 1.4, 3, 4.6) : need + 0.6; R.d = 0; R.t = 0; R.roll = roll; R.st = roll ? "plonge" : "ecarte"; R.o = { x: R.x, z: R.z, _lx: R.x, _lz: R.z }; u.gstH = 0;
  if (roll) { R.act = gstOne(h, 1.18, 0.07); GST.n++; if (GST.n === 1 || GST.n % 20 === 0) try { stat("passant-roulade"); } catch (e) {} } else if (u.mixer) gstClip(h, "Jog_Fwd_Loop", 1.3, 0.08); return R; }
function gstPeds(dt) {
  const c = G.car, drive = !G.onFoot && carMesh && G.mode === "play" && !isPlane(G.ride.kind) && G.ride.kind !== "bateau", v = drive ? c.v : 0, co = GST.co;
  if (GST.ped && GST.ok === 2 && drive && Math.abs(v) > 3) { const s = Math.sign(v), fx = Math.sin(c.h) * s, fz = Math.cos(c.h) * s, sp = Math.abs(v), [hw, hl] = carHalf(carMesh), CW = Math.max(0.95, hw) + 0.62, L = gstCands(), far = Math.min(45, sp * 1.5 + hl + 4);
    for (let i = 0; i < L.length; i += 3) { const h = L[i], R = h.userData.gstR; if (R && (R.st === "plonge" || R.st === "ecarte")) continue; const px = R ? R.x : h.position.x, pz = R ? R.z : h.position.z, dx = px - c.x, dz = pz - c.z; if (dx > far || dx < -far || dz > far || dz < -far) continue;
      const lon = dx * fx + dz * fz; if (lon < -hl || lon > far) continue; const lat = dx * fz - dz * fx, al = Math.abs(lat); if (al > CW) continue;
      const need = CW - al + 0.5, soft = L[i + 1], tc = (lon - hl - 0.35) / sp, tn = need / (soft ? 4.4 : 5.2) + (soft ? 0.6 : 0.34); if (tc > tn) continue;
      let sg = lat >= 0 ? 1 : -1; if (al < 0.7) { const o = GST.o, tr = q => { o.x = o._lx = px; o.z = o._lz = pz; o.x += fz * q * 2.4; o.z -= fx * q * 2.4; const x0 = o.x, z0 = o.z; collide(o, 0.4, true); return Math.hypot(o.x - x0, o.z - z0); }; if (tr(sg) > 0.5 && tr(-sg) < 0.2) sg = -sg; } // un mur de ce côté : il plonge de l'autre
      gstStart(h, soft, sg, need, fx, fz); const m = L[i + 2]; if (m && !m.userData.gstR) gstStart(m, true, sg, need, fx, fz); } }
  for (let i = GST.L.length - 1; i >= 0; i--) { const R = GST.L[i], h = R.h, u = h.userData;
    /* place voulue par la vie normale du passant : lue si elle a changé depuis notre dernière écriture */
    if (Math.abs(h.position.x - R.wx) > 1e-5 || Math.abs(h.position.z - R.wz) > 1e-5) { if (Math.hypot(h.position.x - R.bx, h.position.z - R.bz) > 9) { u.gstR = null; gstFree(h); GST.L.splice(i, 1); continue; } R.bx = h.position.x; R.bz = h.position.z; R.bh = h.rotation.y; }
    R.t += dt; const turn = (to, k) => { let d = to - R.a; d = Math.atan2(Math.sin(d), Math.cos(d)); R.a += d * Math.min(1, dt * k); };
    const step = (dx, dz, l) => { const o = R.o; o.x = R.x + dx * l; o.z = R.z + dz * l; collide(o, 0.4, true); if (!isWater(o.x, o.z)) { R.x = o.x; R.z = o.z; } else { o.x = o._lx = R.x; o.z = o._lz = R.z; } };
    if (R.st === "plonge") { const T = 0.92 / 1.18, l = R.D * dt / T; turn(Math.atan2(R.dx, R.dz), 22); if (R.t < T) step(R.dx, R.dz, l); if (R.t > 1.36 / 1.18) { R.st = "tete"; R.t = 0; R.w = 1.5 + Math.random() * 0.6; gstClip(h, "Idle_Loop", 1, 0.22); } }
    else if (R.st === "ecarte") { const l = 4.6 * dt; R.d += l; turn(Math.atan2(R.dx, R.dz), 14); step(R.dx, R.dz, l); if (R.d > R.D) { R.st = "attend"; R.t = 0; R.w = 1.1; if (u.mixer) gstClip(h, "Idle_Loop", 1, 0.2); } }
    else if (R.st === "tete" || R.st === "attend") { if (R.st === "tete") u.gstH = clamp(Math.min(R.t / 0.3, (R.w - R.t) / 0.3), 0, 1); if (R.t > 0.15) turn(Math.atan2(c.x - R.x, c.z - R.z), 4); if (R.t > R.w) { const near = drive && Math.abs(v) > 1 && Math.hypot(c.x - R.x, c.z - R.z) < 7; if (!near || R.t > 6) { u.gstH = 0; R.st = "retour"; R.t = 0; if (u.mixer) gstClip(h, "Walk_Loop", 1.25, 0.25); } } }
    else { const dx = R.bx - R.x, dz = R.bz - R.z, d = Math.hypot(dx, dz), l = 1.9 * dt; if (d < Math.max(0.06, l) || R.t > 9) { h.position.x = R.bx; h.position.z = R.bz; h.rotation.y = R.bh; u.gstR = null; gstFree(h); GST.L.splice(i, 1); continue; } R.x += dx / d * l; R.z += dz / d * l; turn(d > 0.5 ? Math.atan2(dx, dz) : R.bh, 7); }
    /* garantie : jamais dans la carrosserie, même si on braque sur lui au dernier moment */
    if (drive) { const fx = Math.sin(c.h), fz = Math.cos(c.h), [hw, hl] = carHalf(carMesh), dx = R.x - c.x, dz = R.z - c.z, lo = dx * fx + dz * fz, la = dx * fz - dz * fx, W = hw + 0.5; if (Math.abs(lo) < hl + 0.4 && Math.abs(la) < W) { const p = (W - Math.abs(la)) * (la >= 0 ? 1 : -1); R.x += fz * p; R.z -= fx * p; } }
    h.position.set(R.x, R.y, R.z); h.rotation.y = R.a; R.wx = R.x; R.wz = R.z; if (u.baby) u.baby.visible = h.visible; } }
/* ---- 2. Le joueur saute de la voiture en marche ---- */
function gstJumpOk() { const k = G.ride && G.ride.kind, R = RIDES[k]; return GST.saut && gstCan(meMesh) && !G.onFoot && carMesh && (k === "own" || (R && R.car && !R.plane && !R.boat && !R.big)) && k !== "tank" && k !== "tracteur" && !(carMesh.userData.blen > 12) && !DK.onDeck && !(G.car.jy > GH(G.car.x, G.car.z) + 0.5) && !(G.car.air > 0) && G.car.v > 4 && !G.race && !isWater(G.car.x + Math.cos(G.car.h) * 3, G.car.z - Math.sin(G.car.h) * 3) && !isWater(G.car.x + Math.cos(G.car.h) * 3 + Math.sin(G.car.h) * 9, G.car.z - Math.sin(G.car.h) * 3 + Math.cos(G.car.h) * 9); }
function gstJump() { const c = G.car, v = Math.min(12.5, c.v), h = c.h, own = G.ride.kind === "own", mesh = carMesh, x = c.x, z = c.z; G.wantExit = false; c.v = 0; toggleCar(); if (!G.onFoot) { c.v = v; return; }
  const me = G.me, r = own ? G.parked : rentals.find(q => q.mesh === mesh); if (G.doorClose) G.doorClose.t = -9;
  const o = { x: x + Math.cos(h) * 2.05, z: z - Math.sin(h) * 2.05, _lx: x, _lz: z }; collide(o, 0.4, true); me.x = me._lx = o.x; me.z = me._lz = o.z; me.h = h; me.v = 0; me.jy = 0; me.vy = 0;
  if (r) GST.co = { r, v, y: mesh.position.y, g: GH(x, z), o: { x, z, _lx: x, _lz: z } };
  const n = v < 7.5 ? 1 : v < 10.5 ? 2 : 3; G.saut = { t: 0, v, h, n, k: 1, st: "roule", a: h, x: me.x, z: me.z, ts: 1.12 + v * 0.03 }; meMesh.visible = true; const a = gstOne(meMesh, G.saut.ts, 0.05); if (a) a.time = 0.1; try { stat("saut-voiture"); } catch (e) {} }
function gstDust(x, z, n) { if (!FX.mat) return; for (let q = 0; q < n; q++) { const a = Math.random() * 6.28, sp = 0.6 + Math.random() * 1.6; emitDust(x + Math.cos(a) * 0.3, 0.3 + GH(x, z), z + Math.sin(a) * 0.3, Math.cos(a) * sp, Math.sin(a) * sp, 0.5); } }
function gstMe(dt) { const S = G.saut, me = G.me, u = meMesh.userData; if (Math.hypot(me.x - S.x, me.z - S.z) > 0.6 || G.inside || !gstCan(meMesh) || isWater(me.x, me.z)) { gstMeEnd(); return false; }
  S.t += dt; me.speed = 0; me.v = 0; const a = u.act;
  if (S.st === "roule") { const go = S.h + 0.5; let d = go - S.a; S.a += d * Math.min(1, dt * 6); me.h = S.a;
    S.v = Math.max(a && a.time > GST_T.sol ? 0 : 1.6, S.v - (4.5 + S.v * 0.35) * dt); if (a && a.time > GST_T.sol) S.v = Math.max(0, S.v - 9 * dt); me.x += Math.sin(S.a) * S.v * dt; me.z += Math.cos(S.a) * S.v * dt; collide(me, 0.5, true);
    if (a && a.time > GST_T.bas + 0.08 && !S.p) { S.p = 1; gstDust(me.x, me.z, PHONE ? 5 : 10); try { bodyBump(0.35); } catch (e) {} }
    if (a && a.time > GST_T.tour && S.k < S.n) { S.k++; S.p = 0; const b = gstOne(meMesh, S.ts, 0.1); if (b) b.time = GST_T.bas; }
    else if (a && a.time > 1.38) { S.st = "tete"; S.t = 0; S.v = 0; gstClip(meMesh, "Idle_Loop", 1, 0.25); } }
  else { u.gstH = clamp(Math.min(S.t / 0.28, (1.5 - S.t) / 0.28), 0, 1); const i = input(); if (S.t > 1.5 || (S.t > 0.45 && (Math.abs(i.fwd) > 0.2 || Math.abs(i.side) > 0.3))) { gstMeEnd(); return false; } }
  S.x = me.x; S.z = me.z; meMesh.position.set(me.x, 0.25 + GH(me.x, me.z), me.z); meMesh.rotation.set(0, me.h, 0, "YXZ"); return true; }
function gstMeEnd() { G.saut = null; if (meMesh) { gstFree(meMesh); setClip(meMesh, "Idle_Loop", 1, 0.2); } G.me._lx = G.me.x; G.me._lz = G.me.z; }
/* la voiture finit seule : elle ralentit, et freine fort devant un passant, un animal, une voiture, un mur ou l'eau */
function gstCoast(dt) { const C = GST.co; if (!C) return; const r = C.r, m = r.mesh; if (!m || (r !== G.parked && !rentals.includes(r)) || G.entering) { gstCoastEnd(); return; }
  const fx = Math.sin(r.h), fz = Math.cos(r.h), hl = ((m.userData && m.userData.len) || 4.6) / 2, vue = hl + 2 + C.v * 0.75; let stop = false; const front = (x, z, w) => { const dx = x - r.x, dz = z - r.z, lo = dx * fx + dz * fz; return lo > 0 && lo < vue + (w || 0) && Math.abs(dx * fz - dz * fx) < 1.7 + (w || 0) * 0.3; };
  const L = gstCands(); for (let i = 0; i < L.length; i += 3) if (front(L[i].position.x, L[i].position.z, 0)) stop = true; for (const a of traffic) if (a.mesh.visible && a.mesh !== m && front(a.x, a.z, 2.4)) stop = true; for (const q of rentals) if (q !== r && q.mesh && q.mesh.visible && front(q.x, q.z, 2.4)) stop = true; if (G.parked && G.parked !== r && front(G.parked.x, G.parked.z, 2.4)) stop = true; if (G.onFoot && front(G.me.x, G.me.z, 0)) stop = true;
  if (isWater(r.x + fx * (vue + 2), r.z + fz * (vue + 2))) stop = true;
  C.v = Math.max(0, C.v - (stop ? 26 : 3.6 + C.v * 0.12) * dt); const o = C.o; o.x = r.x + fx * (C.v * dt + hl - 0.6); o.z = r.z + fz * (C.v * dt + hl - 0.6); o._lx = r.x; o._lz = r.z; const x0 = o.x, z0 = o.z; collide(o, 1, true); if (Math.hypot(o.x - x0, o.z - z0) > 0.05) C.v = 0;
  if (C.v < 0.15) { gstCoastEnd(); return; } r.x += fx * C.v * dt; r.z += fz * C.v * dt; m.position.x = r.x; m.position.z = r.z; m.position.y = C.y + GH(r.x, r.z) - C.g; try { spinWheels(m, C.v, 0, dt); } catch (e) {} }
function gstCoastEnd() { GST.co = null; if (G.doorClose && G.doorClose.t < -0.2) G.doorClose.t = -0.2; }
function gstTick(dt) { if (!G.started) return; if (GST.D.length) gdTick(dt); else if (GST.porte) gdPrep(dt); if (GST.ani) gaTick(dt); if (GST.ok < 2) { gstLoad(); return; } gstCoast(dt); if (GST.ped || GST.L.length) gstPeds(dt); }
