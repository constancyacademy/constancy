/* ---------- PR5 · LES PASSANTS RÉPONDENT AU KLAXON (oui de Thomas du 23.12.2026) ----------
   Ils se retournent, puis saluent de la main ou sursautent, et reprennent leur chemin. Le mouvement passe par les gestes existants (GST), aucun dessin en plus. */
const HKP = { off: /[?&]pr5=0\b/.test(location.search), W: [], cd: 0, max: PHONE ? 4 : 7, V: ["a", "b", "t", "e", "d", "n", "p", "f"].reduce((o, k) => (o[k] = new THREE.Vector3(), o), {}), q: new THREE.Quaternion(), r: new THREE.Quaternion() };
function hkCan() { const k = G.ride && G.ride.kind, R = RIDES[k]; return !HKP.off && G.mode === "play" && !G.onFoot && !G.entering && carMesh && !G.ride.amb && (k === "own" || (R && !R.plane && !R.boat)); }
/* appelé à chaque coup de klaxon du joueur */
function hkPeds() { if (!hkCan() || GST.ok !== 2 || HKP.cd > 0) return; HKP.cd = 0.6; const c = G.car, L = gstCands(), N = [];
  for (let i = 0; i < L.length; i += 3) { const h = L[i]; if (h.userData.gstR || L[i + 1] || !h.userData.mixer || L[i + 2]) continue; const d = Math.hypot(h.position.x - c.x, h.position.z - c.z); if (d < 32) N.push([d, h]); }
  N.sort((a, b) => a[0] - b[0]).slice(0, HKP.max).forEach(([d, h], i) => { const u = h.userData, p = h.position, R = u.gstR = { h, bx: p.x, bz: p.z, bh: h.rotation.y, wx: p.x, wz: p.z, wh: h.rotation.y, x: p.x, z: p.z, y: p.y, a: h.rotation.y, o: { x: p.x, z: p.z, _lx: p.x, _lz: p.z }, st: "attend", t: -0.12 * i, w: 2.3, D: 0, d: 0 };
    u.gstH = 0; GST.L.push(R); gstClip(h, "Idle_Loop", 1, 0.18); HKP.W.push({ R, h, y: p.y, jump: d < 12 && i % 3 === 0 }); });
  if (N.length) stat("klaxon-passants"); }
/* le bras droit levé qui salue : épaule et coude posés après l'animation, comme la main sur la tête des gestes */
function hkArm(h, w, t) { const u = h.userData, B = u.hkB || (u.hkB = ["upperarm_r", "lowerarm_r", "hand_r"].map(n => h.getObjectByName(n))), [up, lo, ha] = B; if (!up || !lo || !ha) return; h.updateMatrixWorld(true);
  const V = HKP.V, S = up.getWorldPosition(V.a), la = lo.getWorldPosition(V.t).distanceTo(S), lb = ha.getWorldPosition(V.b).distanceTo(V.t), a = h.rotation.y, fx = Math.sin(a), fz = Math.cos(a), rx = -fz, rz = fx, sw = Math.sin(t * 9) * 0.42;
  const E = V.e.set(S.x + (rx * 0.86 + fx * 0.22) * la, S.y + 0.42 * la, S.z + (rz * 0.86 + fz * 0.22) * la); E.sub(S).setLength(la).add(S);
  const T = V.d.set(rx * sw + fx * 0.12, 1, rz * sw + fz * 0.12).setLength(lb).add(E);
  const aim = (b, ch, from, to) => { const q = b.parent.getWorldQuaternion(HKP.q).invert(), dir = V.n.copy(to).sub(from).normalize().applyQuaternion(q), ax = V.f.copy(ch.position).normalize().applyQuaternion(b.quaternion); HKP.r.setFromUnitVectors(ax, dir).multiply(b.quaternion); b.quaternion.slerp(HKP.r, w); b.updateMatrixWorld(true); };
  aim(up, lo, S, E); aim(lo, ha, lo.getWorldPosition(V.p), T); }
/* à chaque image : le sursaut (un petit bond, la main à la tête) ; le salut est posé par hkPose, après les animations */
function hkTick(dt) { if (HKP.cd > 0) HKP.cd -= dt;
  for (let i = HKP.W.length - 1; i >= 0; i--) { const W = HKP.W[i], R = W.R, u = W.h.userData; if (u.gstR !== R || R.st !== "attend") { R.y = W.y; u.hkW = 0; if (u.gstR === R && R.st !== "attend" || u.gstR !== R) HKP.W.splice(i, 1); continue; }
    const t = Math.max(0, R.t); if (W.jump) { R.y = W.y + (t < 0.32 ? Math.sin(t / 0.32 * Math.PI) * 0.16 : 0); u.gstH = clamp(Math.min((t - 0.2) / 0.25, (1.7 - t) / 0.3), 0, 1); } else { u.hkW = clamp(Math.min((t - 0.35) / 0.25, (2.2 - t) / 0.3), 0, 1); u.hkT = t; } } }
function hkPose(g) { const u = g.userData; if (u.hkW > 0.01) hkArm(g, u.hkW, u.hkT); }
/* touche H : le klaxon simple de la voiture, pour ceux qui n'ont pas le klaxon spécial de la Boutique néon */
addEventListener("keydown", e => { if (e.code !== "KeyH" || e.repeat || !G || !hkCan() || gHas("g08") || gHas("g26")) return; if (HKP.bt && performance.now() - HKP.bt < 350) return; HKP.bt = performance.now(); if (SND.on) try { horn(0.12); } catch (er) {} hkPeds(); });
