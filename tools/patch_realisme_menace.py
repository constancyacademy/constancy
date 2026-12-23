#!/usr/bin/env python3
# V310.324 · HOR (• Développeur · Réalisme, ligne PR19) · la ville menace dès la 1re minute : un orage et sa tornade se voient au loin, derrière la ville, depuis la voiture.
# Validé par Thomas le 23.12.2026 à 10h04 (« oui à tout »).
# Usage : python3 tools/patch_realisme_menace.py index.html      (seul ou avec les autres lots, rejouable : « déjà posé »)
# Aucun fichier de plus. 1 dessin, seulement pendant la première minute et demie de conduite, coupé si les images par seconde baissent. Témoin : ?menace=0. Essai : ?menace=1.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const HOR = {" in s:
    print("déjà posé")
    sys.exit(0)

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function updateCyclone(dt) {",):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* V310.323 · HOR (PR19, validé par Thomas le 23.12 à 10h04 : « la ville menace dès la 1re minute ») : dans la première minute au volant, un orage noir se forme loin derrière la ville, une tornade en descend, se tord, des éclairs l'allument de l'intérieur, puis elle se défait · à plus de 900 m, jamais sur le trajet, aucun texte, aucun son, aucune mission, aucun effet sur la conduite · 1 seul dessin, coupé tout de suite si les images par seconde baissent · une fois par partie · témoin ?menace=0, essai ?menace=1 (la relance à chaque fin) */
const HOR = { on: !/[?&]menace=0/.test(location.search), rep: /[?&]menace=1/.test(location.search), st: 0, t: 0, k: 0, m: null, x: 0, z: 0, dx: 0, dz: 0, w: 0, f: 60, bas: 0, fl: 0, ft: 3, D: 1250, dur: 92 };
HOR.make = () => { const N = 128, px = new Uint8Array(N * N * 4), H = []; // bruit qui se répète, deux échelles
  const g = (seed, c) => { const a = new Float32Array(c * c); let s = seed; for (let i = 0; i < a.length; i++) { s = (s * 16807) % 2147483647; a[i] = s / 2147483647; } return (u, v) => { u *= c; v *= c; const i = Math.floor(u), j = Math.floor(v), fu = u - i, fv = v - j, U = fu * fu * (3 - 2 * fu), V = fv * fv * (3 - 2 * fv), q = (x, y) => a[((y % c) + c) % c * c + ((x % c) + c) % c]; return (q(i, j) * (1 - U) + q(i + 1, j) * U) * (1 - V) + (q(i, j + 1) * (1 - U) + q(i + 1, j + 1) * U) * V; }; };
  for (const s of [11, 77]) H.push([g(s, 4), g(s + 1, 8), g(s + 2, 16), g(s + 3, 32)]);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const u = x / N, v = y / N, k = (y * N + x) * 4; H.forEach((h, c) => { px[k + c] = 255 * clamp((h[0](u, v) * 0.5 + h[1](u, v) * 0.27 + h[2](u, v) * 0.15 + h[3](u, v) * 0.08 - 0.2) / 0.6, 0, 1); }); px[k + 3] = 255; }
  const tx = new THREE.DataTexture(px, N, N, THREE.RGBAFormat); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.magFilter = tx.minFilter = THREE.LinearFilter; tx.needsUpdate = true;
  const U = HOR.U = { uN: { value: tx }, uT: { value: 0 }, uK: { value: 0 }, uC: { value: 0 }, uF: { value: 0 }, uX: { value: 0 }, uNuit: { value: 0 }, uB: { value: new THREE.Color() } };
  const mt = new THREE.ShaderMaterial({ uniforms: U, transparent: true, depthWrite: false, fog: false,
    vertexShader: "varying vec2 vP; void main() { vP = vec2(position.x / 520.0, position.y / 520.0); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: `uniform sampler2D uN; uniform float uT, uK, uC, uF, uX, uNuit; uniform vec3 uB; varying vec2 vP;
void main() { float y = vP.y, x = vP.x, t = uT;
  // nuage : longue masse basse et noire, base presque plate qui descend au-dessus de la colonne, dessus perdu dans le ciel
  float c1 = texture2D(uN, vec2(x * 0.21 + t * 0.004, y * 0.7)).r, c2 = texture2D(uN, vec2(x * 0.62 - t * 0.007, y * 1.9 + 0.3)).g, c3 = texture2D(uN, vec2(x * 1.9 + t * 0.01, y * 5.0)).r, base = 0.45 - 0.07 * exp(-x * x * 22.0) + 0.03 * sin(x * 2.3 + 1.0);
  float haut = 1.0 - smoothstep(0.62, 1.12, y + abs(x) * 0.16 + (c1 - 0.5) * 0.75), cote = 1.0 - smoothstep(0.95, 2.2, abs(x) + (c1 - 0.5) * 1.1), nu = smoothstep(base - 0.02, base + 0.05, y + (c2 - 0.5) * 0.09 + (c3 - 0.5) * 0.03) * smoothstep(0.02, 0.6, haut * cote) * uK;
  float h = clamp((y - base) / 0.5, 0.0, 1.0), lumN = 0.04 + h * 0.75 + (c1 - 0.5) * 0.45 + (c2 - 0.5) * 0.4 + (c3 - 0.5) * 0.15;
  // rideaux de pluie sous le nuage
  float pl = texture2D(uN, vec2(x * 1.3 + y * 0.35, y * 0.1 + t * 0.05)).r, pluie = smoothstep(0.35, 0.9, pl) * smoothstep(0.25, 0.7, abs(x + 0.25)) * (1.0 - smoothstep(1.1, 1.9, abs(x))) * (1.0 - smoothstep(base - 0.05, base + 0.06, y)) * 0.62 * uK;
  // colonne : large entonnoir accroché au nuage, qui serpente, bandes en spirale qui tournent
  float d = clamp((base + 0.06 - y) / base, 0.0, 1.0), ax = (sin(y * 8.0 + t * 0.35) * 0.02 + sin(y * 17.0 - t * 0.6) * 0.007) * d + d * d * 0.09 * sin(t * 0.09 + 0.8), r = (0.026 + 0.05 * (1.0 - d) + 0.2 * pow(1.0 - d, 6.0)) * mix(0.4, 1.0, uC), q = (x - ax) / r;
  float bout = base * (1.0 - uC * 1.1), tour = asin(clamp(q, -1.0, 1.0)) * 0.32, n1 = texture2D(uN, vec2(tour + y * 1.7 - t * 0.16, y * 2.6 + tour * 0.35 - t * 0.02)).r, n2 = texture2D(uN, vec2(tour * 2.0 + y * 4.4 - t * 0.3, y * 7.0)).g;
  float col = (1.0 - smoothstep(0.66, 1.0, abs(q) + (n1 - 0.5) * 0.4)) * smoothstep(bout, bout + 0.07, y) * (1.0 - smoothstep(base + 0.02, base + 0.07, y)) * uK, lum = 0.34 + 0.22 * q + (n1 - 0.5) * 0.6 + (n2 - 0.5) * 0.3;
  // terre soulevée au pied
  float p1 = texture2D(uN, vec2(x * 3.0 - t * 0.05, y * 8.0 - t * 0.05)).g, terre = (1.0 - smoothstep(0.3, 1.0, length(vec2((x - ax) / 0.17, (y - 0.02) / 0.075)) + (p1 - 0.5) * 0.9)) * smoothstep(0.75, 1.0, uC) * uK;
  vec3 sombre = mix(vec3(0.12, 0.14, 0.165), vec3(0.05, 0.035, 0.095), uNuit), clair = mix(vec3(0.56, 0.6, 0.66), vec3(0.36, 0.23, 0.5), uNuit), gris = mix(vec3(0.4, 0.45, 0.52), vec3(0.13, 0.08, 0.2), uNuit);
  vec3 c = gris; float a = pluie; c = mix(c, mix(sombre, clair, clamp(lumN, 0.0, 1.0)), nu); a = max(a, nu * 0.98); c = mix(c, mix(sombre, clair, clamp(lum, 0.0, 1.0)), col); a = max(a, col * 0.97); c = mix(c, mix(vec3(0.4, 0.36, 0.32), vec3(0.19, 0.12, 0.25), uNuit) * (0.65 + p1 * 0.6), terre * 0.92); a = max(a, terre * 0.92);
  c += uNuit * vec3(0.26, 0.09, 0.27) * (nu * exp(-h * 4.5) * (0.55 + c2 * 0.9) + col * (0.7 + 0.5 * q) + terre * 0.5); // la ville éclaire le dessous du nuage
  float e = uF * exp(-pow((x - uX) * 1.6, 2.0) - pow((y - 0.55) * 3.6, 2.0)); c += vec3(0.75, 0.8, 1.0) * e * (0.2 + c1 * 0.9 + c2 * 0.7) * (0.4 + 0.6 * nu) * (1.0 - 0.8 * col); // éclair dans le nuage : une seule lueur douce, jamais de clignotement
  c = mix(c, mix(vec3(0.55, 0.63, 0.74), uB, uNuit), mix(0.16, 0.12, uNuit)); a *= smoothstep(-0.02, 0.012, y); if (a < 0.01) discard; gl_FragColor = vec4(c, a); }` });
  const ge = new THREE.PlaneGeometry(2300, 610); ge.translate(0, 295, 0); const m = HOR.m = new THREE.Mesh(ge, mt); m.frustumCulled = true; m.renderOrder = -0.5; m.visible = false; m.userData.keepDraw = 1; m.name = "menace"; scene.add(m); };
HOR.tick = dt => { if (HOR.st === 3) { if (!HOR.rep) return; HOR.st = 0; HOR.w = 0; } const T = performance.now();
  if (HOR.pt) { const f = 1000 / Math.max(1, T - HOR.pt); if (f > 2) HOR.f += (Math.min(f, 90) - HOR.f) * 0.03; } HOR.pt = T;
  const jeu = G.mode === "play" && !G.inside && !G.map3d && !(CINE && CINE.on) && !(DREAM && DREAM.on) && !(MIR && MIR.on), roule = jeu && !G.onFoot && carMesh && G.ride && !isPlane(G.ride.kind) && !G.crash;
  if (HOR.st === 0) { if (!roule || Math.abs(G.car.v) < 3 || (typeof CY !== "undefined" && CY.on)) return; HOR.w += dt; if (HOR.w < 2.5) return; if (HOR.f < 45) { HOR.st = 3; return; }
    // dans l'axe de la rue où l'on roule, bien au-delà de la ville
    const a = Math.round(G.car.h / (Math.PI / 2)) * Math.PI / 2; HOR.dx = Math.sin(a); HOR.dz = Math.cos(a); HOR.x = G.car.x + HOR.dx * HOR.D + HOR.dz * 40; HOR.z = G.car.z + HOR.dz * HOR.D - HOR.dx * 40; if (!HOR.m) HOR.make(); HOR.st = 1; HOR.t = 0; HOR.k = 0; HOR.bas = 0; }
  HOR.t += dt; if (HOR.f < 42) HOR.bas += dt; else HOR.bas = Math.max(0, HOR.bas - dt); const fin = HOR.t > HOR.dur || HOR.bas > 2 || (typeof CY !== "undefined" && CY.on) || (G.ride && isPlane(G.ride.kind) && !G.onFoot);
  HOR.k = clamp(HOR.k + (fin ? -dt / (HOR.bas > 2 ? 1.2 : 9) : dt / 7), 0, 1); if (fin && HOR.k <= 0) { HOR.st = 3; HOR.m.visible = false; return; }
  const m = HOR.m, U = HOR.U, cp = camera.position; m.visible = jeu && HOR.k > 0; if (!m.visible) return;
  HOR.x += HOR.dz * dt * 2.2; HOR.z -= HOR.dx * dt * 2.2; const ex = HOR.x - cp.x, ez = HOR.z - cp.z, L = Math.hypot(ex, ez) || 1, k = L < 950 ? 950 / L : L > 1400 ? 1400 / L : 1; if (k !== 1) { HOR.x = cp.x + ex * k; HOR.z = cp.z + ez * k; }
  m.position.set(HOR.x, -14, HOR.z); m.rotation.y = Math.atan2(cp.x - HOR.x, cp.z - HOR.z); HOR.ft -= dt; if (HOR.ft <= 0) { HOR.ft = 2.6 + Math.random() * 4.5; HOR.fl = 1; U.uX.value = (Math.random() - 0.5) * 1.6; }
  HOR.fl = Math.max(0, HOR.fl - dt * 2.4); const f = HOR.fl; U.uF.value = Math.min(1, (1 - f) * 9) * f * (0.6 + 0.8 * (typeof nightK === "number" ? nightK : 0)); U.uT.value = HOR.t; U.uK.value = HOR.k * HOR.k * (3 - 2 * HOR.k); U.uC.value = fin ? Math.min(U.uC.value, 0.35 + HOR.k * 0.65) : clamp((HOR.t - 5) / 9, 0, 1); U.uNuit.value = typeof nightK === "number" ? nightK : 0; if (scene.fog) U.uB.value.copy(scene.fog.color); };
if (HOR.on) { const uy0 = updateCyclone; updateCyclone = function (dt) { uy0(dt); try { HOR.tick(dt); } catch (e) { HOR.on = false; HOR.st = 3; if (HOR.m) HOR.m.visible = false; console.warn("menace", e); } }; }
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("HOR posé : tornade à l'horizon dès la 1re minute (témoin ?menace=0, essai ?menace=1)")
