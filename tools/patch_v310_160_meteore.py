# V310.160 · « LE MÉTÉORE » (R57, ouvert depuis le 25/11, Thomas : « faire tomber un météore de temps en temps, près du parc des dinos, un cratère fumant »)
# Boule de feu qui traverse le ciel avec sa traînée, s'écrase près du parc des dinos (éclair, grondement, onde selon la distance), cratère rougeoyant et colonne de fumée
# Mission : aller voir le cratère (balise) · +1 000 $ et badge · Jour 2 et plus, une fois par jour · ?meteore=1 pour filmer · stats meteore-*
import sys
p = sys.argv[1]; s = open(p).read()

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:90], s.count(a)); s = s.replace(a, b)

CODE = r'''/* V310.160 · « LE MÉTÉORE » (R57, Thomas : « faire tomber un météore de temps en temps, près du parc des dinos, un cratère fumant ») : boule de feu dans le ciel avec sa traînée, impact près du parc (éclair, grondement, secousse selon la distance), cratère qui rougeoie et fume · aller voir le cratère · ?meteore=1 pour filmer */
const MET = { on: false };
function metSpot() { const c = [[1.18, 0.2], [1.2, -0.6], [-1.18, 0.3], [-1.15, -0.5], [0.4, 1.35], [-0.5, 1.35], [0.9, 1.05], [-0.9, 1.05]]; for (const [a, b] of c) { const x = JG.cx + JG.rx * a * (a > 0 ? 1 : 1), z = JG.cz + JG.rz * b; try { if (!isWater(x, z) && GH(x, z) > 0.8 && GH(x, z) < 60) return [x, z]; } catch (e) {} } return [JG.cx + JG.rx * 1.15, JG.cz]; }
function metEligible() { return P && !CREATOR && G.mode === "play" && !G.inside && !G.mission && !G.race && !FIRE.on && !REXE.on && !CY.on && !VOL.on && !CT.on && !(typeof QK !== "undefined" && QK.on) && !(typeof TX !== "undefined" && TX.on) && !CINE.on && (P.day || 1) >= 2 && !(P.metE && P.metE.d === todayStr()); }
function metStart(force) { if (!force && !metEligible()) return false; const [ix, iz] = metSpot(), iy = GH(ix, iz), o = G.onFoot ? G.me : G.car;
  MET.on = true; MET.t = 0; MET.st = "ciel"; MET.i = [ix, iy, iz]; P.metE = { d: todayStr() }; saveNow(); stat("meteore-ciel");
  const grp = new THREE.Group(); grp.name = "meteore"; scene.add(grp); MET.grp = grp; MET.maps = [fireTex("fire"), fireTex("smoke")]; MET.mats = [];
  const mk = (i, add, col, op) => { const m = new THREE.SpriteMaterial({ map: MET.maps[i], transparent: true, depthWrite: false, fog: false, blending: add ? THREE.AdditiveBlending : THREE.NormalBlending, color: col, opacity: op == null ? 1 : op }); MET.mats.push(m); const q = new THREE.Sprite(m); q.frustumCulled = false; grp.add(q); return q; };
  const a = Math.atan2(iz - o.z, ix - o.x) + (Math.random() < 0.5 ? 1 : -1) * (0.9 + Math.random() * 0.5), D0 = 1400; MET.p0 = new THREE.Vector3(ix + Math.cos(a) * D0, iy + 900, iz + Math.sin(a) * D0); MET.p1 = new THREE.Vector3(ix, iy + 2, iz); MET.dur = 6.5;
  MET.ball = mk(0, true, 0xffffff); MET.ball.scale.setScalar(70); MET.glow = mk(0, true, 0xff7a2a, 0.8); MET.glow.scale.setScalar(160);
  MET.trail = []; for (let k = 0; k < 28; k++) { const q = mk(k % 3 ? 1 : 0, !(k % 3), k % 3 ? 0x8a7d74 : 0xffa040, k % 3 ? 0.55 : 0.8); q.visible = false; MET.trail.push({ s: q, life: 0 }); }
  MET.smoke = []; for (let k = 0; k < 14; k++) { const q = mk(1, false, 0x4a4440, 0.6); q.visible = false; MET.smoke.push({ s: q, u: k / 14, ox: (Math.random() - 0.5) * 18, oz: (Math.random() - 0.5) * 18 }); }
  MET.ember = mk(0, true, 0xff5a1a, 0.9); MET.ember.visible = false;
  { const c = document.createElement("canvas"); c.width = c.height = 128; const g = c.getContext("2d"), r = g.createRadialGradient(64, 64, 8, 64, 64, 63); r.addColorStop(0, "rgba(20,12,8,1)"); r.addColorStop(0.45, "rgba(40,26,18,.95)"); r.addColorStop(0.62, "rgba(90,66,48,.85)"); r.addColorStop(0.8, "rgba(120,96,70,.45)"); r.addColorStop(1, "rgba(120,96,70,0)"); g.fillStyle = r; g.fillRect(0, 0, 128, 128); MET.ct = new THREE.CanvasTexture(c); const m = new THREE.MeshBasicMaterial({ map: MET.ct, transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }); MET.mats.push(m); MET.crater = new THREE.Mesh(new THREE.CircleGeometry(1, 28), m); MET.crater.rotation.x = -Math.PI / 2; MET.crater.position.set(ix, iy + 0.12, iz); MET.crater.scale.setScalar(0.01); MET.crater.renderOrder = 2; grp.add(MET.crater); }
  try { beep([[1200, .5], [600, 1.2]], "sine", 0.03); } catch (e) {}
  const d = Math.round(Math.hypot(o.x - ix, o.z - iz) / 100) / 10; help(`<b>Regarde le ciel !</b> Une boule de feu fonce vers le parc des dinos, à ${String(d).replace(".", ",")} km.`, 6); return true; }
function metImpact() { MET.st = "cratere"; MET.t2 = 0; stat("meteore-impact"); const [ix, iy, iz] = MET.i, o = G.onFoot ? G.me : G.car, D = Math.hypot(o.x - ix, o.z - iz);
  MET.ball.visible = false; MET.glow.position.set(ix, iy + 20, iz); MET.glow.scale.setScalar(420); MET.glow.material.opacity = 1; MET.ember.visible = true; MET.ember.position.set(ix, iy + 3, iz); MET.ember.scale.setScalar(26);
  try { boomSnd(); } catch (e) {} try { shakeAdd(clamp(1.1 - D / 3500, 0.2, 1.1)); } catch (e) {} try { navigator.vibrate && navigator.vibrate([200, 80, 300]); } catch (e) {}
  destBeacon.position.set(ix, 0, iz); destBeacon.visible = true; G.gpsDest = { x: ix, z: iz };
  help(`<b>Impact !</b> Le météore est tombé près du parc des dinos. Va voir le cratère (${String(Math.round(D / 100) / 10).replace(".", ",")} km).`, 8); try { feedPost("ville", "Un météore vient de tomber près du Constancy Park. Le cratère fume encore. ☄️", { toast: true }); } catch (e) {} }
function metEnd(ok) { MET.st = "fin"; destBeacon.visible = false; G.gpsDest = null; if (ok) { stat("meteore-cratere"); addCash(1000); try { addXP(120); } catch (e) {} try { sfx.win(); } catch (e) {} P.badges = P.badges || {}; if (!P.badges.meteore) { P.badges.meteore = 1; setTimeout(() => notify("gold", "<b>Badge · Chasseur de météore</b>", 7), 1600); } help(`<b>Le cratère du météore.</b> Une roche venue de l'espace, encore chaude. <b style="color:var(--cash);white-space:nowrap">+$1 000</b>`, 7); } saveNow(); }
function metClean() { MET.on = false; if (MET.grp) scene.remove(MET.grp); MET.grp = null; (MET.mats || []).forEach(m => { try { m.dispose(); } catch (e) {} }); (MET.maps || []).forEach(t => { try { t.dispose(); } catch (e) {} }); try { MET.ct && MET.ct.dispose(); MET.crater && MET.crater.geometry.dispose(); } catch (e) {} MET.mats = MET.maps = null; }
function updateMeteor(dt) { if (!MET.on) { if (MET.q == null) MET.q = /[?&]meteore=1/.test(location.search); if (MET.q && !MET.forced && G.mode === "play" && G.playT0 && performance.now() - G.playT0 > 6000 && !G.inside) { G.mission = null; if (metStart(true)) MET.forced = 1; } return; }
  MET.t += dt; const T = performance.now() / 1000, o = G.onFoot ? G.me : G.car;
  if (MET.st === "ciel") { const k = Math.min(1, MET.t / MET.dur), e = k * k, pos = MET.p0.clone().lerp(MET.p1, e); MET.ball.position.copy(pos); MET.glow.position.copy(pos); MET.ball.scale.setScalar(70 + 50 * k); MET.glow.scale.setScalar(160 + 120 * k + Math.sin(T * 30) * 12);
    MET.trail.forEach(q => { if (q.life <= 0) { if (Math.random() < 0.6) { q.life = 1.4 + Math.random(); q.l0 = q.life; q.s.position.copy(pos).add(new THREE.Vector3((Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10)); q.s.visible = true; } return; } q.life -= dt; const f = q.life / q.l0; q.s.scale.setScalar(40 + 90 * (1 - f)); q.s.material.opacity = (q.s.material.blending === THREE.AdditiveBlending ? 0.8 : 0.55) * f; if (q.life <= 0) q.s.visible = false; });
    if (k >= 1) metImpact(); return; }
  MET.t2 = (MET.t2 || 0) + dt; const [ix, iy, iz] = MET.i;
  MET.crater.scale.setScalar(Math.min(34, 0.01 + MET.t2 * 60)); MET.glow.material.opacity = Math.max(0, 1 - MET.t2 / 1.6); MET.glow.scale.setScalar(420 + MET.t2 * 300); MET.ember.material.opacity = 0.55 + 0.3 * Math.sin(T * 3.1); MET.ember.scale.setScalar(24 + 4 * Math.sin(T * 2.3));
  MET.trail.forEach(q => { if (q.life > 0) { q.life -= dt; q.s.material.opacity *= 0.95; if (q.life <= 0) q.s.visible = false; } });
  MET.smoke.forEach(q => { const u = (q.u + T * 0.05) % 1; q.s.visible = true; q.s.position.set(ix + q.ox * (1 + u), iy + 4 + u * 140, iz + q.oz * (1 + u)); q.s.scale.setScalar(14 + u * 60); q.s.material.opacity = 0.6 * (1 - u) * Math.min(1, MET.t2 / 2); });
  if (MET.st === "cratere") { if (Math.hypot(o.x - ix, o.z - iz) < 40) metEnd(true); else if (MET.t2 > 600) { MET.st = "fin"; destBeacon.visible = false; G.gpsDest = null; stat("meteore-fin"); } } }
'''

rep("""/* V310.115 · « L'ÉRUPTION » (Thomas, 25/11""", CODE + """/* V310.115 · « L'ÉRUPTION » (Thomas, 25/11""")
rep("""try { updateVolcano(dt); } catch (e) { console.warn("volcan", e); }""", """try { updateVolcano(dt); } catch (e) { console.warn("volcan", e); } try { updateMeteor(dt); } catch (e) { console.warn("météore", e); }""")
rep("""function freeOffer() { if (REXE.on || CY.on || VOL.on || CT.on""", """function freeOffer() { if (MET.on && MET.st !== "fin") return null; try { if (metEligible() && Math.random() < 0.25) { metStart(); if (MET.on) return "meteore"; } } catch (e) {} /* V310.160 : le météore du jour, une fois sur quatre quand il est possible */ if (REXE.on || CY.on || VOL.on || CT.on""")
open(p, 'w').write(s); print('OK météore', p)
