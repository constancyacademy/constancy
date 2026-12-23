#!/usr/bin/env python3
# V310.323 · VITF (• Développeur · Réalisme, ligne C2) · effet de vitesse : flocons qui filent, champ qui s'ouvre, caméra qui se rapproche, poudreuse derrière les roues.
# Demande de Thomas : « Effet de vitesse », qu'il ne ressent pas encore (depuis le 13.12.2026).
# Usage : python3 tools/patch_realisme_vitesse.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus, aucun dessin de plus. Témoin : ?filants=0.
# Enveloppe xmasSnowInit, updateCamera, updateFx et emitDust, sans les réécrire. Flou des bords, tremblement et vue du siège inchangés.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const VITF = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function xmasSnowInit() {", "function updateCamera(dt, follow) {", "function updateFx(dt) {", "function emitDust(x, y, z, vx, vz, size) {", "gl_PointSize = clamp(0.28 * aS * uPx * projectionMatrix[1][1] / d, 1.6, uPx * 0.045); }"):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* V310.323 · VITF (C2, « Effet de vitesse : Thomas ne le ressent pas encore ») : à partir de 30 km/h les flocons deviennent des traits qui filent vers toi, le champ s'ouvre pendant que la caméra se rapproche et descend (la route défile plus vite, la voiture garde sa taille au lieu de s'éloigner), elle reste un instant en arrière quand tu accélères et revient au freinage, elle penche à peine en virage, et les roues soulèvent de la poudreuse blanche sur la neige au lieu d'une poussière beige · 0 dessin de plus : mêmes flocons, mêmes particules · le flou des bords, le tremblement et la vue du siège, validés, ne changent pas · témoin ?filants=0 */
const VITF = { on: !/[?&]filants=0/.test(location.search), o: new THREE.Vector3(), d: new THREE.Vector3(), c: new THREE.Vector3(), v: new THREE.Vector3(), f: 0, k: 0, a: 0, v0: 0, r: 0, yaw: 0, ok: 0, em: 0, fx: 0, m: new Uint8Array(FX.n) };
// 0 à l'arrêt, 1 vers 150 km/h : seulement derrière un véhicule qui roule (ni avion, ni bateau, ni vue du siège, ni plan de cinéma, ni carte)
VITF.sol = () => { try { const R = G.ride && RIDES[G.ride.kind]; return !!(G.started && G.mode === "play" && !G.onFoot && carMesh && G.ride && G.ride.kind !== "none" && !isPlane(G.ride.kind) && !(R && R.boat) && G.ride.kind !== "tank" && !G.inside && !G.fpv && !G.crash && !G.map3d && !window.__camK && !(CINE && CINE.on) && !(M3 && M3.on) && !(MIR && MIR.on) && !(ROLL && ROLL.on)); } catch (e) { return false; } };
VITF.shader = m => {
  m.uniforms.uVel = { value: VITF.v };
  m.vertexShader = m.vertexShader.replace("varying float vA;", "uniform vec3 uVel; varying float vA; varying vec4 vT;")
    .replace("gl_PointSize = clamp(0.28 * aS * uPx * projectionMatrix[1][1] / d, 1.6, uPx * 0.045); }", `float g0 = clamp(0.28 * aS * uPx * projectionMatrix[1][1] / d, 1.6, uPx * 0.045); vec3 h = mat3(viewMatrix) * uVel * 0.5; float za = max(-mv.z + h.z, 0.4), zb = max(-mv.z - h.z, 0.4); vec2 a = (mv.xy - h.xy) * vec2(projectionMatrix[0][0], projectionMatrix[1][1]) / za, b = (mv.xy + h.xy) * vec2(projectionMatrix[0][0], projectionMatrix[1][1]) / zb; vec2 t = (b - a) * vec2(uPx * projectionMatrix[1][1] / projectionMatrix[0][0], uPx); float L = length(t), Lm = min(L, uPx * 0.34); vT = vec4(L > 0.01 ? t / L : vec2(1.0, 0.0), Lm, g0); if (Lm > 1.0) { g0 = max(g0 * 0.62, 1.8); vT.w = g0; vec2 c = (a + b) * 0.5; gl_Position = vec4(c * gl_Position.w, gl_Position.zw); vA *= mix(1.0, 0.5, clamp(Lm / (g0 * 14.0), 0.0, 1.0)); } gl_PointSize = g0 + Lm; }`);
  m.fragmentShader = "uniform sampler2D map; uniform float uOp; varying float vA; varying vec4 vT;\nvoid main() { float a; vec3 c = vec3(1.0); if (vT.z < 1.0) { vec4 t = texture2D(map, gl_PointCoord); a = t.a; c = t.rgb; } else { vec2 q = (gl_PointCoord - 0.5) * vec2(1.0, -1.0) * (vT.w + vT.z); float r = vT.w * 0.5, s = dot(q, vT.xy), e = length(vec2(max(abs(s) - vT.z * 0.5, 0.0), dot(q, vec2(-vT.y, vT.x)))) / r; a = e < 0.45 ? 1.0 - e * 0.44 : 0.8 * (1.0 - smoothstep(0.45, 1.0, e)); a *= 1.0 - 0.6 * smoothstep(0.0, 0.5, abs(s) / (vT.z + r)); } a *= vA * uOp; if (a < 0.02) discard; gl_FragColor = vec4(vec3(0.95, 0.97, 1.0) * c, a); }";
  m.needsUpdate = true; };
VITF.apres = dt => { const c = G.car, cp = camera.position, v = Math.abs(c.v || 0), S = VITF.sol(), kd = Math.min(1, dt * 5);
  const but = S ? clamp((v - 7) / 34, 0, 1) : 0; VITF.k += ((but > 0 ? 1 - Math.pow(1 - but, 1.6) : 0) - VITF.k) * Math.min(1, dt * 3.5); if (!S) VITF.k = 0;
  const acc = clamp((v - VITF.v0) / Math.max(dt, 0.004), -22, 16); VITF.v0 = v; VITF.a += ((S ? acc : 0) - VITF.a) * Math.min(1, dt * 3);
  let dh = (c.h || 0) - VITF.yaw; dh = Math.atan2(Math.sin(dh), Math.cos(dh)); VITF.yaw = c.h || 0; const w = S ? clamp(dh / Math.max(dt, 0.004), -2, 2) * v : 0; VITF.r += (clamp(w * 0.0009, -0.022, 0.022) - VITF.r) * Math.min(1, dt * 3);
  if (!S) { VITF.o.set(0, 0, 0); VITF.f = 0; VITF.a = 0; VITF.r = 0; return; }
  const dx = c.x - cp.x, dz = c.z - cp.z, D = Math.hypot(dx, dz) || 1, q = VITF.k, avant = clamp(q * 0.3 * D - VITF.a * 0.055 * (0.35 + q), -1.1, Math.max(0, D * 0.34)), bas = Math.min(0.34 * q, Math.max(0, (cp.y - (carMesh.position.y || 0) - 1.15) * 0.5));
  VITF.o.set(dx / D * avant, -bas, dz / D * avant); cp.add(VITF.o);
  VITF.f = q * 8.5 + clamp(VITF.a, 0, 12) * 0.16; camera.fov += VITF.f; camera.updateProjectionMatrix(); if (Math.abs(VITF.r) > 0.0005) camera.rotateZ(VITF.r); };
// poudreuse : deux gerbes derrière les roues, dans le groupe de particules du jeu
VITF.poudre = dt => { for (let i = 0; i < FX.n; i++) if (VITF.m[i]) { if (FX.life[i] <= 0) VITF.m[i] = 0; else { FX.sz[i] -= dt * 1.5; FX.a[i] *= 0.55; } }
  if (!(SNOW.k > 0.5) || !FX.mat || !VITF.sol() && !(G.fpv && !G.onFoot && carMesh)) return; const c = G.car, sp = Math.abs(c.v); if (sp < 6 || onSand(c.x, c.z) || (c.alt || 0) > 3 || isWater(c.x, c.z)) return; if (c.jy != null && c.jy > GH(c.x, c.z) + 6) return;
  VITF.em += dt * Math.min(26, 4 + sp * 0.8); const fx = Math.sin(c.h), fz = Math.cos(c.h), mo = G.ride.kind === "moto", gy = c.jy != null ? c.jy : GH(c.x, c.z), u = FX.mat.uniforms.col.value, n = typeof nightK === "number" ? nightK : 0;
  while (VITF.em >= 1) { VITF.em -= 1; const sd = Math.random() < 0.5 ? -1 : 1, bk = mo ? 0.9 : 1.7, lt = mo ? 0.1 : 0.78, j = 0.82 + Math.random() * 0.18; u.setRGB(lerp3(0.95, 0.52, n) * j, lerp3(0.97, 0.42, n) * j, lerp3(1, 0.78, n) * j); VITF.fx = 1;
    emitDust(c.x - fx * bk + fz * sd * lt, gy + 0.12 + Math.random() * 0.14, c.z - fz * bk - fx * sd * lt, fx * sp * 0.42 + fz * sd * (0.5 + sp * 0.05), fz * sp * 0.42 - fx * sd * (0.5 + sp * 0.05), 0.2 + Math.random() * 0.22 + sp * 0.003); VITF.fx = 0; const i = FX.i; VITF.m[i] = 1; FX.v[i * 3 + 1] = 0.7 + Math.random() * (0.6 + sp * 0.05); if (FX.g) FX.g[i] = 2.6; FX.life[i] = 0.3 + Math.random() * 0.25; } };
function lerp3(a, b, k) { return a + (b - a) * k; }
if (VITF.on) {
  const xs0 = xmasSnowInit; xmasSnowInit = function () { xs0(); try { VITF.shader(XM.snow.material); } catch (e) { console.warn("flocons", e); } };
  const uc0 = updateCamera; updateCamera = function (dt, follow) { camera.position.sub(VITF.o); if (VITF.f) { camera.fov -= VITF.f; } VITF.o.set(0, 0, 0); VITF.f = 0; uc0(dt, follow); try { if (dt > 0) VITF.apres(dt); } catch (e) {}
    const cp = camera.position; if (dt > 0) { if (VITF.ok) { VITF.d.copy(cp).sub(VITF.c).divideScalar(dt); const L = VITF.d.length(); if (L > 130 || (typeof G !== "undefined" && G.onFoot)) VITF.d.set(0, 0, 0); else if (L > 0.01) VITF.d.multiplyScalar(0.03 * clamp((L - 5) / 6, 0, 1)); VITF.v.lerp(VITF.d, Math.min(1, dt * 9)); } VITF.ok = 1; } VITF.c.copy(cp); };
  const fx0 = updateFx, ed0 = emitDust; updateFx = function (dt) { VITF.neige = SNOW.k > 0.5; fx0(dt); VITF.neige = false; if (FX.pts) try { VITF.poudre(dt); } catch (e) {} };
  // sur la neige, la poussière beige ou brune de la voiture devient de la poudreuse
  emitDust = function (x, y, z, vx, vz, size) { if (!VITF.fx) VITF.m[(FX.i + 1) % FX.n] = 0; if (VITF.neige && !VITF.fx) { const u = FX.mat.uniforms.col.value, h = u.getHex(); if (h === 0x9a968e || h === 0xa88a62 || h === 0xcdb08a) { const n = typeof nightK === "number" ? nightK : 0; u.setRGB(lerp3(0.93, 0.5, n), lerp3(0.95, 0.4, n), lerp3(1, 0.74, n)); size *= 0.4; } } return ed0(x, y, z, vx, vz, size); };
}
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("VITF posé : effet de vitesse (témoin ?filants=0)")
