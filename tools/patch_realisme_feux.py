#!/usr/bin/env python3
# V310.323 · FEU (• Développeur · Réalisme, lot LE2, fiche S15 du • Réalisateur) · l'immeuble de « Au feu ! » et les feux de camp, refaits.
# Demande de Thomas (23.12.2026, 09h56) : « des choses beaucoup plus réalistes, que ça soit sur les explosions, que ça soit sur les feux, que ça soit sur les tornades ».
# Usage : python3 tools/patch_realisme_feux.py index.html      (après patch_realisme_explosion.py, rejouable : « déjà posé »)
# Aucun fichier de plus. Témoin : ?feux=0 remet les anciennes flammes.
# Corrige aussi : Le 2e incendie d'une même partie s'éteignait tout de suite (FIRE.fade jamais remis à zéro).
# Ne touche pas au texte, à l'ordre ni aux gains de la mission : fireStart, fireBurst, updateFire et updateFires sont enveloppées.
import sys

p = sys.argv[1]
s = open(p, encoding="utf-8").read()
if "const FEU = {" in s:
    print("déjà posé")
    sys.exit(0)
assert "const PVO = {" in s and "const BOUM = {" in s, "poser d'abord patch_realisme_explosion.py"

ANCRE = "// ---------- papiers qui s'envolent au passage des voitures\n"
assert s.count(ANCRE) == 1, "ancre des papiers introuvable ou en double"
for besoin in ("function fireBurst() {", "function updateFires(dt) {", "const FIRES = {", "const BLOCK_BOXES = "):
    assert s.count(besoin) == 1, "attendu absent : " + besoin

BLOC = r"""/* V310.323 · FEU (LE2, fiche S15 du • Réalisateur) : l'immeuble de « Au feu ! » et les feux de camp · les flammes sortent de vraies ouvertures noircies, au ras de la façade (elles flottaient 5 m devant), lèchent le mur, la suie monte au-dessus, la fumée noire penche avec le vent et se voit de loin, des braises tombent dans la rue · à la fin le camion arrose, la flamme recule dans la vapeur · 23 dessins → 2, un feu de camp 11 → 1 (la lueur au sol, le reste sort des volutes PVO) · ordre, textes et gains de la mission inchangés · témoin ?feux=0 */
const FEU = { on: !/[?&]feux=0/.test(location.search), W: null, em: 0, es: 0, ej: 0, k: 0, mur: null };
/* façade qui brûle : le bâtiment du pâté le plus proche de la rue, à droite de la porte (la citerne est à gauche) */
FEU.pose = function (sp) { const i = Math.round((sp.cx - bC(0)) / STEP), j = Math.round((sp.cz - bC(0)) / STEP), L = BLOCK_BOXES.get(i + "," + j) || [], s = sp.side; let b = null, bs = -1e9; for (const q of L) { const w = q[2] - q[0], face = s > 0 ? q[3] : q[1], ret = Math.abs(sp.dz - s * 1.6 - face), sc = -ret * 3 - Math.abs((q[0] + q[2]) / 2 - sp.cx - 6) * 0.4 + ((q[4] || 12) >= 13 ? 0 : -40) + (w >= 7 ? 0 : -30); if (sc > bs) { bs = sc; b = q; } }
  const top = b ? b[4] || 12 : sp.top, z = b ? (s > 0 ? b[3] : b[1]) : sp.dz - s * 6, w = b ? b[2] - b[0] : 14, xc = b ? (b[0] + b[2]) / 2 : sp.cx, y = Math.min(top - 6.1, 8.7), g = Math.min(3.6, w * 0.27);
  FEU.W = { s, z: z + s * 0.32, xc, top, y0: GH(sp.dx, sp.dz), w: [[-g, y], [g * 0.15, y], [top > y + 7.4 ? g * 0.9 : g * 1.25, top > y + 7.4 ? y + 3.4 : y]].map(q => [xc + q[0], q[1]]) }; };
FEU.pre = function () { PVO.init(); if (FEU.mur) return; FEU.u = { t: { value: 0 }, k: { value: 0 }, f: { value: 1 }, n: { value: 0 }, w: { value: [new THREE.Vector2(), new THREE.Vector2(), new THREE.Vector2()] } };
  FEU.mur = new THREE.Mesh(new THREE.PlaneGeometry(18, 18), new THREE.ShaderMaterial({ uniforms: FEU.u, transparent: true, depthWrite: false, premultipliedAlpha: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4, vertexShader: "varying vec2 q; void main(){ q = position.xy; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }",
    fragmentShader: "uniform float t; uniform float k; uniform float f; uniform float n; uniform vec2 w[3]; varying vec2 q; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); } float N(vec2 p){ vec2 i = floor(p), e = fract(p); e = e * e * (3.0 - 2.0 * e); return mix(mix(h(i), h(i + vec2(1, 0)), e.x), mix(h(i + vec2(0, 1)), h(i + vec2(1, 1)), e.x), e.y); }\n" +
      "void main(){ float m = N(q * 1.3) * 0.6 + N(q * 4.1) * 0.4, s = 0.0, o = 0.0, gl = 0.0; for (int i = 0; i < 3; i++) { vec2 d = q - w[i]; vec2 a = abs(d) - vec2(0.84, 1.02) + (m - 0.5) * 0.28; o = max(o, 1.0 - smoothstep(-0.03, 0.05, max(a.x, a.y))); float y = d.y + 0.9, x = abs(d.x) / (0.95 + max(0.0, y) * 0.26); s = max(s, (1.0 - smoothstep(0.55, 1.25, x + (m - 0.5) * 0.7)) * smoothstep(-0.5, 0.3, y) * exp(-max(0.0, y - 1.6) * 0.21)); gl += exp(-dot(d, d) * 0.11); }\n" +
      " float fl = 0.82 + 0.18 * sin(t * 13.0 + q.x) * sin(t * 7.3), e = N(vec2(q.x * 1.9, q.y * 1.5 - t * 3.2)) * 0.6 + N(vec2(q.x * 4.3, q.y * 3.0 - t * 5.0)) * 0.4; vec3 fi = mix(vec3(0.32, 0.03, 0.0), mix(vec3(1.0, 0.36, 0.04), vec3(1.0, 0.86, 0.46), smoothstep(0.5, 0.8, e)), smoothstep(0.2, 0.55, e)) * k; float a = max(o * 0.97, s * 0.86); vec3 c = mix(vec3(0.03, 0.026, 0.028) * a, fi + vec3(0.02), o) + vec3(1.0, 0.38, 0.08) * gl * k * fl * (0.16 + 0.24 * n) * (1.0 - o) * (1.0 - s * 0.55); vec2 b = smoothstep(vec2(9.0), vec2(7.4), abs(q)); float v = b.x * b.y * f; gl_FragColor = vec4(c * v, a * v); }" }));
  FEU.mur.name = "facade-feu"; FEU.mur.frustumCulled = false; FEU.mur.renderOrder = 2; FEU.mur.visible = false; scene.add(FEU.mur); };
FEU.debut = function () { FEU.pre(); FEU.pose(FIRE.sp); const W = FEU.W; FEU.neuf = 0; FEU.k = 0; FEU.tj = 0; FEU.gl = null; FEU.mur.position.set(W.xc, W.y0 + 9.2, W.z); FEU.mur.rotation.y = W.s > 0 ? 0 : Math.PI; W.w.forEach((q, i) => FEU.u.w.value[i].set((q[0] - W.xc) * W.s, q[1] - 9.2)); FIRE.win.set(W.w[1][0], W.y0 + W.w[1][1], W.z); };
FEU.prend = function () { FEU.neuf = 1; FIRE.smoke.concat(FIRE.flames).forEach(q => { FIRE.grp.remove(q.s); if (q.s.material) q.s.material.dispose(); }); FIRE.smoke = []; FIRE.flames = []; FEU.mur.visible = true;
  const W = FEU.W, c = W.w[1]; FEU.gl = PVO.add({ keep: 1, pri: 1, px: c[0], py: W.y0 + c[1] + 1, pz: W.z + W.s * 2.5, s0: 9, s1: 9, a: 0, li: 1e9, fi: 0.01, ti: 8, c: [1, 0.42, 0.12], fn: () => {} }); };
FEU.step = function (dt) { if (!FIRE.on || !FEU.W) return; if (!FEU.neuf) { if (!PVO.ok || !PVO.me) return; FEU.prend(); }
  const W = FEU.W, R = Math.random, s = W.s, T = PVO.T, u = FEU.u, f = FIRE.fade != null ? clamp(FIRE.fade / 4, 0, 1) : 1, eau = FIRE.truck && FIRE.fade != null && FIRE.fade < 11.5; if (eau) FEU.tj += dt; FEU.k = Math.min(1, FEU.k + dt / 6); const k = FEU.k * (eau ? clamp(1.15 - FEU.tj / 7, 0, 1) : 1) * (FIRE.fade != null && !FIRE.truck ? f : 1), cp = camera.position, D = Math.hypot(cp.x - W.xc, cp.z - W.z), pr = D < 230 ? 1 : 0.35;
  u.t.value = T % 600; u.k.value = k; u.f.value = f * clamp(FEU.k * 3, 0, 1); u.n.value = nightK; if (FEU.gl) FEU.gl.a = k * (0.2 + 0.16 * nightK) * (0.85 + 0.15 * Math.sin(T * 13) * Math.sin(T * 7.3));
  /* langues de feu : sortent de l'ouverture puis collent au mur en montant */
  FEU.em += dt * 30 * PVO.k * k * pr; while (FEU.em > 1) { FEU.em--; const w = W.w[Math.floor(R() * 3)]; PVO.add({ keep: 1, px: w[0] + (R() - 0.5) * 1.0, py: W.y0 + w[1] - 0.3 + R() * 0.7, pz: W.z + s * 0.25, vx: (R() - 0.5) * 0.5, vy: 1.6 + R() * 1.4, vz: s * (0.9 + R() * 0.7), dr: 0.9, up: 4.6, wx: 0.35, s0: 0.62 + R() * 0.2, s1: 1.7 + R() * 0.75, ks: 2.4, h: 1.55 + R() * 0.3, hk: 0.95, h2: 0.25, a: 0.95, li: 1.1 + R() * 0.6, fi: 0.08, fo: 1.6, e0: 0.02, e1: 0.75, as: 0.72, vr: (R() - 0.5) * 1.4, ro: (R() - 0.5) * 0.7, c: [0.1, 0.09, 0.09], ad: 0.55 }); }
  /* fumée noire : au ras du mur, puis au-dessus du toit, penchée par le vent */
  FEU.es += dt * 3 * Math.sqrt(PVO.k) * (eau ? 0.7 : 1) * f; while (FEU.es > 1) { FEU.es--; const w = W.w[R() < 0.5 ? 1 : Math.floor(R() * 3)], v = eau ? clamp(FEU.tj / 5, 0, 1) : 0, g = 0.075 + v * 0.62; PVO.add({ keep: 1, pri: 1, px: w[0] + (R() - 0.5), py: W.y0 + w[1] + 1.4, pz: W.z + s * 1.0, vx: 0, vy: 3.9 + R() * 1.4, vz: s * 0.3, dr: 0.01, wx: 1.5, wz: -s * 0.35, s0: 1.5, s1: 25, ks: 0.085, h: v ? 0 : 1.05, hk: 1.7, a: 0.84 - v * 0.3, li: 14 + R() * 4, fi: 0.9, fo: 1.5, e0: 0.12, e1: 0.5, vr: (R() - 0.5) * 0.28, c: [g, g, g * 1.04], gl: 0.55 * k, gk: 0.55 }); }
  /* braises jusque dans la rue */
  if (R() < dt * 5 * PVO.k * k * pr) { const w = W.w[Math.floor(R() * 3)]; PVO.add({ keep: 1, px: w[0], py: W.y0 + w[1] + 1, pz: W.z + s * 0.6, vx: (R() - 0.5) * 1.5, vy: 1 + R() * 2.5, vz: s * (0.6 + R() * 2.2), up: -2.4, dr: 0.5, wx: 0.6, fl: W.y0 + 0.08, s0: 0.05 + R() * 0.05, s1: 0.03, a: 1, li: 2.5 + R() * 2.5, ti: 9, c: [1, 0.52, 0.16] }); }
  /* le camion arrose, la vapeur sort */
  if (eau && FEU.tj < 8.5) { FEU.ej += dt * 44 * PVO.k; const p = FIRE.truck.position, x0 = p.x - 1.5, y0 = p.y + 3.4, z0 = p.z, w = W.w[Math.floor(T * 0.45) % 3], tv = 1.05, gr = 9; while (FEU.ej > 1) { FEU.ej--; const x1 = w[0] + (R() - 0.5) * 0.7, y1 = W.y0 + w[1] + (R() - 0.5) * 0.8, z1 = W.z; PVO.add({ keep: 1, px: x0, py: y0, pz: z0, vx: (x1 - x0) / tv, vy: (y1 - y0) / tv + gr * tv / 2, vz: (z1 - z0) / tv, up: -gr, s0: 0.15, s1: 0.7, ks: 1.1, a: 0.8, li: tv, fo: 9, e0: 0, e1: 0.25, vr: 3, c: [1.05, 1.12, 1.22] }); }
    if (R() < dt * 9 * PVO.k) PVO.add({ keep: 1, px: w[0] + (R() - 0.5), py: W.y0 + w[1] + (R() - 0.5), pz: W.z + s * 0.4, vx: (R() - 0.5) * 1.5, vy: 1.4 + R(), vz: s * (1.6 + R() * 1.6), dr: 1.1, up: 1.8, wx: 0.8, s0: 0.6, s1: 3.6, ks: 0.9, a: 0.62, li: 2.2 + R(), fi: 0.15, fo: 1.2, e1: 0.65, vr: (R() - 0.5), c: [0.9, 0.92, 0.95] }); } };
FEU.souffle = function () { const p = FIRE.win, s = FIRE.sp.side, R = Math.random, K = PVO.k; for (let k = 0, n = Math.round(16 * K); k < n; k++) PVO.add({ keep: 1, pri: 1, px: p.x + (R() - 0.5) * 0.8, py: p.y + (R() - 0.5), pz: p.z, vx: (R() - 0.5) * 6, vy: 1 + R() * 3, vz: s * (7 + R() * 8), dr: 3.2, up: 3.5, s0: 0.6, s1: 2.5 + R(), ks: 3.5, h: 1.6, hk: 1.5, h2: 0.3, a: 1, li: 1.2 + R() * 0.8, fi: 0.03, fo: 2, e1: 0.7, vr: (R() - 0.5) * 2, c: [0.1, 0.09, 0.09] });
  const y = GH(p.x, p.z + s * 5) + 0.05; for (let k = 0, n = Math.round(34 * K); k < n; k++) PVO.add({ keep: 1, px: p.x + (R() - 0.5) * 1.2, py: p.y + (R() - 0.5) * 1.6, pz: p.z + s * 0.2, vx: (R() - 0.5) * 6, vy: 0.5 + R() * 3.5, vz: s * (3 + R() * 9), dr: 0.25, up: -12, fl: y, s0: 0.05 + R() * 0.07, s1: 0.05, a: 0.9, li: 1.6 + R() * 1.4, fo: 4, ti: 9, c: R() < 0.4 ? [1, 0.75, 0.45] : [0.75, 0.9, 1] }); };
FEU.fin = function () { FEU.W = null; FEU.gl = null; if (FEU.mur) FEU.mur.visible = false; PVO.L = PVO.L.filter(q => q.camp); };
/* feux de camp : une langue souple et des braises · la lueur au sol reste, les 10 autres dessins de chaque feu disparaissent */
FEU.camps = function (dt) { if (!FIRES.list.length) return; const me = target(), R = Math.random, on = nightK > 0.4; for (const F of FIRES.list) { const vis = on && Math.hypot(me.x - F.x, me.z - F.z) < 600; if (!vis) continue; if (!PVO.me) PVO.init(); if (!PVO.ok) return; if (!F.nf) { F.nf = 1; F.flames.forEach(m => { m.visible = false; }); F.sparks.visible = false; F.y = F.g.position.y; F.ec = 0; }
    const D = Math.hypot(camera.position.x - F.x, camera.position.z - F.z); if (D > 260) continue;
    F.ec += dt * (D < 60 ? 15 : 7) * (PHONE ? 0.7 : 1); while (F.ec > 1) { F.ec--; const a = R() * 6.283, r = R() * 0.3; PVO.add({ keep: 1, camp: 1, px: F.x + Math.cos(a) * r, py: F.y + 0.22 + R() * 0.12, pz: F.z + Math.sin(a) * r, vx: -Math.cos(a) * r * 0.9, vy: 0.9 + R() * 0.7, vz: -Math.sin(a) * r * 0.9, up: 0.9, wx: 0.12, s0: 0.52 + R() * 0.14, s1: 0.22, ks: 1.6, h: 1.28 + R() * 0.25, hk: 0.7, h2: 0.3, a: 0.95, li: 0.8 + R() * 0.5, fi: 0.1, fo: 1.5, e1: 0.8, as: 0.62, ro: (R() - 0.5) * 0.6, vr: (R() - 0.5) * 1.6, c: [0.12, 0.1, 0.1], ad: 0.12 }); }
    if (D < 60 && R() < dt * 2.2) PVO.add({ keep: 1, camp: 1, px: F.x + (R() - 0.5) * 0.4, py: F.y + 0.8, pz: F.z + (R() - 0.5) * 0.4, vx: (R() - 0.5) * 0.7, vy: 1.2 + R() * 1.4, vz: (R() - 0.5) * 0.7, wx: 0.25, s0: 0.03, s1: 0.015, a: 1, li: 1.4 + R(), ti: 9, c: [1, 0.55, 0.2] }); } };
if (FEU.on) { const fs1 = fireStart, bu1 = fireBurst, uf1 = updateFire, uc1 = updateFires;
  fireStart = function (f) { const v = FIRE.fade, a = FIRE.arr; if (!FIRE.on) { FIRE.fade = null; FIRE.arr = 0; } /* le 2e incendie d'une même partie s'éteignait tout de suite : le compte à rebours du premier restait à zéro */ const r = fs1(f); if (r) try { FEU.debut(); } catch (e) { FEU.W = null; } else if (!FIRE.on) { FIRE.fade = v; FIRE.arr = a; } return r; };
  fireBurst = function () { if (!FEU.neuf || !FEU.W) return bu1(); FEU.souffle(); try { crash(0.9); } catch (e) {} try { thump && thump(0.6); } catch (e) {} };
  updateFire = function (dt) { uf1(dt); try { if (FEU.W) { if (!FIRE.on) FEU.fin(); else FEU.step(dt); } } catch (e) {} if (!BOUM.on) PVO.tick(dt); };
  updateFires = function (dt) { uc1(dt); try { FEU.camps(dt); } catch (e) {} }; }
"""
s = s.replace(ANCRE, BLOC + ANCRE)
open(p, "w", encoding="utf-8").write(s)
print("FEU posé : immeuble 23 dessins -> 2, feu de camp 11 -> 1 (témoin ?feux=0)")
