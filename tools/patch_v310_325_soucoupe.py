#!/usr/bin/env python3
"""• Développeur, 27.12.2026 · SOUCOUPE2 : la soucoupe ne traverse plus les immeubles et la vue change pendant l'enlèvement (Thomas, 27.12).
· Dépose : le point d'avant était à 5 m d'une tour de 180 m, la soucoupe (7 m de rayon) descendait dedans. Le point est choisi au plus près, dégagé sur toute la largeur de la soucoupe, sur un trottoir ou une place.
· Trajet : la hauteur de vol tient compte de toute la largeur de la soucoupe et du relief partout. Arrivée : par le côté le plus dégagé, au-dessus des toits.
· Prise au pied d'un immeuble : la soucoupe s'arrête au-dessus du toit voisin, le rayon s'allonge.
· Enlèvement en trois plans : dans ton dos quand elle arrive, au ras du sol de côté quand le rayon t'attrape, puis d'en haut sous la soucoupe, toi qui montes vers elle. Après les présentations à bord, on monte avec elle, la terre qui s'éloigne dessous (avant : 6 secondes de ciel vide). Les caméras évitent immeubles et arbres.
Rien d'autre ne change (durées, dialogues, sons, plans à bord et de la dépose).
?soucoupe325=0 pour couper. Usage : python3 tools/patch_v310_325_soucoupe.py index.html · rejouable."""
import sys
f = sys.argv[1] if len(sys.argv) > 1 else "index.html"
s = open(f, encoding="utf-8").read()
if "const UFO2 = " in s:
    print("déjà posé"); sys.exit(0)

def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)

rep("function updateUfoRide(dt) {\n", r"""/* V310.325 (SOUCOUPE2) · jamais dans un immeuble, et trois plans pendant l'enlèvement · ?soucoupe325=0 */
const UFO2 = !/[?&]soucoupe325=0\b/.test(location.search);
/* le plus haut obstacle sous toute la largeur de la soucoupe (toits, relief) */
function ufoHaut(x, z) { let t = Math.max(buildingTop(x, z), GH(x, z)); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4; t = Math.max(t, buildingTop(x + Math.cos(a) * 6, z + Math.sin(a) * 6), GH(x + Math.cos(a) * 6, z + Math.sin(a) * 6)); } return t; }
/* dépose : au plus près du centre-ville, dégagé, hors de la chaussée et des arbres */
function ufoDepose() { const x0 = rc(7) + 10, z0 = rc(8) - 28, rue = v => { const q = ((v + HALF) % STEP + STEP) % STEP; return q < ROAD + 1; }; let b = null, bc = 1e9;
  if (UFO2) for (let dx = -60; dx <= 60; dx += 3) for (let dz = -60; dz <= 60; dz += 3) { const x = x0 + dx, z = z0 + dz, c = Math.hypot(dx, dz) + (rue(x) || rue(z) ? 30 : 0); if (c >= bc || Math.max(Math.abs(x), Math.abs(z)) > HALF - 12 || treeNear(x, z, 4) || !snowLibre(x, z)) continue; if (ufoHaut(x, z) <= GH(x, z) + 9) { bc = c; b = { x, z }; } }
  return b || { x: x0, z: z0 }; }
function snowLibre(x, z) { try { return typeof snowFree !== "function" || !snowFree || snowFree(x, z, 1.6); } catch (e) { return true; } }
/* un point de vue autour de (x, z), au plus près de l'angle voulu, sans rien entre lui et le joueur */
function ufoOeil(x, z, r, a0) { const gy = GH(x, z); for (const rr of [r, r * 0.75, r * 0.55]) for (let q = 0; q < 16; q++) { const a = a0 + (q % 2 ? -1 : 1) * Math.ceil(q / 2) * Math.PI / 8; let ok = true; for (let k = 1; k <= 4 && ok; k++) { const cx = x + Math.sin(a) * rr * k / 4, cz = z + Math.cos(a) * rr * k / 4; ok = buildingTop(cx, cz) <= gy + 0.5 && Math.abs(GH(cx, cz) - gy) < 2.2 && !treeNear(cx, cz, 2.5); } if (ok) return { a, r: rr }; } return { a: a0, r: r * 0.5 }; }
/* arrivée : le côté le plus dégagé, le plus proche de celui d'avant */
function ufoVenue(R, a0) { let b = a0, bt = 1e9; for (let q = 0; q < 12; q++) { const a = a0 + q * Math.PI / 6; let t = Math.min(q, 12 - q) * 1.5; for (let d = 12; d <= 200; d += 8) t += Math.max(0, buildingTop(R.x + Math.sin(a) * d, R.z + Math.cos(a) * d) - R.yTop - (d / 320) * 95) / 10; if (t < bt) { bt = t; b = a; } } return b; }
/* hauteur sûre à la distance où elle se trouve */
function ufoSur(R, x, z, y) { return UFO2 ? Math.max(y, Math.hypot(x - R.x, z - R.z) < 5 ? 0 : ufoHaut(x, z) + 6) : y; }
function ufoPlans(R, dt) { const M = UFO.mesh.position, t = R.t, me = meMesh ? meMesh.position : { x: R.x, y: R.gy, z: R.z }, port = window.innerWidth < window.innerHeight; let fv = 62;
  if (!R.oeil) { const h = G.me.h; R.oeil = [ufoOeil(R.x, R.z, 13, h + Math.PI), ufoOeil(R.x, R.z, 12, h + Math.PI / 2)]; }
  if (t < 5.0) { const o = R.oeil[0], k = R.o0 ? 1 - Math.exp(-dt * 2.5) : 0.06, tx = R.x + Math.sin(o.a) * o.r, tz = R.z + Math.cos(o.a) * o.r; R.o0 = 1; camera.position.x += (tx - camera.position.x) * k; camera.position.y += (R.gy + 3.2 - camera.position.y) * k; camera.position.z += (tz - camera.position.z) * k; const w = 0.7; camera.lookAt(R.x + (M.x - R.x) * w, R.gy + 3 + (M.y - R.gy - 3) * w * 0.85, R.z + (M.z - R.z) * w); }
  else if (t < 6.35) { const o = R.oeil[1], a = o.a + (t - 5) * 0.28; camera.position.set(R.x + Math.sin(a) * o.r, R.gy + 1.1, R.z + Math.cos(a) * o.r); camera.lookAt(R.x, R.gy + (port ? 9 : 6.5) + (me.y - R.gy) * 0.35, R.z); fv = port ? 88 : 80; }
  else { const a = R.oeil[1].a + 0.4 + (t - 6.35) * 0.5; camera.position.set(R.x + Math.sin(a) * 2.6, M.y - 2.2, R.z + Math.cos(a) * 2.6); camera.lookAt(R.x, me.y + 0.9, R.z); fv = port ? 78 : 70; }
  if (Math.abs(camera.fov - fv) > 0.3) { camera.fov = fv; camera.updateProjectionMatrix(); } }
function updateUfoRide(dt) {
""")
rep("const yTop = R.gy + 24, dest = R.dest || (R.dest = { x: rc(7) + 10, z: rc(8) - 28 });", "const yTop = R.yTop || (R.yTop = UFO2 ? Math.max(R.gy + 24, ufoHaut(R.x, R.z) + 7) : R.gy + 24), dest = R.dest || (R.dest = ufoDepose());")
rep("const a0 = (G.me.h || 0) + Math.PI * 0.75; R.ax", "const a0 = UFO2 ? ufoVenue(R, (G.me.h || 0) + Math.PI * 0.75) : (G.me.h || 0) + Math.PI * 0.75; R.ax")
rep("R.az + (R.z - R.az) * e + Math.cos(R.t * 1.3) * sw * 0.3);\n", "R.az + (R.z - R.az) * e + Math.cos(R.t * 1.3) * sw * 0.3); { const m = U.mesh.position, y = ufoSur(R, m.x, m.z, m.y); if (UFO2) { R.haut = Math.max(y - m.y, (R.haut || 0) * Math.exp(-dt * 1.6)); m.y += R.haut; } }\n")
rep("R.gy + 0.25 + lift * lift * 21, R.z)", "R.gy + 0.25 + lift * lift * (UFO2 ? U.mesh.position.y - R.gy - 3 : 21), R.z)")
rep("top = Math.max(top, z < -470 ? landH(x, z) : 0, buildingTop(x, z)); }", "top = Math.max(top, UFO2 ? ufoHaut(x, z) : z < -470 ? landH(x, z) : 0, buildingTop(x, z)); }")
rep("camera.position.set(R.x + 34, R.gy + 2.5, R.z + 26); camera.lookAt(M.position); fv = 55; }", "if (UFO2) { const o = R.oeil2 || (R.oeil2 = ufoOeil(R.x, R.z, 42, Math.atan2(34, 26))), cx = R.x + Math.sin(o.a) * o.r, cz = R.z + Math.cos(o.a) * o.r; camera.position.set(cx, GH(cx, cz) + 2.5, cz); if (ft > T1 + 1.7) { /* puis on monte avec elle, la terre qui s'éloigne dessous */ const a = o.a + 0.9 + (ft - T1) * 0.16, D = window.innerWidth < window.innerHeight ? 34 : 25; camera.position.set(M.position.x + Math.sin(a) * D, M.position.y + 9, M.position.z + Math.cos(a) * D); } } else camera.position.set(R.x + 34, R.gy + 2.5, R.z + 26); camera.lookAt(M.position); fv = UFO2 && ft > T1 + 1.7 ? 66 : 55; }")
rep("  if (foot && G.ufoRide && UFO.mesh) {\n    const R = G.ufoRide, tx =", "  if (foot && G.ufoRide && UFO.mesh && UFO2 && G.ufoRide.yTop) { ufoPlans(G.ufoRide, dt); sky.position.copy(camera.position); return; }\n  if (foot && G.ufoRide && UFO.mesh) {\n    const R = G.ufoRide, tx =")
open(f, "w", encoding="utf-8").write(s); print("posé")
