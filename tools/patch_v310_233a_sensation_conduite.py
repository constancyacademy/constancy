# V310.233a (Thomas, 8/12 17h13 : « tu dois associer absolument tous les paramètres de référence […] sur l'accélération, sur l'inspiration, sur les côtés ») · lot « sensation de conduite » tiré de claude/constancy-inspirations-jeux.txt
# · real-car-driving / xtreme-city-drifting : à l'accélération, la caméra recule un peu (jusqu'à 1,3 m) et l'angle s'ouvre (jusqu'à +7°), elle revient en douceur
# · xtreme-city-drifting : la caméra tremble légèrement à haute vitesse en vue extérieure (dès 72 km/h, la vue conducteur avait déjà la sienne) · la mini-carte bascule en 3D quand on roule (jusqu'à 30°)
# · driving-school-simulator : à chaque choc, la caméra secoue selon la force et la voiture tremble (roulis amorti), en plus du bruit de choc existant
# · tout est ajouté au moment du rendu puis retiré (aucun effet sur la conduite ni les collisions) · ?sensation=0 pour couper
import sys
p = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(p, encoding="utf-8").read()
assert "sensFrame" not in s
def rep(a, b):
    global s
    assert s.count(a) == 1, a[:70]; s = s.replace(a, b)
F = r'''/* V310.233a · sensation de conduite (références de Thomas : real-car-driving, xtreme-city-drifting, driving-school-simulator) */
const SENS = { off: /[?&]sensation=0\b/.test(location.search), acc: 0, wob: 0, rz: 0, mm: 0, mmS: -1, t: 0, o: new THREE.Vector3(), st: 0 };
function sensDriving() { try { return !SENS.off && G.started && !G.onFoot && G.car && G.ride && !isPlane(G.ride.kind) && G.mode === "play" && !G.map3d && !CINE.on && !G.inside; } catch (e) { return false; } }
function sensBump(k) { if (SENS.off || G.onFoot) return; k = clamp(k || 0, 0, 1); try { shakeAdd(0.25 + 0.75 * k); } catch (e) {} SENS.wob = Math.max(SENS.wob, 0.35 + 0.65 * k); if (!SENS.st) { SENS.st = 1; try { stat("choc-secousse"); } catch (e) {} } }
function sensFrame() { const now = performance.now(), dt = SENS.t ? Math.min(0.1, (now - SENS.t) / 1000) : 0.016, T = now / 1000; SENS.t = now; SENS.o.set(0, 0, 0); SENS.rz = 0; if (SENS.off) return;
  const drv = sensDriving(), c = G.car, sv = drv ? Math.abs(c.v || 0) : 0;
  const aw = drv && sv > 3 && c.v > 0 ? clamp((c.acc || 0) / 8, 0, 1) : 0; SENS.acc += (aw - SENS.acc) * Math.min(1, dt * (aw > SENS.acc ? 3 : 2));
  if (drv && !G.fpv && sv > 20) { const k = clamp((sv - 20) / 22, 0, 1); SENS.o.set(Math.sin(T * 37) * 0.018 + Math.sin(T * 71) * 0.006, Math.sin(T * 29 + 1) * 0.022, Math.sin(T * 43 + 2) * 0.012).multiplyScalar(k); camera.position.add(SENS.o); }
  if (SENS.wob > 0.01 && carMesh && !G.onFoot) { SENS.rz = Math.sin(T * 31) * 0.045 * SENS.wob; carMesh.rotation.z += SENS.rz; SENS.wob *= Math.pow(0.02, dt); } else SENS.wob = 0;
  const mt = drv && sv > 4 ? clamp(sv / 30, 0, 1) * 30 : 0; SENS.mm += (mt - SENS.mm) * Math.min(1, dt * 2.5); const mr = Math.round(SENS.mm * 2) / 2;
  if (mr !== SENS.mmS) { SENS.mmS = mr; const m = document.getElementById("minimap"); if (m) m.style.transform = mr > 0 ? "perspective(420px) rotateX(" + mr + "deg)" : ""; } }
window.__SENS = () => ({ SENS, sensBump }); /* pour tests/sensation.js */
'''
rep('function shakeAdd(k) {', F + 'function shakeAdd(k) {')
rep('function renderFrame() {\n  const sk = SHAKE.k;', 'function renderFrame() {\n  try { sensFrame(); } catch (e) { SENS.o.set(0, 0, 0); SENS.rz = 0; }\n  const sk = SHAKE.k;')
rep('try { renderFrame0(); } finally { if (camera) camera.position.sub(SHAKE.o);', 'try { renderFrame0(); } finally { if (camera) camera.position.sub(SHAKE.o).sub(SENS.o); if (SENS.rz && carMesh) carMesh.rotation.z -= SENS.rz;')
rep('bump: () => { G.bumps = (G.bumps || 0) + 1; crash(Math.min(1, Math.abs(G.car.v) / 28)); },', 'bump: () => { G.bumps = (G.bumps || 0) + 1; crash(Math.min(1, Math.abs(G.car.v) / 28)); try { sensBump(Math.min(1, Math.abs(G.car.v) / 28)); } catch (e) {} },')
rep('(!G.onFoot && G.ride && !isPlane(G.ride.kind) && !G.fpv ? clamp((Math.abs(G.car.v) - 12) / 40, 0, 1) * 5 : 0);',
    '(!G.onFoot && G.ride && !isPlane(G.ride.kind) && !G.fpv ? clamp((Math.abs(G.car.v) - 12) / 40, 0, 1) * 5 + SENS.acc * 7 : 0);')
rep('const h = (foot ? o.h : G.car.h) + (G.lookYaw || 0), back = (G.inside ? 4.6 : foot ? VF[0] : VC[0]) + ',
    'const h = (foot ? o.h : G.car.h) + (G.lookYaw || 0), back = (G.inside ? 4.6 : foot ? VF[0] : VC[0]) + (!foot && !G.inside ? SENS.acc * 1.3 : 0) + ')
open(p, "w", encoding="utf-8").write(s); print("233a ok")
